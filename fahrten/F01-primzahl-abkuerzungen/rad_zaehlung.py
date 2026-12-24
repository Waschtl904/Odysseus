#!/usr/bin/env python3
"""Fahrt F01 – Beleg für O-001 und O-002a: Räder aus Primorialzahlen.

Für m = 2, 6, 30, 210, 2310, 30030, 510510 wird die Anzahl der zu m teilerfremden
Restklassen auf zwei unabhängigen Wegen bestimmt:

  1. Abzählen: alle r in 0 … m−1 mit ggT(r, m) = 1.
  2. Produktformel: φ(m)/m = ∏ (1 − 1/p) über die Primteiler p von m.

Ausgegeben werden der Kandidatenanteil φ(m)/m und die Ersparnis m/φ(m) gegenüber
dem Prüfen aller Zahlen. Weichen die Wege voneinander ab, bricht das Programm ab.

Nur Python-Standardbibliothek. Laufzeit unter einer Sekunde.
"""
import sys
from fractions import Fraction
from math import gcd

PRIMZAHLEN = (2, 3, 5, 7, 11, 13, 17)


def abzaehlen(m: int) -> int:
    return sum(1 for r in range(m) if gcd(r, m) == 1)


def produktformel(primteiler) -> tuple:
    m, anteil = 1, Fraction(1)
    for p in primteiler:
        m *= p
        anteil *= Fraction(p - 1, p)
    return m, anteil


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print(f"{'Primzahlen bis':>14} {'m':>8} {'φ(m)':>7} {'Anteil φ(m)/m':>14} {'≈':>7} {'Ersparnis m/φ(m)':>17}")
    for k in range(1, len(PRIMZAHLEN) + 1):
        m, anteil = produktformel(PRIMZAHLEN[:k])
        phi = abzaehlen(m)
        if Fraction(phi, m) != anteil:
            print(f"WIDERSPRUCH bei m = {m}: Abzählen {phi}, Produktformel {anteil * m}")
            return 1
        ersparnis = 1 / anteil
        print(f"{PRIMZAHLEN[k - 1]:>14} {m:>8} {phi:>7} {str(anteil):>14} {float(anteil):>7.4f} "
              f"{str(ersparnis):>10} ≈ {float(ersparnis):.3f}")
    print("Abzählen und Produktformel stimmen in allen Zeilen überein.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
