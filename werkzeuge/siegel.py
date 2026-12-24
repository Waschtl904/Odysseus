#!/usr/bin/env python3
"""Odysseus-Siegel: Vorhersagen versiegeln und nach dem Test aufdecken.

Fingerabdruck = SHA-256 von (Klartext + "|" + Salz); Zeilenenden werden vorher auf \\n gebracht.
Öffentlich, in siegel/Sxxx.json: Fingerabdruck, Titel, Agent, Fahrt, Zeit, Logbuch-Nummer.
Privat bis zum Aufdecken, in .versiegelt/ (wird nie hochgeladen): Klartext und Salz.

Grenze: Ein Siegel beweist, dass der Klartext beim Versiegeln feststand.
Wann das war, belegen der Logbuch-Eintrag und der Commit, der das Siegel enthält.

Befehle:
  versiegeln DATEI --titel TITEL --agent AGENT [--fahrt F01]
  aufdecken  ID --agent AGENT [--datei KLARTEXT --salz SALZ]
  pruefen

Nur Python-Standardbibliothek. Unter Windows `python`, sonst `python3`.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import secrets
import sys
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
import logbuch as lb  # noqa: E402

ID_MUSTER = re.compile(r"^S\d{3,}$")
FINGERABDRUCK_MUSTER = re.compile(r"^[0-9a-f]{64}$")
SIEGEL_FELDER = ("id", "titel", "agent", "fahrt", "zeit", "fingerabdruck", "logbuch_nr")
MIN_SALZ = 16


class SiegelFehler(Exception):
    """Ein Siegel lässt sich nicht anlegen, aufdecken oder bestätigen."""


def normalisiere(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def fingerabdruck(klartext: str, salz: str) -> str:
    return hashlib.sha256((normalisiere(klartext) + "|" + salz).encode("utf-8")).hexdigest()


def siegel_ordner(wurzel: Path) -> Path:
    return Path(wurzel) / "siegel"


def privat_ordner(wurzel: Path) -> Path:
    return Path(wurzel) / ".versiegelt"


def naechste_id(wurzel: Path) -> str:
    ordner = siegel_ordner(wurzel)
    nummern = [int(p.stem[1:]) for p in ordner.glob("S*.json") if ID_MUSTER.match(p.stem)] if ordner.exists() else []
    return "S{:03d}".format(max(nummern) + 1 if nummern else 1)


def schreibe(pfad: Path, text: str) -> None:
    pfad.parent.mkdir(parents=True, exist_ok=True)
    with pfad.open("w", encoding="utf-8", newline="\n") as datei:
        datei.write(text)


def lade_siegel(wurzel: Path, sid: str) -> dict:
    pfad = siegel_ordner(wurzel) / f"{sid}.json"
    if not pfad.exists():
        raise SiegelFehler(f"Siegel {sid} gibt es nicht ({pfad})")
    return json.loads(pfad.read_text(encoding="utf-8-sig"))


def versiegeln(
    wurzel: Path,
    datei: Path,
    titel: str,
    agent: str,
    fahrt: str = "F00",
    salz: Optional[str] = None,
) -> dict:
    """Versiegelt die Vorhersage in DATEI. Gibt das öffentliche Siegel plus 'warnungen' zurück."""
    agent = str(agent).strip()
    fahrt = str(fahrt).strip().upper()
    if not lb.AGENT_MUSTER.match(agent):
        raise SiegelFehler(f"Agent {agent!r} hat nicht die Form mensch:name oder ki:name")
    if not lb.FAHRT_MUSTER.match(fahrt):
        raise SiegelFehler(f"Fahrt {fahrt!r} hat nicht die Form F00, F01, …")
    fehler, _ = lb.pruefe(lb.lade(wurzel))
    if fehler:
        raise SiegelFehler("Logbuch beschädigt, nichts versiegelt:\n  " + "\n  ".join(fehler))
    klartext = normalisiere(Path(datei).read_text(encoding="utf-8-sig"))
    if not klartext.strip():
        raise SiegelFehler("Die Vorhersage ist leer.")
    titel = " ".join(str(titel).split())
    if not titel:
        raise SiegelFehler("Ein öffentlicher Titel ist nötig.")
    salz = salz if salz is not None else secrets.token_hex(16)
    if len(salz) < MIN_SALZ or salz != salz.strip() or "\n" in salz:
        raise SiegelFehler(f"Salz ungeeignet: mindestens {MIN_SALZ} Zeichen, ohne Leerzeichen am Rand und ohne Zeilenumbruch.")
    warnungen = []
    try:
        relativ = Path(datei).resolve().relative_to(Path(wurzel).resolve())
        if relativ.parts and relativ.parts[0] != ".versiegelt":
            warnungen.append(f"Die Ausgangsdatei {relativ} liegt im Repo – vor dem Commit löschen oder außerhalb aufbewahren.")
    except ValueError:
        pass
    sid = naechste_id(wurzel)
    fp = fingerabdruck(klartext, salz)
    # 1. privat sichern: ohne Klartext und Salz ließe sich das Siegel nie aufdecken
    schreibe(privat_ordner(wurzel) / f"{sid}.md", klartext)
    schreibe(privat_ordner(wurzel) / f"{sid}.salz", salz + "\n")
    # 2. Fingerabdruck in die Hash-Kette
    eintrag = lb.neuer_eintrag(wurzel, "VORHERSAGE", agent, f"Versiegelt: {sid} – {titel} · Fingerabdruck {fp}", fahrt=fahrt)
    # 3. öffentliches Siegel
    siegel = {
        "id": sid,
        "titel": titel,
        "agent": eintrag["agent"],
        "fahrt": eintrag["fahrt"],
        "zeit": eintrag["zeit"],
        "fingerabdruck": fp,
        "logbuch_nr": eintrag["nr"],
    }
    schreibe(siegel_ordner(wurzel) / f"{sid}.json", json.dumps(siegel, ensure_ascii=False, indent=2) + "\n")
    return dict(siegel, warnungen=warnungen)


def aufdecken(
    wurzel: Path,
    sid: str,
    agent: str,
    datei: Optional[Path] = None,
    salz: Optional[str] = None,
) -> dict:
    """Deckt ein Siegel auf, wenn Klartext und Salz zum Fingerabdruck passen."""
    siegel = lade_siegel(wurzel, sid)
    ziel = siegel_ordner(wurzel) / f"{sid}.aufgedeckt.md"
    if ziel.exists():
        raise SiegelFehler(f"{sid} ist bereits aufgedeckt.")
    quelle = Path(datei) if datei else privat_ordner(wurzel) / f"{sid}.md"
    if not quelle.exists():
        raise SiegelFehler(f"Klartext fehlt ({quelle}). Ohne Klartext und Salz bleibt {sid} versiegelt.")
    klartext = normalisiere(quelle.read_text(encoding="utf-8-sig"))
    if salz is None:
        salz_pfad = privat_ordner(wurzel) / f"{sid}.salz"
        if not salz_pfad.exists():
            raise SiegelFehler(f"Salz fehlt ({salz_pfad}). Ohne Klartext und Salz bleibt {sid} versiegelt.")
        salz = salz_pfad.read_text(encoding="utf-8-sig").strip()
    if fingerabdruck(klartext, salz) != siegel["fingerabdruck"]:
        raise SiegelFehler("Klartext oder Salz passen nicht zum Siegel – nichts aufgedeckt.")
    eintrag = lb.neuer_eintrag(
        wurzel, "AUFDECKUNG", agent, f"Aufgedeckt: {sid} – {siegel['titel']}",
        fahrt=siegel["fahrt"], bezug=[siegel["logbuch_nr"]],
    )
    kopf = "\n".join([
        "---",
        f"id: {sid}",
        f"titel: {siegel['titel']}",
        f"versiegelt: {siegel['zeit']} (Logbuch Nr. {siegel['logbuch_nr']})",
        f"aufgedeckt: {eintrag['zeit']} (Logbuch Nr. {eintrag['nr']})",
        f"fingerabdruck: {siegel['fingerabdruck']}",
        f"salz: {salz}",
        "---",
    ])
    schreibe(ziel, kopf + "\n" + klartext)
    return {"id": sid, "logbuch_nr": eintrag["nr"]}


def lies_aufgedeckt(pfad: Path) -> Tuple[Dict[str, str], str]:
    text = normalisiere(pfad.read_text(encoding="utf-8-sig"))
    if not text.startswith("---\n"):
        raise SiegelFehler(f"{pfad.name}: Kopf fehlt")
    ende = text.find("\n---\n", 3)
    if ende < 0:
        raise SiegelFehler(f"{pfad.name}: Kopf nicht abgeschlossen")
    felder = {}
    for zeile in text[4:ende].split("\n"):
        schluessel, _, wert = zeile.partition(":")
        felder[schluessel.strip()] = wert.strip()
    return felder, text[ende + 5:]


def pruefe_siegel(wurzel: Path) -> Tuple[List[str], List[str]]:
    """Prüft alle Siegel gegen Logbuch und Aufdeckungen. Gibt (Fehler, Hinweise) zurück."""
    fehler: List[str] = []
    hinweise: List[str] = []
    try:
        eintraege = lb.lade(wurzel)
    except lb.LogbuchFehler as grund:
        return [f"Logbuch nicht lesbar: {grund}"], []
    nach_nr = {e.get("nr"): e for e in eintraege}
    ordner = siegel_ordner(wurzel)
    dateien = sorted(ordner.glob("S*.json")) if ordner.exists() else []
    bekannt = set()
    for pfad in dateien:
        sid = pfad.stem
        if not ID_MUSTER.match(sid):
            continue
        bekannt.add(sid)
        try:
            siegel = json.loads(pfad.read_text(encoding="utf-8-sig"))
        except json.JSONDecodeError:
            fehler.append(f"{sid}: kein gültiges JSON")
            continue
        if not isinstance(siegel, dict) or sorted(siegel) != sorted(SIEGEL_FELDER):
            fehler.append(f"{sid}: Felder passen nicht zu {list(SIEGEL_FELDER)}")
            continue
        if siegel["id"] != sid:
            fehler.append(f"{sid}: id im Inhalt ist {siegel['id']!r}")
        fp = siegel["fingerabdruck"]
        if not isinstance(fp, str) or not FINGERABDRUCK_MUSTER.match(fp):
            fehler.append(f"{sid}: Fingerabdruck hat nicht die Form eines SHA-256")
            continue
        e = nach_nr.get(siegel["logbuch_nr"])
        text = e.get("text", "") if e else ""
        if e is None or e.get("art") != "VORHERSAGE" or fp not in text or f"{sid} " not in text:
            fehler.append(f"{sid}: passt nicht zum VORHERSAGE-Eintrag Nr. {siegel['logbuch_nr']} im Logbuch")
        aufgedeckt = ordner / f"{sid}.aufgedeckt.md"
        if aufgedeckt.exists():
            try:
                felder, klartext = lies_aufgedeckt(aufgedeckt)
            except SiegelFehler as grund:
                fehler.append(str(grund))
                continue
            if felder.get("id") != sid or felder.get("fingerabdruck") != fp:
                fehler.append(f"{sid}: Kopf der Aufdeckung passt nicht zum Siegel")
            if fingerabdruck(klartext, felder.get("salz", "")) != fp:
                fehler.append(f"{sid}: aufgedeckter Klartext passt nicht zum Fingerabdruck – verändert")
            if not any(x.get("art") == "AUFDECKUNG" and siegel["logbuch_nr"] in x.get("bezug", []) for x in eintraege):
                fehler.append(f"{sid}: kein AUFDECKUNG-Eintrag im Logbuch")
        else:
            hinweise.append(f"{sid}: noch versiegelt – {siegel['titel']}")
    if ordner.exists():
        for pfad in sorted(ordner.glob("S*.aufgedeckt.md")):
            if pfad.name.split(".")[0] not in bekannt:
                fehler.append(f"{pfad.name}: Aufdeckung ohne Siegel")
    for e in eintraege:
        if e.get("art") == "VORHERSAGE":
            treffer = re.match(r"^Versiegelt: (S\d{3,}) ", e.get("text", ""))
            if treffer and treffer.group(1) not in bekannt:
                fehler.append(f"Logbuch Nr. {e.get('nr')}: Siegel {treffer.group(1)} fehlt in siegel/")
    return fehler, hinweise


def main(argv: Optional[Sequence[str]] = None) -> int:
    lb._utf8_ausgabe()
    parser = argparse.ArgumentParser(description="Odysseus-Siegel: Vorhersagen versiegeln und aufdecken.")
    parser.add_argument("--wurzel", type=Path, default=lb.STANDARD_WURZEL, help="Wurzel des Repos")
    befehle = parser.add_subparsers(dest="befehl", required=True)
    v = befehle.add_parser("versiegeln", help="Vorhersage versiegeln")
    v.add_argument("datei", type=Path)
    v.add_argument("--titel", required=True, help="öffentlicher Titel, der nichts vom Inhalt verrät")
    v.add_argument("--agent", required=True, help="mensch:name oder ki:name")
    v.add_argument("--fahrt", default="F00")
    a = befehle.add_parser("aufdecken", help="Siegel nach dem Test aufdecken")
    a.add_argument("id")
    a.add_argument("--agent", required=True, help="wer aufdeckt")
    a.add_argument("--datei", type=Path, default=None, help="Klartext, falls nicht in .versiegelt/")
    a.add_argument("--salz", default=None, help="Salz, falls nicht in .versiegelt/")
    befehle.add_parser("pruefen", help="alle Siegel prüfen")
    args = parser.parse_args(argv)
    try:
        if args.befehl == "versiegeln":
            s = versiegeln(args.wurzel, args.datei, args.titel, args.agent, args.fahrt)
            print(f"Versiegelt: {s['id']} · Logbuch Nr. {s['logbuch_nr']} · Fingerabdruck {s['fingerabdruck'][:12]}…")
            print(f"Klartext und Salz liegen in {privat_ordner(args.wurzel)} – bis zum Aufdecken aufbewahren, nie hochladen.")
            for w in s["warnungen"]:
                print("ACHTUNG:", w)
            return 0
        if args.befehl == "aufdecken":
            r = aufdecken(args.wurzel, args.id, args.agent, args.datei, args.salz)
            print(f"Aufgedeckt: {r['id']} · Logbuch Nr. {r['logbuch_nr']}")
            return 0
        if args.befehl == "pruefen":
            fehler, hinweise = pruefe_siegel(args.wurzel)
            for h in hinweise:
                print("Hinweis:", h)
            if fehler:
                for f in fehler:
                    print("FEHLER:", f)
                return 1
            print("Siegel in Ordnung.")
            return 0
    except (SiegelFehler, lb.LogbuchFehler) as grund:
        print(f"FEHLER: {grund}", file=sys.stderr)
        return 1
    return 2


if __name__ == "__main__":
    sys.exit(main())
