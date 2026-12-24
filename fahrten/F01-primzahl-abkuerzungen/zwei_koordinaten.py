#!/usr/bin/env python3
"""Fahrt F01 – Gegenprüfung zu O-008: zwei Koordinaten nach den Vorprüfungen.

O-008 (ki:gpt, Logbuch Nr. 30): Ist die Fehlermatrix Δ = Y − XᵀX symmetrisch, hat sie eine
Nulldiagonale und ist sie nicht null, so besteht die Prüfung Δr ≡ 0 (mod m) für alle Zeilen
höchstens mit Wahrscheinlichkeit (s/B)². Dabei hat jede Zufallskoordinate B gleich wahrscheinliche
Werte 0 … B − 1, a = Δ_ij ≠ 0 ist ein beliebiger Eintrag, h = m/ggT(a, m) und s = ⌈B/h⌉;
bei exakter Rechnung ist s = 1.

Teil 1 prüft das erschöpfend im Kleinen, mit einem anderen Rechenweg als ki:gpt (ggT aller
Zeilen statt Restvergleich je Modul): alle symmetrischen 4×4-Fehler mit Nulldiagonale und
Einträgen −2 … 2 an allen Vektoren aus {0, …, 3}^4 und alle 3×3-Fehler mit Einträgen −3 … 3 an
{0, …, 7}^3, jeweils exakt und für die Moduln 2 … 16. Geprüft werden die Schranke für jedes
fehlerhafte Paar, ihre Schärfe bei einem einzigen falschen Paar und die Gegenfälle ohne
Symmetrie oder ohne exakte Diagonale.
Teil 2 rechnet die Folgerungen in voller Größe (B = 2^40, n < 2^20) mit der Formel nach.
Bricht ab, wenn ein Ergebnis von der Erwartung abweicht.

Nur Python-Standardbibliothek.
"""
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "e2"))
from primliste import D as D_MODULN  # noqa: E402  – die 16 Moduln von D aus dem festgelegten Stand

MODULN = [0] + list(range(2, 17))  # 0 steht für exakte Rechnung


def s_wert(a: int, m: int, b: int) -> int:
    """Größte Zahl passender Werte einer Koordinate: ⌈b/h⌉ mit h = m/ggT(a, m)."""
    if m == 0:
        return 1
    h = m // gcd(a, m)
    return -(-b // h)


def treffer_je_modul(matrix, b):
    """Für jeden Modul die Zahl der Vektoren r mit Δr ≡ 0 in allen Zeilen."""
    d = len(matrix)
    ggts = Counter()
    for r in product(range(b), repeat=d):
        g = 0
        for zeile in matrix:
            g = gcd(g, sum(z * x for z, x in zip(zeile, r)))
        ggts[g] += 1
    return {m: sum(k for g, k in ggts.items() if (g == 0 if m == 0 else g % m == 0)) for m in MODULN}


def teil_1(d: int, werte, b: int) -> bool:
    paare = list(combinations(range(d), 2))
    ok, gesehen, matrizen = True, set(), 0
    for eintraege in product(werte, repeat=len(paare)):
        if not any(eintraege) or tuple(-e for e in eintraege) in gesehen:
            continue  # Δ und −Δ haben dieselben Treffer
        gesehen.add(eintraege)
        matrizen += 1
        matrix = [[0] * d for _ in range(d)]
        for (i, j), e in zip(paare, eintraege):
            matrix[i][j] = matrix[j][i] = e
        nichtnull = [e for e in eintraege if e]
        for m, treffer in treffer_je_modul(matrix, b).items():
            grenzen = [s_wert(e, m, b) ** 2 * b ** (d - 2) for e in nichtnull]
            ok &= treffer <= min(grenzen)          # Schranke für jedes fehlerhafte Paar
            if len(nichtnull) == 1:
                ok &= treffer == grenzen[0]        # ein einziges Paar: genau erreicht
    print(f"  {d}×{d}, Einträge {min(werte)} … {max(werte)}, B = {b}: {matrizen} Fehlermatrizen "
          f"(bis aufs Vorzeichen) × {len(MODULN)} Rechenwege – {'in Ordnung' if ok else 'VERSTOSS'}")
    return ok


def gegenfaelle(b: int) -> bool:
    """Ohne Symmetrie oder ohne exakte Diagonale bleibt eine einzige Gleichung: Wahrscheinlichkeit 1/B."""
    ok = True
    for text, matrix in (("gerichteter Fehler Δ_01 = 1, Δ_10 = 0", [[0, 1, 0], [0, 0, 0], [0, 0, 0]]),
                         ("Diagonalfehler Δ_00 = 1", [[1, 0, 0], [0, 0, 0], [0, 0, 0]])):
        treffer = treffer_je_modul(matrix, b)
        for m in (0, 16):  # exakt und ein Modul mit h ≥ B
            ok &= Fraction(treffer[m], b ** 3) == Fraction(1, b)
        print(f"  Gegenfall {text}: Wahrscheinlichkeit 1/{b} statt 1/{b * b}")
    return ok


def zeichen(e: int) -> str:
    return f"2^{e}" + (" ✓" if e <= -40 else "")


def groesster_teiler_bis(m: int, n: int) -> int:
    return max(t for t in range(1, n + 1) if m % t == 0)


def teil_2() -> bool:
    b, n = 2 ** 40, 2 ** 20 - 1
    ok = True

    def wahrscheinlichkeit(m: int, g: int) -> Fraction:
        h = m // g
        return Fraction(-(-b // h), b) ** 2

    varianten = [("C, exakt", None)] + [(f"D, Primzahl {i}", p) for i, p in enumerate(D_MODULN)] + [
        ("E, 2^64", 2 ** 64), ("F, 2^61 − 1", 2 ** 61 - 1), ("G, 2^61 − 5", 2 ** 61 - 5)]
    for text, m in varianten:
        p = Fraction(1, b * b) if m is None else wahrscheinlichkeit(m, groesster_teiler_bis(m, n))
        ok &= p == Fraction(1, 2 ** 80)
    print("  C, alle 16 Moduln von D, E, F und G: höchstens 2^−80 je falscher Tabelle")

    print(f"  {'Zweierpotenz':<14} {'alle n < 2^20':>16} {'höchstens 541 909 Zeilen':>26}")
    erwartet = {37: (-36, -38), 38: (-38, -40), 39: (-40, -42), 40: (-42, -44)}
    for k, (ohne, mit) in erwartet.items():
        p_ohne = wahrscheinlichkeit(2 ** k, 2 ** 19)       # ungünstigstes a = 2^19
        p_mit = wahrscheinlichkeit(2 ** k, 2 ** 18)        # |a| ≤ 270 954 < 2^19
        ok &= p_ohne == Fraction(2) ** ohne and p_mit == Fraction(2) ** mit
        print(f"  {'2^' + str(k):<14} {zeichen(ohne):>16} {zeichen(mit):>26}")
    ok &= 541909 // 2 == 270954 < 2 ** 19 and 2 ** 18 <= 270954
    return ok


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print("Teil 1, erschöpfend im Kleinen")
    ok = teil_1(4, range(-2, 3), 4)
    ok &= teil_1(3, range(-3, 4), 8)
    ok &= gegenfaelle(8)
    print("Teil 2, volle Größe: B = 2^40, n < 2^20")
    ok &= teil_2()
    if not ok:
        print("WIDERSPRUCH zur Erwartung.")
        return 1
    print("O-008 bestätigt: Schranke für jedes fehlerhafte Paar, genau erreicht bei einem einzigen")
    print("Paar, ohne Symmetrie oder exakte Diagonale nur 1/B; in voller Größe 2^−80 für C–G,")
    print("Zweierpotenz 2^39 für das Budget 2^−40 und 2^38 unter der Zeilengrenze.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
