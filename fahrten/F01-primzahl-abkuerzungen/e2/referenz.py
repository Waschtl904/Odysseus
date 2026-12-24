"""F01-E2/1.0, Referenz und Fallbildung (ki:gpt).

Erst nach Registrierung per erzeuge(xlsx, ziel) aufrufen. Kein Zeitnehmer.
Diese Komponente importiert weder Leser noch Rechenwege der Prüfer.
"""
from array import array
from contextlib import closing
from decimal import Decimal, InvalidOperation
from pathlib import Path
import posixpath
import re
import secrets
import shutil
import sqlite3
import struct
import sys
from urllib.parse import unquote
from xml.parsers import expat
from zipfile import ZipFile


_FELDER = ("InvoiceNo", "StockCode", "Quantity")
_U32 = struct.Struct("<I")
_U64 = struct.Struct("<Q")


class Grenze(ValueError):
    """Der Plan deckt die Eingabe nicht ab oder ein Pflichtfall fehlt."""


def _xml(archiv, pfad, start, ende=None, zeichen=None):
    parser = expat.ParserCreate(namespace_separator="|")
    parser.buffer_text = True
    parser.StartElementHandler = lambda tag, attrs: start(tag.rsplit("|", 1)[-1], attrs)
    if ende:
        parser.EndElementHandler = lambda tag: ende(tag.rsplit("|", 1)[-1])
    parser.CharacterDataHandler = zeichen

    def keine_dtd(*_):
        raise ValueError("Keine DTD in XLSX zulässig")

    parser.StartDoctypeDeclHandler = keine_dtd
    with archiv.open(pfad) as quelle:
        parser.ParseFile(quelle)


def _teile(archiv):
    """Auflösung über die Workbook-Beziehungen, unabhängig von Dateireihenfolge."""
    links = {}
    erstes = []

    def blatt(tag, attrs):
        if tag == "sheet" and not erstes:
            ids = [v for k, v in attrs.items() if k.endswith("|id")]
            if len(ids) != 1:
                raise ValueError("Blattbeziehung nicht eindeutig")
            erstes.append(ids[0])

    def verweis(tag, attrs):
        if tag != "Relationship":
            return
        key = attrs["Id"]
        if key in links:
            raise ValueError("Doppelte Beziehungs-ID")
        kind = attrs["Type"].rsplit("/", 1)[-1]
        links[key] = (kind, attrs)

    _xml(archiv, "xl/workbook.xml", blatt)
    _xml(archiv, "xl/_rels/workbook.xml.rels", verweis)
    if not erstes or erstes[0] not in links or links[erstes[0]][0] != "worksheet":
        raise ValueError("Erstes Blatt fehlt oder ist keine Tabelle")

    def pfad(attrs):
        if attrs.get("TargetMode", "Internal") != "Internal":
            raise ValueError("Externe Tabellenbeziehung")
        target = unquote(attrs["Target"])
        return posixpath.normpath(posixpath.join("/xl", target)).lstrip("/")

    sst = [pfad(a) for k, a in links.values() if k == "sharedStrings"]
    if len(sst) > 1:
        raise ValueError("Mehrdeutige sharedStrings")
    return pfad(links[erstes[0]][1]), sst[0] if sst else None


def _texte(archiv, datei):
    result, teile, stack = [], [], []

    def start(tag, attrs):
        stack.append(tag)
        if tag == "si":
            teile.clear()

    def zeichen(s):
        if stack[-2:] == ["si", "t"] or stack[-3:] == ["si", "r", "t"]:
            teile.append(s)

    def ende(tag):
        if tag == "si":
            result.append("".join(teile))
        stack.pop()

    if datei:
        _xml(archiv, datei, start, ende, zeichen)
    return result


def _wert(typ, roh, texte, feld):
    if typ not in ("s", "inlineStr", "str", "n"):
        raise ValueError(f"{feld}: unklarer Zelltyp {typ!r}")
    if typ == "s":
        if not re.fullmatch(r"[0-9]+", roh) or int(roh) >= len(texte):
            raise ValueError("Ungültiger Verweis in sharedStrings")
        roh = texte[int(roh)]
    roh = roh.strip()
    if not roh:
        return None
    if feld != "Quantity" and typ != "n":
        return roh
    try:
        if "_" in roh:
            raise ValueError("Ungültige Dezimalzahl")
        zahl = Decimal(roh)
    except InvalidOperation as exc:
        raise ValueError(f"{feld}: ungültige Zahl") from exc
    if not zahl.is_finite():
        raise ValueError(f"{feld}: keine endliche Zahl")
    if feld == "Quantity":
        return zahl
    if zahl != zahl.to_integral_value() or zahl.adjusted() > 308:
        raise ValueError(f"{feld}: numerische Kennung nicht ganzzahlig oder zu groß")
    return str(int(zahl))


def _lesen(xlsx, db):
    """Ereignisorientierter Expat-Leser. Nur die drei relevanten Felder auswerten."""
    ausgeschlossen = dict.fromkeys(("rechnung_leer", "artikel_leer", "menge_fehlt",
                                     "storno", "menge_nicht_positiv"), 0)
    zeilen = 0
    felder, werte, stack, teile, gesehen = {}, {}, [], [], set()
    spalte = typ = None
    zeile = 0
    cursor = db.cursor()

    def start(tag, attrs):
        nonlocal spalte, typ, zeile
        stack.append(tag)
        if stack[-2:] == ["sheetData", "row"]:
            zeile = int(attrs.get("r", zeile + 1))
            werte.clear()
            gesehen.clear()
        elif stack[-2:] == ["row", "c"]:
            ref = re.fullmatch(r"([A-Z]+)([1-9][0-9]*)", attrs.get("r", ""))
            if not ref or int(ref[2]) != zeile or ref[1] in gesehen:
                raise ValueError(f"Zeile {zeile}: unklare Zellposition")
            gesehen.add(ref[1])
            spalte = ref[1] if not felder or ref[1] in felder else None
            typ = attrs.get("t", "n")
            teile.clear()
        elif spalte and stack[-2:] == ["c", "f"]:
            raise ValueError(f"{spalte}{zeile}: Formel statt Datenwert")

    def zeichen(s):
        if spalte and (stack[-2:] == ["c", "v"] or stack[-2:] == ["is", "t"]
                       or stack[-3:] == ["is", "r", "t"]):
            teile.append(s)

    def ende(tag):
        nonlocal zeilen, spalte
        if tag == "c" and spalte:
            feld = felder.get(spalte, spalte)
            werte[feld] = _wert(typ, "".join(teile), texte, feld)
            spalte = None
        elif stack[-2:] == ["sheetData", "row"]:
            if not felder:
                for feld in _FELDER:
                    treffer = [k for k, v in werte.items() if v == feld]
                    if len(treffer) != 1:
                        raise ValueError(f"Kopfzeile: {feld} fehlt oder ist mehrdeutig")
                    felder[treffer[0]] = feld
            else:
                zeilen += 1
                nr, art, menge = (werte.get(k) for k in _FELDER)
                if not nr:
                    ausgeschlossen["rechnung_leer"] += 1
                elif not art:
                    ausgeschlossen["artikel_leer"] += 1
                elif menge is None:
                    ausgeschlossen["menge_fehlt"] += 1
                elif nr.startswith(("C", "c")):
                    ausgeschlossen["storno"] += 1
                elif menge <= 0:
                    ausgeschlossen["menge_nicht_positiv"] += 1
                else:
                    cursor.execute("INSERT OR IGNORE INTO korb VALUES(?, ?)",
                                   (nr.encode("utf-8"), art.encode("utf-8")))
        stack.pop()

    with ZipFile(xlsx) as archiv:
        if len(set(archiv.namelist())) != len(archiv.namelist()):
            raise ValueError("Doppelte Archiv-Einträge")
        tabelle, sst = _teile(archiv)
        texte = _texte(archiv, sst)
        _xml(archiv, tabelle, start, ende, zeichen)
    if not felder:
        raise ValueError("Kopfzeile fehlt")
    return zeilen, ausgeschlossen


def _tabelle(xlsx):
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("PRAGMA temp_store=MEMORY")
        db.execute("CREATE TABLE korb(nr BLOB, art BLOB, PRIMARY KEY(nr,art)) WITHOUT ROWID")
        zeilen, ausgeschlossen = _lesen(xlsx, db)
        n, anzahl = db.execute("SELECT COUNT(DISTINCT nr), COUNT(*) FROM korb").fetchone()
        db.execute("CREATE INDEX artikel ON korb(art, nr)")
        codes = [row[0] for row in db.execute("SELECT DISTINCT art FROM korb ORDER BY art")]
        q = len(codes)
        if not (1 <= n < 2**20 and 4 <= q < 2**20):
            raise Grenze("GRENZE: n oder q außerhalb des Prüfplans")
        info = dict(n=n, q=q, zeilen=zeilen, ausgeschlossen=ausgeschlossen,
                    eindeutige_paare=anzahl, duplikate=zeilen-sum(ausgeschlossen.values())-anzahl)
        # BLOB-Sortierung ist byteweise. Für jede Zeile nur das obere Dreieck
        # gruppieren, damit die Zwischenergebnisse des Joins begrenzt bleiben.
        index = {code: j for j, code in enumerate(codes)}
        zahlen = [array("I", [0]) * q for _ in codes]
        for i, code in enumerate(codes):
            for anderer, wert in db.execute("""
                SELECT b.art, COUNT(*)
                FROM korb AS a INDEXED BY artikel CROSS JOIN korb AS b
                WHERE a.art = ? AND b.nr = a.nr AND b.art >= a.art
                GROUP BY b.art
            """, (code,)):
                j = index[anderer]
                zahlen[i][j] = zahlen[j][i] = wert
        return info, codes, zahlen


def _paare(t):
    """Pro Paar die Spielräume in Minus- und Plusrichtung."""
    diag = [row[i] for i, row in enumerate(t)]
    for i, row in enumerate(t):
        for j in range(i + 1, len(t)):
            yield i, j, row[j], min(diag[i], diag[j]) - row[j]


def _k2(plus, minus):
    # Bit j steht in plus[i] bzw. minus[i] für ein erlaubtes Paar i < j.
    # Für festes i,j,k sind alle l eine einzige Schnittmenge.
    def indizes(bits):
        while bits:
            bit = bits & -bits
            yield bit.bit_length() - 1
            bits ^= bit

    for i, moegliche_j in enumerate(plus):
        if not minus[i]:
            continue
        for j in indizes(moegliche_j):
            if not minus[j]:
                continue
            for k in indizes(minus[i] & ~(1 << j)):
                gemeinsam = plus[k] & minus[j]
                if gemeinsam:
                    return i, j, k, next(indizes(gemeinsam))
    raise Grenze("GRENZE: kein zulässiges K2-Tupel")


def _mutationen(t):
    plus, minus = [0] * len(t), [0] * len(t)
    optionen, exponent = 0, -1
    for i, j, ab, zu in _paare(t):
        if ab:
            minus[i] |= 1 << j
            optionen += 1
        if zu:
            plus[i] |= 1 << j
            optionen += 1
        t_neu = max(ab, zu).bit_length() - 1
        if t_neu > exponent:
            exponent = t_neu
            schritt = 1 << exponent
            k3 = (i, j, -schritt if ab >= schritt else schritt)
    if not optionen or not 0 <= exponent <= 19:
        raise Grenze("GRENZE: K1 oder K3 nicht konstruierbar")
    # Ein Rang in der virtuellen sortierten Liste, keine O(q²) Python-Tupel.
    rang = rest = secrets.randbelow(optionen)
    for i, j, ab, zu in _paare(t):
        if rest < bool(ab) + bool(zu):
            k1 = (i, j, -1 if ab and rest == 0 else 1)
            break
        rest -= bool(ab) + bool(zu)
    i, j, k, ell = _k2(plus, minus)
    return {
        "K1": dict(rang_ab_0=rang, optionen=optionen, delta=[k1]),
        "K2": dict(tupel=(i, j, k, ell),
                   delta=[(i, j, 1), (k, ell, 1), (i, k, -1), (j, ell, -1)]),
        "K3": dict(t=exponent, delta=[k3]),
        "K4": dict(delta=[(0, 1, 1)]),
    }


def _original(pfad, codes, t):
    with pfad.open("xb") as f:
        f.write(b"ODY1" + _U32.pack(len(codes)))
        for code in codes:
            f.write(_U32.pack(len(code)) + code)
        start = f.tell()
        for row in t:
            werte = array("Q", row)
            if sys.byteorder != "little":
                werte.byteswap()
            werte.tofile(f)
    return start


def erzeuge(xlsx: Path, ziel: Path) -> dict:
    """Leeres Zielverzeichnis erforderlich. Teilstände im Fehlerfall erhalten."""
    if not ziel.is_dir() or any(ziel.iterdir()):
        raise ValueError("Ziel muss ein vorhandenes leeres Verzeichnis sein")
    info, codes, t = _tabelle(xlsx)
    original = ziel / "K0.bin"
    start = _original(original, codes, t)
    mutation = _mutationen(t)
    q = info["q"]
    for fall, eintrag in mutation.items():
        kopie = ziel / (fall + ".bin")
        shutil.copyfile(original, kopie)
        with kopie.open("r+b") as f:
            for i, j, delta in eintrag["delta"]:
                for a, b in ([(i, j)] if fall == "K4" else [(i, j), (j, i)]):
                    f.seek(start + 8 * (a*q + b))
                    f.write(_U64.pack(t[a][b] + delta))
    with Path(shutil.copyfile(original, ziel / "K5a.bin")).open("r+b") as f:
        f.seek(start)
        f.write(_U64.pack(info["n"] + 1))
    with Path(shutil.copyfile(original, ziel / "K5b.bin")).open("r+b") as f:
        f.truncate(start + 8*q*q - 1)
    # Kennung ändern, dabei gültiges UTF-8 und identische Dateilänge bewahren.
    laenge = len(codes[0])
    ersatz = b"!" * laenge if codes[0] != b"!" * laenge else b"?" * laenge
    with Path(shutil.copyfile(original, ziel / "K5c.bin")).open("r+b") as f:
        f.seek(12)
        f.write(ersatz)
    mutation.update(K5a={"erste_diagonale": info["n"] + 1},
                    K5b={"fehlende_bytes": 1}, K5c={"erste_kennung": ersatz.decode()})
    info["mutationen"] = mutation
    info["indizes"] = "ab 0, Delta spiegeln außer K4"
    info["soll"] = {"K0": "ANNEHMEN", **dict.fromkeys(mutation, "ABLEHNEN")}
    return info
