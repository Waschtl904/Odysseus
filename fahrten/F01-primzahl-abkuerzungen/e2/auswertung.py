"""F01-E2/1.0, ki:gpt. Reine Auswertung der JSONL-Aufrufe nach Prüfplan §§5–7.

Die Datei wird nur gelesen. Quotienten und Mediane stehen im Bericht als exakte
Bruchstrings. Die inhaltliche Richtigkeit der Dateien hinter den Kennungen,
die Zufallsqualität und das Gerät kann das Rohprotokoll allein nicht belegen.
"""
import json
import re
import sys
from decimal import Decimal
from fractions import Fraction
from pathlib import Path, PureWindowsPath
from statistics import median

VERSUCH = "F01-E2/1.0"
VERFAHREN = "ABCDEFG"
FAELLE = ("K0", "K1", "K2", "K3", "K4", "K5a", "K5b", "K5c")
K6 = ("komponente", "K6", 0, 0, "-")
FELDER = ("phase", "fall", "block", "position", "variante")
HASH = re.compile(r"[0-9a-fA-F]{64}")
DEZIMAL = re.compile(r"[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]{1,3})?")
GRENZE = "GRENZE"


def reihenfolge():
    """Unabhängig vom Laufprogramm aus der Positionsformel ableiten."""
    for fall in FAELLE:
        for i, v in enumerate(VERFAHREN, 1):
            yield "funktion", fall, 0, i, v
    for block in range(1, 15):
        for i in range(7):
            j = (block - 1 + (i if block <= 7 else 6 - i)) % 7
            yield "haupt", "K0", block, i + 1, VERFAHREN[j]
    for block in range(1, 4):
        for i in range(7):
            j = (i + block - 1) % 7
            yield "diagnose", "K" + str(block), block, i + 1, VERFAHREN[j]


def eindeutig(paare):
    obj = {}
    for k, v in paare:
        if k in obj:
            raise ValueError("Doppelter JSON-Schlüssel")
        obj[k] = v
    return obj


def unzulaessig(_):
    raise ValueError("Nicht endliche Zahl")


def lesen(pfad):
    with Path(pfad).open(encoding="utf-8-sig") as datei:
        for nr, zeile in enumerate(datei, 1):
            try:
                yield json.loads(zeile, object_pairs_hook=eindeutig,
                                 parse_constant=unzulaessig)
            except (ValueError, RecursionError) as exc:
                raise ValueError(f"Zeile {nr} nicht lesbar ({exc})") from exc


def text(wert):
    return isinstance(wert, str) and bool(wert.strip())


def pruefen(zeilen):
    fehler, warnungen, aufrufe = [], [], []
    eingaben, zufall, builds = {}, set(), set()
    zeit, energie = {}, {}
    sollfolge = list(reihenfolge())
    nummer = komponenten = 0
    for nr, z in enumerate(zeilen, 1):
        def falsch(grund):
            fehler.append(f"Zeile {nr}: {grund}")

        if not isinstance(z, dict):
            falsch("JSON-Objekt fehlt")
            continue
        if z.get("versuch") != VERSUCH:
            falsch("Versuchskennung")
        build = z.get("build_sha256")
        if not text(build) or not HASH.fullmatch(build):
            falsch("Buildkennung")
        else:
            builds.add(build.lower())
        if any(type(z.get(k)) is not int for k in ("block", "position", "exitcode")):
            falsch("Block, Position oder Exitcode fehlt oder ist keine ganze Zahl")
            continue
        if z["exitcode"] != 0:
            falsch("Exitcode ungleich null")
        if z.get("abweichung") is not None:
            falsch("Abweichung protokolliert")
        schluessel = tuple(z.get(k) for k in FELDER)
        if z.get("phase") == "komponente":
            komponenten += 1
            if schluessel != K6 or nummer > len(FAELLE) * 7:
                falsch("K6 außerhalb der Funktionsprüfung oder falsche Kennung")
            if z.get("soll") != "BESTANDEN" or z.get("ist") != "BESTANDEN":
                falsch("K6 nicht bestanden")
            continue
        nummer += 1
        if nummer > len(sollfolge) or schluessel != sollfolge[nummer - 1]:
            falsch("Falsche Reihenfolge, Wiederholung oder fehlender Pflichtfall")
            continue
        phase, fall, block, position, v = schluessel
        erwartet = "ANNEHMEN" if fall == "K0" else "ABLEHNEN"
        if z.get("soll") != erwartet or z.get("ist") != erwartet:
            falsch("Soll- oder Ist-Urteil weicht ab")
        h = z.get("eingabe_sha256")
        if not text(h) or not HASH.fullmatch(h):
            falsch("Eingabekennung")
        elif eingaben.setdefault(fall, h.lower()) != h.lower():
            falsch("Geänderte Eingabekennung im selben Fall")
        if "abweichung" not in z or "zufallsprotokoll" not in z:
            falsch("Pflichtfeld abweichung oder zufallsprotokoll fehlt")
        erlaubt = (0,) if v in "AB" or fall in FAELLE[4:] else (
            (1,) if fall == "K0" else (0, 1))
        if type(z.get("runden")) is not int or z["runden"] not in erlaubt:
            falsch("Unzulässige Rundenzahl")
        datei = z.get("zufallsprotokoll")
        if v in "AB":
            if datei is not None:
                falsch("Zufallsprotokoll bei exaktem Verfahren")
        elif not text(datei):
            falsch("Zufallsprotokoll fehlt")
        else:
            pfad = PureWindowsPath(datei)
            if pfad.anchor or not pfad.parts or ".." in pfad.parts or ":" in datei:
                falsch("Kein gültiger relativer Protokollpfad")
            if pfad in zufall:
                falsch("Wiederverwendeter Protokollpfad")
            zufall.add(pfad)

        t = z.get("zeit_ns")
        if type(t) is not int or t <= 0:
            falsch("Wandzeit fehlt oder ungültig")
        elif phase == "haupt":
            zeit[block, v] = t
        aufruf = dict(zip(FELDER, schluessel))
        aufruf["zeit_ns"] = t if type(t) is int else None
        for feld, minimum, ausgabe, teiler in (
                ("cpu_ns", 0, "cpu_s", 10**9), ("peak_bytes", 1, "spitze_MiB", 2**20)):
            wert = z.get(feld)
            if type(wert) is int and wert >= minimum:
                aufruf[ausgabe] = str(Decimal(wert) / teiler)
            else:
                aufruf[ausgabe] = None
                warnungen.append(f"Zeile {nr}: {feld} fehlt oder ungültig")
        j, d, grund = (z.get(k) for k in ("joule", "domaene", "energie_fehler"))
        gueltig = (all(k in z for k in ("joule", "domaene", "energie_fehler"))
                    and text(d) and grund is None and text(j) and len(j) <= 128
                    and DEZIMAL.fullmatch(j) and Decimal(j) > 0)
        if gueltig and phase == "haupt":
            energie.setdefault(d, {})[block, v] = Fraction(Decimal(j))
        if not gueltig and not (j is None and text(grund) and
                                "joule" in z and "domaene" in z):
            warnungen.append(f"Zeile {nr}: ungültige Energieangabe")
        aufruf.update(joule=j if gueltig else None, domaene=d if text(d) else None,
                      energie_fehler=None if gueltig else (
                          grund if text(grund) else "Ungültige Energieangabe"))
        aufrufe.append(aufruf)
    if nummer != len(sollfolge):
        fehler.append(f"{nummer} statt {len(sollfolge)} Tabellenaufrufe")
    if komponenten != 1:
        fehler.append(f"{komponenten} statt einer K6-Zeile")
    if len(builds) != 1:
        fehler.append("Buildkennung fehlt oder wechselt")
    return fehler, warnungen, aufrufe, zeit, energie


def paar(werte, v, r):
    quotienten = []
    for b in range(1, 15):
        a, basis = werte.get((b, v)), werte.get((b, r))
        quotienten.append(None if a is None or basis is None else Fraction(a, basis))
    reihe = [None if q is None else 1 - q for q in quotienten]
    voll = None not in reihe
    mitte = median(reihe) if voll else None
    siege = sum(x > 0 for x in reihe) if voll else None
    return {
        "quotienten": [str(q) if q is not None else None for q in quotienten],
        "einsparungen": [str(x) if x is not None else None for x in reihe],
        "median_einsparung": str(mitte) if voll else None,
        "strikte_siege": siege,
    }, voll and mitte >= Fraction(1, 10) and siege >= 11


def vergleichen(werte, gesperrt):
    paare, gewinnt = {}, set()
    for v in VERFAHREN:
        for r in VERFAHREN:
            if v == r:
                continue
            paare[v + r], kriterium = paar(werte, v, r)
            if kriterium and not gesperrt:
                gewinnt.add(v + r)
    for vr, daten in paare.items():
        daten["urteil"] = ("VORTEIL" if vr in gewinnt else
                           "NACHTEIL" if vr[::-1] in gewinnt else GRENZE)

    def frage(kandidaten, positiv, negativ):
        sieger = [v for v in kandidaten if all(v + r in gewinnt for r in positiv)]
        gegner = {v: [r for r in negativ if r + v in gewinnt] for v in kandidaten}
        entscheidung = ("DAFÜR" if sieger else "DAGEGEN" if all(gegner.values()) else GRENZE)
        return dict(entscheidung=entscheidung, sieger=sieger, ueberlegene_gegner=gegner)

    return dict(teilfrage_1=frage("CDEFG", "AB", "AB"),
                teilfrage_2=frage("DF", "ABCEG", "CEG"), paare=paare)


def auswerten(zeilen):
    fehler, warnungen, aufrufe, zeit, energie = pruefen(zeilen)
    dom = {d: vergleichen(werte, bool(fehler)) for d, werte in energie.items()}
    return dict(versuch=VERSUCH, status=GRENZE if fehler else "AUSWERTBAR",
                fehler=fehler, warnungen=warnungen, aufrufe=aufrufe,
                zeit=vergleichen(zeit, bool(fehler)),
                energie_nach_domaene=dom,
                energie_hinweis=("Je Domäne nur vollständige Messpaare werten."
                                 if dom else "GRENZE, keine gültigen Hauptmessungen."),
                legende="VR bedeutet V gegenüber R. Quotienten V/R, Einsparungen 1−V/R, "
                        "jeweils in Blockreihenfolge. Fehlende Werte sind null.")


def main(argv):
    try:
        if len(argv) != 1:
            raise ValueError("Aufruf mit genau einer JSONL-Datei erforderlich")
        bericht = auswerten(lesen(argv[0]))
    except (OSError, ValueError, RecursionError) as exc:
        bericht = auswerten([])
        bericht["fehler"] = [str(exc)]
    print(json.dumps(bericht, ensure_ascii=True, allow_nan=False, indent=2))
    return 2 if bericht["fehler"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
