#!/usr/bin/env python3
"""Fahrt F01 – Beleg für O-003, O-004 und O-006: Was trägt ein Primzahlmodul bei?

O-003  Über ℤ/m gilt die Schranke von Schwartz–Zippel für alle Nichtnullpolynome genau dann,
       wenn m prim ist. Beispiele: Über ℤ/2^k (k ≥ 2) verschwindet das von null verschiedene
       Polynom 2^(k−1)·x·(x+1) an jeder Stelle, über ℤ/15 ebenso 5x³ − 5x.
O-004  Ein Test modulo 2^k übersieht jeden Fehler, der ein Vielfaches von 2^k ist, etwa ein
       gekipptes Bit ab Stelle k. Ein Modul, der keine Zweierpotenz ist, erkennt jedes
       einzelne gekippte Bit, auch ein zusammengesetzter.
O-006  Die Schranke min(1, log|e| / (N · log P)) gilt auch für paarweise teilerfremde,
       zusammengesetzte Moduln; hier geprüft für {4, 9, 25, 49, 121} und e = 1 … 200 000.

Geprüft wird erschöpfend für die genannten Fälle; zufällige Auswahl aus einer Menge wird nicht
simuliert, die Aussage über r/N stützt sich auf den Beweis in FAHRT.md.
Bricht ab, wenn ein Ergebnis von der Erwartung abweicht.

Nur Python-Standardbibliothek.
"""
import math
import sys


def verschwindet_ueberall(koeffizienten, modul: int) -> bool:
    """True, wenn das Polynom (Koeffizienten ab Grad 0) an jeder Stelle modulo 'modul' null ist."""
    return all(sum(c * pow(x, i, modul) for i, c in enumerate(koeffizienten)) % modul == 0 for x in range(modul))


def ist_null_polynom(koeffizienten, modul: int) -> bool:
    return all(c % modul == 0 for c in koeffizienten)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ok = True

    print("O-003  Schwartz–Zippel ohne Körper")
    for k in range(2, 13):
        m = 1 << k
        c = 1 << (k - 1)
        poly = [0, c, c]  # 2^(k−1)·x + 2^(k−1)·x² = 2^(k−1)·x·(x+1)
        if ist_null_polynom(poly, m) or not verschwindet_ueberall(poly, m):
            ok = False
    poly15 = [0, -5, 0, 5]  # 5x³ − 5x
    if ist_null_polynom(poly15, 15) or not verschwindet_ueberall(poly15, 15):
        ok = False
    print("  2^(k−1)·x·(x+1) ist modulo 2^k nicht das Nullpolynom und verschwindet überall (k = 2 … 12).")
    print("  5x³ − 5x ist modulo 15 nicht das Nullpolynom und verschwindet überall.")

    print("O-004  Erkannte Fehler")
    moduln = [
        ("2^32", 2 ** 32, 32, 0),
        ("2^32 − 1 (ungerade, zusammengesetzt)", 2 ** 32 - 1, 64, 10000),
        ("2^61 − 1 (Mersenne-Primzahl)", 2 ** 61 - 1, 64, 10000),
    ]
    bitfehler = [1 << j for j in range(64)]
    vielfache = [t << 32 for t in range(1, 10001)]
    print(f"  {'Modul':<38} {'einzelne Bits 0–63':>19} {'Vielfache von 2^32':>21}")
    for name, m, erwartet_bits, erwartet_vielfache in moduln:
        bits = sum(1 for e in bitfehler if e % m)
        viel = sum(1 for e in vielfache if e % m)
        print(f"  {name:<38} {bits:>12} von 64 {viel:>11} von 10.000")
        if (bits, viel) != (erwartet_bits, erwartet_vielfache):
            ok = False

    print("O-006  Schranke für paarweise teilerfremde, auch zusammengesetzte Moduln")
    auswahl, p_grenze = [4, 9, 25, 49, 121], 3
    verstoesse = 0
    for e in range(1, 200001):
        r = sum(1 for m in auswahl if e % m == 0)
        if r / len(auswahl) > min(1.0, math.log(e) / (len(auswahl) * math.log(p_grenze))) + 1e-12:
            verstoesse += 1
    print(f"  Auswahl {auswahl}, P = {p_grenze}, Fehler e = 1 … 200.000: {verstoesse} Verstöße")
    if verstoesse:
        ok = False

    if not ok:
        print("WIDERSPRUCH zur Erwartung.")
        return 1
    print("Alle Ergebnisse wie erwartet.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
