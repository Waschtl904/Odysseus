#!/usr/bin/env python3
"""Gegenprüfung der Rechnungen von ki:gpt in KUESTENKARTE-GPT.md (Logbuch Nr. 56–58, 64).

Prüft auf eigenem Weg, exakt mit Brüchen und teils erschöpfend:
  §2.2  Modell zu TVCACHE: mittlere Zeit 40,01189 ms, Faktor ≈ 1,415, Obergrenze ≈ 1,495
  §2.3  Quotienten zu Agentic Plan Caching: 27,28 % weniger und 41,80 % mehr Zeit
  §3.1  Zeuge für kürzeste Wege: Gegenfall mit Nullkanten; bei positiven Gewichten
        erschöpfend für kleine Graphen, dass der Prüfer nur die richtige Liste annimmt
  §3.3  O-011: Differenz 89 ms, Spielraum 1790 ms
  §4    ℤ/2^k hat für k > 1 Nullteiler
  §6    kleinste Empfängerzahl ⌊(B − A)/(R − V)⌋ + 1 und das Beispiel egout
"""

from fractions import Fraction as Q
from itertools import product
from math import floor
import sys


def tvcache():
    treffer, t_treffer, t_aufruf = Q("0.3311"), Q("6.5"), Q("56.6")
    mittel = treffer * t_treffer + (1 - treffer) * t_aufruf
    assert mittel == Q("40.01189")
    assert round(float(t_aufruf / mittel), 3) == 1.415
    assert round(float(1 / (1 - treffer)), 3) == 1.495
    assert t_aufruf / mittel < 1 / (1 - treffer)


def apc():
    apc_, genau, billig = Q("1424.82"), Q("1959.24"), Q("1004.79")
    assert round(float(100 * (1 - apc_ / genau)), 2) == 27.28
    assert round(float(100 * (apc_ / billig - 1)), 2) == 41.80


def prueft_an(n, kanten, d):
    """Prüfer nach McConnell u. a., Abb. 4: D(s) = 0, Dreiecksungleichung, eine Gleichheitskante."""
    if d[0] != 0:
        return False
    if any(d[v] > d[u] + c for (u, v), c in kanten.items()):
        return False
    return all(any(d[v] == d[u] + c for (u, w), c in kanten.items() if w == v) for v in range(1, n))


def abstaende(n, kanten):
    unendlich = float("inf")
    d = [0] + [unendlich] * (n - 1)
    for _ in range(n):
        for (u, v), c in kanten.items():
            d[v] = min(d[v], d[u] + c)
    return d


def kuerzeste_wege():
    gegenfall = {(0, 1): 1, (1, 2): 0, (2, 1): 0}
    assert prueft_an(3, gegenfall, [0, 0, 0]) and abstaende(3, gegenfall) == [0, 1, 1]
    graphen = angenommen = 0
    for n, gewichte in ((2, (1, 2, 3)), (3, (1, 2, 3)), (4, (1,))):
        paare = [(u, v) for u in range(n) for v in range(n) if u != v]
        grenze = max(gewichte) * (n - 1)
        for wahl in product((None,) + gewichte, repeat=len(paare)):
            kanten = {p: c for p, c in zip(paare, wahl) if c is not None}
            wahr = abstaende(n, kanten)
            if float("inf") in wahr:
                continue
            graphen += 1
            for rest in product(range(-grenze, grenze + 1), repeat=n - 1):
                d = [0, *rest]
                if prueft_an(n, kanten, d):
                    angenommen += 1
                    assert d == wahr, (n, kanten, d)
    assert angenommen == graphen
    return graphen


def o011():
    assert 2228 - 2139 == 89 and 2139 - 89 - 260 == 1790


def nullteiler():
    for k in range(2, 65):
        m = 2 ** k
        assert 2 % m and 2 ** (k - 1) % m and (2 * 2 ** (k - 1)) % m == 0


def empfaenger():
    werte = [Q(z, 2) for z in range(0, 21)]
    faelle = 0
    for a, b, r, v in product(werte, repeat=4):
        if b < a:
            continue
        vorteil = [k for k in range(0, 60) if b + k * v < a + k * r]
        if r <= v:
            assert not vorteil
            continue
        k_min = floor((b - a) / (r - v)) + 1
        assert vorteil and vorteil[0] == k_min and all(k in vorteil for k in range(k_min, 60))
        faelle += 1
    a, b, r, v = Q("4.0"), Q("8.6") + Q("2.0"), Q("4.0"), Q("1.8")
    assert b + 3 * v == a + 3 * r == 16 and b + 4 * v == Q("17.8") < a + 4 * r == 20
    assert floor((b - a) / (r - v)) + 1 == 4
    return faelle


def main():
    tvcache()
    apc()
    graphen = kuerzeste_wege()
    o011()
    nullteiler()
    faelle = empfaenger()
    print("§2.2 TVCACHE 40,01189 ms, Faktor 1,415, Grenze 1,495: stimmt")
    print("§2.3 APC 27,28 % und 41,80 %: stimmt")
    print(f"§3.1 Gegenfall stimmt; bei positiven Gewichten nimmt der Prüfer in allen {graphen} "
          "erreichbaren Graphen nur die richtige Liste an")
    print("§3.3 89 ms und 1790 ms: stimmt; §4 Nullteiler in ℤ/2^k für k = 2 … 64: stimmt")
    print(f"§6 kleinste Empfängerzahl in {faelle} Fällen bestätigt, egout: k = 4, Gleichstand bei 3")
    return 0


if __name__ == "__main__":
    sys.exit(main())
