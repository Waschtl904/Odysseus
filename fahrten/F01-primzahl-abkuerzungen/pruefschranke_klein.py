#!/usr/bin/env python3
"""Fahrt F01 – verkleinerte, erschöpfende Gegenprüfung zu O-005 und Beleg für O-007.

Kernschritt von O-005 (Prüfplan §4): Ist 0 < |a| < 2^A und liegen u, v in {0, …, 2^R − 1},
so ist a·(u − v) ≡ 0 (mod m) für m ≥ 2^(A+R) nur mit u = v möglich. Also erfüllt höchstens
ein Wert u die Gleichung a·u + c ≡ 0 (mod m) – gleich, ob m prim ist oder nicht.
Im Prüfplan: A = 20, R = 40, m ≥ 2^60.

O-007: Für eine Primzahl p genügt schon p > 2^A und p ≥ 2^R, weil ℤ/p keine Nullteiler hat.
Ein zusammengesetzter Modul derselben oder größerer Größe kann dagegen mehrere Lösungen haben.
Für Zweierpotenzen liegt die Grenze genau bei 2^(A+R−1), im Prüfplan bei 2^59: Mit a = 2^(A−1)
hat a·u ≡ 0 (mod 2^(A+R−2)) die zwei Lösungen u = 0 und u = 2^(R−1).

Hier mit A = 4, R = 6: Gezählt wird für jedes a ≠ 0 mit |a| < 16 die größte Zahl von Werten
u in 0 … 63, die denselben Rest a·u mod m haben – das ist die größte Lösungszahl über alle c.

Nur Python-Standardbibliothek.
"""
import sys
from collections import Counter

A, R = 4, 6


def groesste_loesungszahl(m: int) -> int:
    best = 0
    for a in range(-(2 ** A - 1), 2 ** A):
        if a:
            best = max(best, max(Counter((a * u) % m for u in range(2 ** R)).values()))
    return best


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    faelle = [
        # (Modul, Beschreibung, erfüllt der Modul den Kernschritt – höchstens eine Lösung?)
        (2 ** 10, "2^10 = 1024, Zweierpotenz, ≥ 2^(A+R)", True),
        (1025, "1025 = 5² · 41, zusammengesetzt, ≥ 2^(A+R)", True),
        (1031, "1031, Primzahl, ≥ 2^(A+R)", True),
        (2 ** 9, "2^9 = 512, Zweierpotenz, genau 2^(A+R−1)", True),
        (67, "67, Primzahl knapp über 2^R = 64", True),
        (2 ** 8, "2^8 = 256, Zweierpotenz, größer als 67", False),
        (100, "100 = 2² · 5², zusammengesetzt, größer als 67", False),
    ]
    ok = True
    print(f"Verkleinert: A = {A}, R = {R}; höchstens 1 Lösung heißt Fehlerschranke 2^−{R}.")
    for m, text, erfuellt in faelle:
        n = groesste_loesungszahl(m)
        print(f"  m = {text:<46} größte Lösungszahl {n}")
        ok &= (n <= 1) == erfuellt
    if not ok:
        print("WIDERSPRUCH zur Erwartung.")
        return 1
    print("Alle Moduln ab 2^(A+R) erfüllen den Kernschritt von O-005, Zweierpotenzen ab 2^(A+R−1),")
    print("die Primzahl 67 schon weit darunter, während größere zusammengesetzte Moduln scheitern (O-007).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
