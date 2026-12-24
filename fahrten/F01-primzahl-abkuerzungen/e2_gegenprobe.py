#!/usr/bin/env python3
"""Fahrt F01 – unabhängige Gegenprobe zu den Programmen von Etappe 2 (ki:claude).

Nur synthetische Arbeitsmappen, keine UCI-Daten und keine Zeitmessung. Nicht Teil der
GitHub-Prüfung, denn sie braucht g++ und openpyxl. Am festgelegten Stand in e2/ ändert sie nichts.

1. Kopiert e2/ in ein temporäres Verzeichnis und übersetzt kern.cpp dort mit dem lokalen g++
   als gemeinsame Bibliothek unter dem Namen kern.dll, den pruefer.py erwartet. Das ist nicht der
   festgelegte Windows-Build, sondern eine Gegenprobe der Logik mit einem anderen Compiler.
2. Erzeugt mit openpyxl – einem anderen Schreibweg als die Testmappen von ki:gpt – zufällige
   Mappen mit Zahlen- und Textkennungen, Leerzeichen, führenden Nullen, Groß- und Kleinschreibung,
   Duplikaten, Stornos, fehlenden Werten, Null- und negativen Mengen und vertauschten Spalten.
3. Berechnet die Warenkorbtabelle T unabhängig aus den erzeugten Zeilen und vergleicht sie
   samt Artikelcodes mit K0.bin aus referenz.py.
4. Vergleicht K1, K2 und K3 mit einer Brute-Force-Auslegung des Prüfplans §5 und prüft für jede
   Mappe alle 56 Urteile der Verfahren A–G an K0 bis K5c.

Aufruf: python3 e2_gegenprobe.py [Anzahl Mappen, Standard 30]
"""
import itertools
import os
import random
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

E2 = Path(__file__).resolve().parent / "e2"
FAELLE = ("K0", "K1", "K2", "K3", "K4", "K5a", "K5b", "K5c")


def zeilen_erzeugen(zufall: random.Random):
    rechnungen = [536365 + k for k in range(zufall.randint(25, 45))]
    artikel = [85123, "85123A", "85123a", " 22423 ", "0123", "POST", "post", 71053,
               "Ü-Code", "M", 21730, "84406B", "  84029E", "22752", 10002]
    zeilen = []
    for nr in rechnungen:
        korb = zufall.sample(artikel, zufall.randint(1, 7))
        for code in korb + zufall.sample(korb, min(len(korb), zufall.randint(0, 2))):  # Duplikate
            menge = zufall.choice([1, 2, 3, 6, 12, 24, 0, -1, None]) if zufall.random() < 0.15 \
                else zufall.randint(1, 30)
            kennung = nr if zufall.random() < 0.7 else str(nr)             # Zahl oder Text
            zeilen.append((kennung, code, menge))
    for _ in range(zufall.randint(2, 6)):                                  # Stornos und Lücken
        zeilen.append(("C" + str(zufall.choice(rechnungen)), zufall.choice(artikel), -1))
        zeilen.append(("c" + str(zufall.choice(rechnungen)), zufall.choice(artikel), 2))
        zeilen.append((None, zufall.choice(artikel), 1))
        zeilen.append((zufall.choice(rechnungen), None, 1))
    zufall.shuffle(zeilen)
    return zeilen


def mappe_schreiben(pfad: Path, zeilen, zufall: random.Random):
    from openpyxl import Workbook
    kopf = ["Description", "Quantity", "InvoiceNo", "UnitPrice", "StockCode"]
    zufall.shuffle(kopf)
    wb = Workbook()
    ws = wb.active
    ws.append(kopf)
    for rechnung, code, menge in zeilen:
        werte = {"InvoiceNo": rechnung, "StockCode": code, "Quantity": menge,
                 "Description": "egal", "UnitPrice": 1.25}
        ws.append([werte[k] for k in kopf])
    wb.save(pfad)


def tabelle_unabhaengig(zeilen):
    """Datenregel des Prüfplans §2, eigenständig umgesetzt."""
    def kennung(wert):
        if wert is None:
            return None
        text = str(int(wert)) if isinstance(wert, int) else wert.strip()
        return text or None

    koerbe = {}
    for rechnung, code, menge in zeilen:
        r, a = kennung(rechnung), kennung(code)
        if r is None or a is None or menge is None or r[0] in "Cc" or menge <= 0:
            continue
        koerbe.setdefault(r, set()).add(a)
    codes = sorted({a for korb in koerbe.values() for a in korb}, key=str.encode)
    index = {a: j for j, a in enumerate(codes)}
    q = len(codes)
    t = [[0] * q for _ in range(q)]
    for korb in koerbe.values():
        for a, b in itertools.product(korb, repeat=2):
            t[index[a]][index[b]] += 1
    return codes, t, len(koerbe)


def k0_lesen(pfad: Path):
    daten = pfad.read_bytes()
    assert daten[:4] == b"ODY1"
    q, pos, codes = struct.unpack_from("<I", daten, 4)[0], 8, []
    for _ in range(q):
        laenge = struct.unpack_from("<I", daten, pos)[0]
        codes.append(daten[pos + 4:pos + 4 + laenge].decode("utf-8"))
        pos += 4 + laenge
    werte = struct.unpack_from(f"<{q * q}Q", daten, pos)
    return codes, [list(werte[i * q:(i + 1) * q]) for i in range(q)]


def paare(t):
    for i in range(len(t)):
        for j in range(i + 1, len(t)):
            yield i, j, t[i][j], min(t[i][i], t[j][j]) - t[i][j]


def k1_soll(t, rang):
    optionen = []
    for i, j, ab, zu in paare(t):
        if ab:
            optionen.append((i, j, -1))
        if zu:
            optionen.append((i, j, 1))
    return optionen[rang], len(optionen)


def k2_soll(t, nur_obere_dreiecke=True):
    """Erstes zulässiges Tupel in lexikografischer Reihenfolge.

    nur_obere_dreiecke: alle vier genannten Paare (i,j), (k,l), (i,k), (j,l) mit kleinerem Index
    zuerst, wie es „Für Paare gilt i < j" nahelegt. Sonst beliebige verschiedene Indizes."""
    q = len(t)
    def plus(a, b):
        return t[a][b] < min(t[a][a], t[b][b])
    def minus(a, b):
        return t[a][b] > 0
    for i, j, k, l in itertools.permutations(range(q), 4):
        if nur_obere_dreiecke and not (i < j and k < l and i < k and j < l):
            continue
        if plus(i, j) and plus(k, l) and minus(i, k) and minus(j, l):
            return i, j, k, l
    return None


def k3_soll(t):
    for exponent in range(19, -1, -1):
        schritt = 1 << exponent
        for i, j, ab, zu in paare(t):
            if ab >= schritt:
                return exponent, (i, j, -schritt)
            if zu >= schritt:
                return exponent, (i, j, schritt)
    return None


def main() -> int:
    anzahl = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    with tempfile.TemporaryDirectory() as tmp:
        kopie = Path(tmp) / "e2"
        shutil.copytree(E2, kopie, ignore=shutil.ignore_patterns("*.dll", "*.exe", "__pycache__"))
        subprocess.run(["g++", "-std=c++17", "-O2", "-DNDEBUG", "-shared", "-fPIC",
                        "kern.cpp", "-o", "kern.dll"], cwd=kopie, check=True)
        sys.path.insert(0, str(kopie))
        import pruefer
        import referenz
        zufall = random.Random(20261224)
        geprueft = abweichende_k2_auslegung = 0
        for nr in range(anzahl):
            zeilen = zeilen_erzeugen(zufall)
            mappe = Path(tmp) / f"mappe{nr}.xlsx"
            mappe_schreiben(mappe, zeilen, zufall)
            codes, t, n = tabelle_unabhaengig(zeilen)
            y = Path(tmp) / f"y{nr}"
            y.mkdir()
            rang_k1 = zufall.randrange(10 ** 6)
            with patch("referenz.secrets.randbelow", side_effect=lambda k: rang_k1 % k):
                try:
                    info = referenz.erzeuge(mappe, y)
                except referenz.Grenze:
                    continue
            geprueft += 1
            # 3. Tabelle und Codes
            assert (info["n"], info["q"]) == (n, len(codes)), nr
            assert k0_lesen(y / "K0.bin") == (codes, t), f"K0 weicht ab, Mappe {nr}"
            # 4. Fälle gegen die Brute-Force-Auslegung
            mut = info["mutationen"]
            soll_k1, optionen = k1_soll(t, rang_k1 % mut["K1"]["optionen"])
            assert mut["K1"]["optionen"] == optionen and mut["K1"]["delta"] == [soll_k1], nr
            assert tuple(mut["K2"]["tupel"]) == k2_soll(t), f"K2 weicht ab, Mappe {nr}"
            abweichende_k2_auslegung += k2_soll(t, False) != k2_soll(t)
            assert (mut["K3"]["t"], tuple(mut["K3"]["delta"][0])) == k3_soll(t), nr
            # Alle 56 Urteile; der Prüfer liest die Mappe jedes Mal selbst
            statistik = {k: info[k] for k in ("n", "q", "zeilen", "ausgeschlossen",
                                              "eindeutige_paare", "duplikate")}
            alt = os.getcwd()
            os.chdir(y)
            try:
                for fall, v in itertools.product(FAELLE, "ABCDEFG"):
                    log = None if v in "AB" else Path(f"{fall}-{v}.zufall")
                    z = pruefer.entscheide(mappe, fall + ".bin", v, log)
                    assert z["ist"] == info["soll"][fall], (nr, fall, v)
                    assert z["statistik"] == statistik, (nr, fall, v)
            finally:
                os.chdir(alt)
        print(f"{geprueft} von {anzahl} Mappen auswertbar (sonst kein K2-Tupel, also GRENZE).")
        print("T und Artikelcodes aus referenz.py stimmen mit der unabhängigen Rechnung überein.")
        print("K1, K2 und K3 entsprechen der Brute-Force-Auslegung des Prüfplans.")
        print(f"Alle {geprueft * 56} Urteile der Verfahren A–G wie erwartet.")
        print(f"K2 mit beliebigen statt aufsteigend notierten Paaren wiche in {abweichende_k2_auslegung} "
              f"von {geprueft} Mappen ab.")
    return 0 if geprueft else 1


if __name__ == "__main__":
    sys.exit(main())
