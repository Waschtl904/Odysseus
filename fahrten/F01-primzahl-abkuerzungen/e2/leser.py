"""F01-E2/1.0, gemeinsamer XLSX-Leser der Prüfer A–G (ki:gpt).

Eigenständiger ElementTree-Pfad. Keine Referenzdaten und kein SQL.
"""
import decimal
from pathlib import Path, PurePosixPath
import re
from urllib.parse import unquote
from xml.etree import ElementTree as ET
import zipfile


_KOPF = ("InvoiceNo", "StockCode", "Quantity")
_ZELLE = re.compile(r"([A-Z]+)([1-9][0-9]*)")
_ZAHL = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")


def _ziel(link):
    if link.get("TargetMode", "Internal") != "Internal":
        raise ValueError("Keine externen Datenquellen")
    teile = []
    for teil in (PurePosixPath("/xl") / unquote(link.attrib["Target"])).parts:
        if teil == "/":
            continue
        if teil == "..":
            if not teile:
                raise ValueError("Verweis außerhalb des Archivs")
            teile.pop()
        else:
            teile.append(teil)
    return "/".join(teile)


def _blattpfade(z):
    buch = ET.fromstring(z.read("xl/workbook.xml"))
    blatt = buch.find("./{*}sheets/{*}sheet")
    if blatt is None:
        raise ValueError("Arbeitsmappe ohne erstes Blatt")
    ids = [v for k, v in blatt.attrib.items() if k.endswith("}id")]
    if len(ids) != 1:
        raise ValueError("Ungültige Blattkennung")
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    ziele = {}
    sst = None
    for link in rels.findall("./{*}Relationship"):
        schluessel = link.attrib["Id"]
        if schluessel in ziele:
            raise ValueError("Mehrdeutige XLSX-Verknüpfung")
        ziele[schluessel] = link
        if link.attrib["Type"].endswith("/sharedStrings"):
            if sst is not None:
                raise ValueError("Mehr als eine Texttabelle")
            sst = _ziel(link)
    ziel = ziele.get(ids[0])
    if ziel is None or not ziel.attrib["Type"].endswith("/worksheet"):
        raise ValueError("Erstes Blatt ist keine lesbare Tabelle")
    return _ziel(ziel), sst


def _elemente(z, pfad, elternname, kindname):
    # Nach dem Lesen auch den Eintrag aus der Kinderliste entfernen. clear()
    # allein würde für jede abgearbeitete Zeile einen leeren Knoten behalten.
    with z.open(pfad) as quelle:
        eltern = None
        for ereignis, element in ET.iterparse(quelle, events=("start", "end")):
            name = element.tag.rpartition("}")[2]
            if ereignis == "start":
                if name == elternname:
                    eltern = element
            elif eltern is not None:
                if name == kindname:
                    yield element
                    eltern.remove(element)
                    element.clear()
                elif element is eltern:
                    eltern = None


def _text(knoten):
    # Nur sichtbarer Text, keine phonetischen Anmerkungen (rPh).
    teile = []
    for teil in knoten:
        name = teil.tag.rpartition("}")[2]
        if name == "t":
            teile.append(teil.text or "")
        elif name == "r":
            teile.extend(t.text or "" for t in teil.findall("./{*}t"))
    return "".join(teile)


def _eingabe(zelle, texte, ist_menge=False):
    if zelle is None:
        return None
    if zelle.find("./{*}f") is not None:
        raise ValueError("Formel in der Datenspalte")
    typ = zelle.get("t", "n")
    wert = zelle.findtext("./{*}v", "")
    if typ == "s":
        if not wert.isascii() or not wert.isdecimal() or int(wert) >= len(texte):
            raise ValueError("Ungültige Textreferenz")
        wert = texte[int(wert)]
    elif typ == "inlineStr":
        inline = zelle.find("./{*}is")
        wert = "" if inline is None else _text(inline)
    elif typ not in ("str", "n"):
        raise ValueError(f"Unklarer Typ {typ!r} in {zelle.get('r')}")
    wert = wert.strip()
    if not wert:
        return None
    if not ist_menge and typ != "n":
        return wert
    if not _ZAHL.fullmatch(wert):
        raise ValueError(f"Zahl erwartet in {zelle.get('r')}")
    genau = decimal.Decimal(wert)
    if ist_menge:
        return genau
    if genau.adjusted() > 308 or genau != genau.to_integral_value():
        raise ValueError(f"Ungültige numerische Kennung in {zelle.get('r')}")
    return str(int(genau))


def _spalten(row, nr):
    zuordnung = {}
    for zelle in row.findall("./{*}c"):
        pos = _ZELLE.fullmatch(zelle.get("r", ""))
        if not pos or int(pos.group(2)) != nr or pos.group(1) in zuordnung:
            raise ValueError(f"Mehrdeutige Zellposition in Zeile {nr}")
        zuordnung[pos.group(1)] = zelle
    return zuordnung


def _positionsliste(z, blatt, texte):
    spalten = None
    letzte = 0
    for row in _elemente(z, blatt, "sheetData", "row"):
        letzte = int(row.get("r", letzte + 1))
        felder = _spalten(row, letzte)
        if spalten is None:
            namen = {}
            for buchstaben, feld in felder.items():
                name = _eingabe(feld, texte)
                if name in _KOPF:
                    if name in namen:
                        raise ValueError(f"Doppelte Kopfspalte {name}")
                    namen[name] = buchstaben
            if set(namen) != set(_KOPF):
                raise ValueError("Pflichtspalte fehlt")
            spalten = tuple(namen[f] for f in _KOPF)
            continue
        a, b, c = spalten
        yield (_eingabe(felder.get(a), texte), _eingabe(felder.get(b), texte),
               _eingabe(felder.get(c), texte, ist_menge=True))
    if spalten is None:
        raise ValueError("Keine Kopfzeile")


def lies(xlsx: Path) -> tuple[list[str], list[list[int]], dict]:
    """Artikel, nach Rechnungsnummer geordnete Körbe und Filterstatistik."""
    aus = {"rechnung_leer": 0, "artikel_leer": 0, "menge_fehlt": 0,
           "storno": 0, "menge_nicht_positiv": 0}
    gesammelt = {}
    codes = set()
    zeilen = 0
    with zipfile.ZipFile(xlsx) as z:
        if len(set(z.namelist())) != len(z.infolist()):
            raise ValueError("Doppelte XLSX-Teile")
        blatt, sst = _blattpfade(z)
        texte = [] if not sst else [_text(si) for si in _elemente(z, sst, "sst", "si")]
        for rechnung, artikel, menge in _positionsliste(z, blatt, texte):
            zeilen += 1
            if rechnung is None:
                aus["rechnung_leer"] += 1
            elif artikel is None:
                aus["artikel_leer"] += 1
            elif menge is None:
                aus["menge_fehlt"] += 1
            elif rechnung[0] in "Cc":
                aus["storno"] += 1
            elif menge <= 0:
                aus["menge_nicht_positiv"] += 1
            else:
                codes.add(artikel)
                gesammelt.setdefault(rechnung, set()).add(artikel)
    n, q = len(gesammelt), len(codes)
    if not (1 <= n < 2**20 and 4 <= q < 2**20):
        raise ValueError("GRENZE: n oder q außerhalb des Prüfplans")
    sortiert = sorted(codes, key=str.encode)
    index = {name: j for j, name in enumerate(sortiert)}
    koerbe = [sorted(index[name] for name in gesammelt.pop(nr))
              for nr in sorted(gesammelt, key=str.encode)]
    eindeutig = sum(map(len, koerbe))
    statistik = {"n": n, "q": q, "zeilen": zeilen, "ausgeschlossen": aus,
                 "eindeutige_paare": eindeutig,
                 "duplikate": zeilen - sum(aus.values()) - eindeutig}
    return sortiert, koerbe, statistik
