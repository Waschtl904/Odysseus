#!/usr/bin/env python3
"""Odysseus-Logbuch: nur anhängen, hash-verkettet.

Grenze: Die Kette beweist, dass nichts nachträglich verändert wurde.
Sie beweist nicht, dass ein Eintrag beim Schreiben wahr war.

Befehle:
  neu      --art ART --agent AGENT --text TEXT [--fahrt F01] [--bezug 3 5] [--marken "E1 · NEU-OFFEN · P0"]
  pruefen  prüft die ganze Kette; Exit-Code 1 bei Fehlern
  zeigen   [--letzte N]
  stand    letzte Nummer und Hash-Anfang für den Übergabe-Block

Nur Python-Standardbibliothek. Unter Windows `python`, sonst `python3`.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

GENESIS = "0" * 64
ARTEN = (
    "HANDLUNG",
    "BEOBACHTUNG",
    "HYPOTHESE",
    "GRENZE",
    "VORHERSAGE",
    "AUFDECKUNG",
    "ENTSCHEIDUNG",
    "KORREKTUR",
)
FELDER = ("nr", "zeit", "art", "agent", "fahrt", "text", "bezug", "marken", "vorgaenger", "hash")
EVIDENZ = ("E0", "E1", "E2", "E3", "E4")
NEUHEIT = ("BEKANNT", "NEU-HIER", "NEU-OFFEN", "NEU")
PRUEFUNG = ("P0", "P1", "P2")
AUSGAENGE = ("WIDERLEGT", "SACKGASSE")
AGENT_MUSTER = re.compile(r"^(mensch|ki):[a-z0-9][a-z0-9._-]*$")
FAHRT_MUSTER = re.compile(r"^F\d{2}$")
HASH_MUSTER = re.compile(r"^[0-9a-f]{64}$")
STANDARD_WURZEL = Path(__file__).resolve().parent.parent


class LogbuchFehler(Exception):
    """Ein Eintrag oder das Logbuch verletzt das Protokoll."""


def logbuch_pfad(wurzel: Path) -> Path:
    return Path(wurzel) / "logbuch" / "LOGBUCH.jsonl"


def kanonisch(daten: dict) -> bytes:
    """Reproduzierbare Serialisierung: Schlüssel sortiert, keine Leerzeichen, UTF-8."""
    return json.dumps(daten, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def berechne_hash(eintrag: dict) -> str:
    return hashlib.sha256(kanonisch({k: v for k, v in eintrag.items() if k != "hash"})).hexdigest()


def jetzt() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def lese_zeit(text: str) -> datetime:
    if not isinstance(text, str) or not text.endswith("Z"):
        raise ValueError("Zeit muss in UTC mit 'Z' angegeben sein")
    return datetime.fromisoformat(text[:-1] + "+00:00")


def normalisiere_marken(marken: Optional[str]) -> Optional[str]:
    """Bringt Marken in die Form 'E1 · NEU-OFFEN · P0 [· AUSGANG] [· unter …]'."""
    if marken is None or not str(marken).strip():
        return None
    text = str(marken).strip().strip("[]").strip()
    bedingung = None
    treffer = re.search(r"(?:^|[\s·|,])unter(?=\s|$)", text)
    if treffer:
        bedingung = text[treffer.end():].strip(" ·|,")
        text = text[: treffer.start()]
        if not bedingung:
            raise LogbuchFehler("Marken: nach 'unter' fehlen die Voraussetzungen")
    teile = [t for t in re.split(r"[\s·|,]+", text) if t]
    erlaubt = EVIDENZ + NEUHEIT + PRUEFUNG + AUSGAENGE
    unbekannt = [t for t in teile if t not in erlaubt]
    if unbekannt:
        raise LogbuchFehler(f"Marken: unbekannt {unbekannt}; erlaubt sind {', '.join(erlaubt)}")
    e = [t for t in teile if t in EVIDENZ]
    n = [t for t in teile if t in NEUHEIT]
    p = [t for t in teile if t in PRUEFUNG]
    a = [t for t in teile if t in AUSGAENGE]
    if len(e) != 1 or len(n) != 1 or len(p) != 1 or len(a) > 1:
        raise LogbuchFehler("Marken: genau eine Evidenz-, eine Neuheits- und eine Prüfmarke, höchstens ein Ausgang")
    if n[0] == "NEU" and p[0] != "P2":
        raise LogbuchFehler("Marken: NEU nur zusammen mit P2 (Protokoll, Regel 3)")
    ergebnis = " · ".join(e + n + p + a)
    if bedingung:
        ergebnis += " · unter " + bedingung
    return ergebnis


def lade(wurzel: Path) -> List[dict]:
    pfad = logbuch_pfad(wurzel)
    if not pfad.exists():
        return []
    eintraege = []
    with pfad.open("r", encoding="utf-8-sig") as datei:
        for zeilennr, zeile in enumerate(datei, start=1):
            zeile = zeile.strip()
            if not zeile:
                continue
            try:
                daten = json.loads(zeile)
            except json.JSONDecodeError as fehler:
                raise LogbuchFehler(f"Zeile {zeilennr}: kein gültiges JSON ({fehler.msg})") from None
            if not isinstance(daten, dict):
                raise LogbuchFehler(f"Zeile {zeilennr}: kein JSON-Objekt")
            eintraege.append(daten)
    return eintraege


def pruefe(eintraege: Sequence[dict]) -> Tuple[List[str], List[str]]:
    """Prüft die ganze Kette. Gibt (Fehler, Hinweise) zurück; keine Fehler heißt: in Ordnung."""
    fehler: List[str] = []
    hinweise: List[str] = []
    vorgaenger = GENESIS
    letzte_zeit: Optional[datetime] = None
    arten: Dict[int, str] = {}
    for position, e in enumerate(eintraege, start=1):
        ort = f"Eintrag {position}"
        if sorted(e.keys()) != sorted(FELDER):
            fehler.append(f"{ort}: Felder {sorted(e.keys())} statt {sorted(FELDER)}")
            vorgaenger = e.get("hash", "")
            continue
        if e["nr"] != position or isinstance(e["nr"], bool):
            fehler.append(f"{ort}: Nummer {e['nr']!r} statt {position} – Lücke, Vertauschung oder Doppel")
        if e["art"] not in ARTEN:
            fehler.append(f"{ort}: unbekannte Art {e['art']!r}")
        if not isinstance(e["agent"], str) or not AGENT_MUSTER.match(e["agent"]):
            fehler.append(f"{ort}: Agent {e['agent']!r} hat nicht die Form mensch:name oder ki:name")
        if not isinstance(e["fahrt"], str) or not FAHRT_MUSTER.match(e["fahrt"]):
            fehler.append(f"{ort}: Fahrt {e['fahrt']!r} hat nicht die Form F00, F01, …")
        if not isinstance(e["text"], str) or not e["text"].strip():
            fehler.append(f"{ort}: Text fehlt")
        bezug = e["bezug"]
        if not isinstance(bezug, list) or not all(isinstance(b, int) and not isinstance(b, bool) for b in bezug):
            fehler.append(f"{ort}: Bezug muss eine Liste von Nummern sein")
            bezug = []
        else:
            for b in bezug:
                if not 1 <= b < position:
                    fehler.append(f"{ort}: Bezug auf Nr. {b}, die nicht vor diesem Eintrag liegt")
        if e["art"] == "KORREKTUR" and not bezug:
            fehler.append(f"{ort}: KORREKTUR ohne Bezug auf den berichtigten Eintrag")
        if e["art"] == "AUFDECKUNG" and not any(arten.get(b) == "VORHERSAGE" for b in bezug):
            fehler.append(f"{ort}: AUFDECKUNG ohne Bezug auf eine VORHERSAGE")
        if e["marken"] is not None:
            try:
                if normalisiere_marken(e["marken"]) != e["marken"]:
                    fehler.append(f"{ort}: Marken {e['marken']!r} nicht in Normalform")
            except LogbuchFehler as grund:
                fehler.append(f"{ort}: {grund}")
        try:
            zeit = lese_zeit(e["zeit"])
            if letzte_zeit is not None and zeit < letzte_zeit:
                hinweise.append(f"{ort}: Zeit liegt vor dem vorigen Eintrag – Uhren verschiedener Rechner?")
            letzte_zeit = zeit
        except (TypeError, ValueError):
            fehler.append(f"{ort}: Zeit {e['zeit']!r} ist kein UTC-Zeitstempel")
        if e["vorgaenger"] != vorgaenger:
            fehler.append(f"{ort}: Vorgänger-Hash passt nicht – Kette unterbrochen")
        if not isinstance(e["hash"], str) or not HASH_MUSTER.match(e["hash"]) or berechne_hash(e) != e["hash"]:
            fehler.append(f"{ort}: Hash passt nicht zum Inhalt – Eintrag verändert")
        arten[position] = e["art"]
        vorgaenger = e["hash"]
    return fehler, hinweise


def stand(eintraege: Sequence[dict]) -> Tuple[int, str]:
    if not eintraege:
        return 0, GENESIS
    return eintraege[-1]["nr"], eintraege[-1]["hash"]


def neuer_eintrag(
    wurzel: Path,
    art: str,
    agent: str,
    text: str,
    fahrt: str = "F00",
    bezug: Optional[Sequence[int]] = None,
    marken: Optional[str] = None,
) -> dict:
    """Hängt einen geprüften Eintrag an und gibt ihn zurück. Verweigert, wenn die Kette beschädigt ist."""
    eintraege = lade(wurzel)
    fehler, _ = pruefe(eintraege)
    if fehler:
        raise LogbuchFehler("Logbuch beschädigt, nichts angehängt:\n  " + "\n  ".join(fehler))
    eintrag = {
        "nr": len(eintraege) + 1,
        "zeit": jetzt(),
        "art": str(art).strip().upper(),
        "agent": str(agent).strip(),
        "fahrt": str(fahrt).strip().upper(),
        "text": " ".join(str(text).split()),
        "bezug": sorted(set(int(b) for b in (bezug or []))),
        "marken": normalisiere_marken(marken),
        "vorgaenger": stand(eintraege)[1],
    }
    eintrag["hash"] = berechne_hash(eintrag)
    fehler, _ = pruefe(list(eintraege) + [eintrag])
    if fehler:
        raise LogbuchFehler("Eintrag verweigert:\n  " + "\n  ".join(fehler))
    pfad = logbuch_pfad(wurzel)
    pfad.parent.mkdir(parents=True, exist_ok=True)
    with pfad.open("a", encoding="utf-8", newline="\n") as datei:
        datei.write(json.dumps(eintrag, ensure_ascii=False) + "\n")
    return eintrag


def zeige(eintraege: Sequence[dict], letzte: Optional[int] = None) -> str:
    auswahl = list(eintraege)[-letzte:] if letzte else list(eintraege)
    zeilen = []
    for e in auswahl:
        zeilen.append(f"Nr. {e['nr']} · {e['zeit']} · {e['art']} · {e['agent']} · {e['fahrt']}")
        zeilen.append(f"  {e['text']}")
        extra = []
        if e.get("marken"):
            extra.append(f"[{e['marken']}]")
        if e.get("bezug"):
            extra.append("Bezug: " + ", ".join(f"Nr. {b}" for b in e["bezug"]))
        extra.append(f"Hash {e['hash'][:12]}")
        zeilen.append("  " + " · ".join(extra))
    return "\n".join(zeilen)


def _utf8_ausgabe() -> None:
    for strom in (sys.stdout, sys.stderr):
        if hasattr(strom, "reconfigure"):
            strom.reconfigure(encoding="utf-8", errors="replace")


def main(argv: Optional[Sequence[str]] = None) -> int:
    _utf8_ausgabe()
    parser = argparse.ArgumentParser(description="Odysseus-Logbuch: nur anhängen, hash-verkettet.")
    parser.add_argument("--wurzel", type=Path, default=STANDARD_WURZEL, help="Wurzel des Repos")
    befehle = parser.add_subparsers(dest="befehl", required=True)
    neu = befehle.add_parser("neu", help="Eintrag anhängen")
    neu.add_argument("--art", required=True, help=", ".join(ARTEN))
    neu.add_argument("--agent", required=True, help="mensch:name oder ki:name")
    neu.add_argument("--text", required=True)
    neu.add_argument("--fahrt", default="F00", help="F00 für das ganze Projekt, sonst F01, F02, …")
    neu.add_argument("--bezug", type=int, nargs="*", default=[], help="Nummern früherer Einträge")
    neu.add_argument("--marken", default=None, help='z. B. "E1 · NEU-OFFEN · P0"')
    befehle.add_parser("pruefen", help="ganze Kette prüfen")
    zeigen = befehle.add_parser("zeigen", help="Einträge lesbar ausgeben")
    zeigen.add_argument("--letzte", type=int, default=None)
    befehle.add_parser("stand", help="letzte Nummer und Hash-Anfang")
    args = parser.parse_args(argv)
    try:
        if args.befehl == "neu":
            e = neuer_eintrag(args.wurzel, args.art, args.agent, args.text, args.fahrt, args.bezug, args.marken)
            print(f"Eintrag Nr. {e['nr']} angehängt · Hash {e['hash'][:12]}")
            return 0
        eintraege = lade(args.wurzel)
        if args.befehl == "pruefen":
            fehler, hinweise = pruefe(eintraege)
            for h in hinweise:
                print("Hinweis:", h)
            if fehler:
                for f in fehler:
                    print("FEHLER:", f)
                return 1
            nr, h = stand(eintraege)
            print(f"Logbuch in Ordnung: {nr} Einträge · Stand Nr. {nr} · {h[:12]}")
            return 0
        if args.befehl == "zeigen":
            print(zeige(eintraege, args.letzte) or "Logbuch ist leer.")
            return 0
        if args.befehl == "stand":
            nr, h = stand(eintraege)
            print(f"Nr. {nr} · {h[:12]}" if nr else "Logbuch ist leer.")
            return 0
    except LogbuchFehler as grund:
        print(f"FEHLER: {grund}", file=sys.stderr)
        return 1
    return 2


if __name__ == "__main__":
    sys.exit(main())
