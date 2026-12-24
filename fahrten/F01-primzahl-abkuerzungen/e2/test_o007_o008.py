"""Vorab definierte endliche Kontrollen zu O-007/008. Keine Warenkorbmessung."""
from collections import Counter
from itertools import product
from math import gcd, isqrt


def prim(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x) + 1))


def kontrollen():
    # Alle Restziele, einschließlich unlösbarer, bei kleinen ganzen Parametern.
    for b, m, a in product(range(2, 18), range(2, 41), range(1, 21)):
        anzahl = Counter(a*u % m for u in range(b))
        h = m // gcd(a, m)
        maximum = max(anzahl[c] for c in range(m))
        assert maximum == anzahl[0] == -(-b // h)
        assert (maximum == 1) == (h >= b)
    # Symmetrische 3x3-Fehler mit Nulldiagonale. Direkter Matrix-Vektor-Test,
    # alle Tripel. Absichtlich auch Fehler ohne darstellbaren Warenkorb.
    for b in (2, 4):
        for m in range(2, 13):
            for a, d, e in product(range(-2, 3), repeat=3):
                if a == d == e == 0:
                    continue
                trifft = sum((a*y + d*z) % m == (a*x + e*z) % m == (d*x + e*y) % m == 0
                              for x, y, z in product(range(b), repeat=3))
                for wert in (a, d, e):
                    if wert:
                        h = m // gcd(wert, m)
                        assert trifft <= b * (-(-b // h))**2
                if d == e == 0:
                    assert trifft == b * (-(-b // (m // gcd(a, m))))**2
    for start, p in ((2**20, 1048583), (2**40, 1099511627791)):
        assert next(i for i in range(start+1, p+1) if prim(i)) == p
    assert 1048583**2 == 1099526307889
    for k in (38, 39, 41, 58, 59):
        h = 2**k // gcd(2**19, 2**k)
        f = -(-(2**40) // h)
        assert (f == 1) == (k >= 59)
        assert (f**2 <= 2**40) == (k >= 39)
        if k == 41:
            assert f == 2**18


if __name__ == "__main__":
    kontrollen()
    print("O-007/008: endliche Kontrollbereiche und angegebene Grenzwerte OK.")
