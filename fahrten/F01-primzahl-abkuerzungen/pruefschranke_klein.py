#!/usr/bin/env python3
"""Fahrt F01 – Gegenprüfung zu O-005 und Beleg für O-007.

Kernschritt von O-005 (Prüfplan §4): In einer falschen Zeile gibt es einen Eintrag a mit
0 < |a| ≤ n. Hält man die übrigen Zufallskoordinaten fest, muss a·u + c ≡ 0 (mod m) gelten.
Die Lösungen bilden eine Restklasse modulo m/ggT(a, m). Höchstens ein Wert u aus
{0, …, 2^R − 1} passt daher genau dann, wenn m/ggT(a, m) ≥ 2^R für alle 0 < |a| ≤ n.
Im Prüfplan ist n < 2^20 und R = 40; jeder Modul m ≥ 2^60 erfüllt das (O-005).

O-007: Entscheidend ist nicht, ob m prim ist, sondern ob m kleine Primfaktoren hat. Jede
Primzahl über 2^R erfüllt den Kernschritt, ebenso jeder Modul m ≥ 2^R ohne Primfaktor ≤ n,
etwa 1048583² ≈ 2^40. Zweierpotenzen brauchen für alle n < 2^20 erst 2^59.

Teil 1 zählt verkleinert (n = 15, R = 6) für jedes a alle Lösungen aus.
Teil 2 rechnet in voller Größe (n = 2^20 − 1, R = 40) mit dem Kriterium oben. Der größte Wert
von ggT(a, m) für 0 < a ≤ n ist der größte Teiler von m, der n nicht übersteigt.
Bricht ab, wenn ein Ergebnis von der Erwartung abweicht.

Nur Python-Standardbibliothek.
"""
import sys
from collections import Counter

A, R = 4, 6  # verkleinert: 0 < |a| < 2^A, u aus 0 … 2^R − 1
N_VOLL, R_VOLL = 2 ** 20 - 1, 40  # volle Größe wie im Prüfplan
P20 = 1048583  # kleinste Primzahl über 2^20
P40 = 1099511627791  # kleinste Primzahl über 2^40


PSI12 = 318665857834031151167461  # kleinste starke Pseudoprimzahl zu den Basen 2 bis 37


def ist_prim(n: int) -> bool:
    """Miller-Rabin mit den zwölf Basen 2 bis 37, sicher für n < ψ12 ≈ 3,2 · 10^23.

    ψ12 nach Sorenson und Webster (2017), Satz 1.1. Die frühere Angabe 3,3 · 10^24 war ψ13,
    der Wert für dreizehn Basen (Logbuch Nr. 47).
    """
    if n >= PSI12:
        raise ValueError("Zahl außerhalb des gesicherten Bereichs des Tests")
    basen = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    if n < 2:
        return False
    for p in basen:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for b in basen:
        x = pow(b, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def groesste_loesungszahl_klein(m: int) -> int:
    best = 0
    for a in range(-(2 ** A - 1), 2 ** A):
        if a:
            best = max(best, max(Counter((a * u) % m for u in range(2 ** R)).values()))
    return best


def groesste_loesungszahl_voll(m: int):
    g = max(d for d in range(1, N_VOLL + 1) if m % d == 0)
    schritt = m // g
    return g, (1 if schritt >= 2 ** R_VOLL else -(-(2 ** R_VOLL) // schritt))


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ok = True

    print(f"Teil 1, verkleinert: n = {2 ** A - 1}, R = {R}; höchstens 1 Lösung heißt Fehlerschranke 2^−{R}.")
    klein = [
        # (Modul, Beschreibung, erfüllt der Modul den Kernschritt – höchstens eine Lösung?)
        (2 ** 10, "2^10 = 1024, Zweierpotenz, ≥ 2^(A+R)", True),
        (1025, "1025 = 5² · 41, zusammengesetzt, ≥ 2^(A+R)", True),
        (1031, "1031, Primzahl, ≥ 2^(A+R)", True),
        (2 ** 9, "2^9 = 512, Zweierpotenz, genau 2^(A+R−1)", True),
        (289, "289 = 17², ohne Primfaktor ≤ 15", True),
        (67, "67, Primzahl knapp über 2^R = 64", True),
        (2 ** 8, "2^8 = 256, Zweierpotenz", False),
        (100, "100 = 2² · 5², zusammengesetzt", False),
    ]
    for m, text, erfuellt in klein:
        n = groesste_loesungszahl_klein(m)
        print(f"  m = {text:<44} größte Lösungszahl {n}")
        ok &= (n <= 1) == erfuellt

    print("Teil 2, volle Größe: n = 2^20 − 1, R = 40.")
    fakten = [
        ("1048583 ist die kleinste Primzahl über 2^20",
         ist_prim(P20) and not any(ist_prim(k) for k in range(2 ** 20 + 1, P20))),
        ("1099511627791 ist die kleinste Primzahl über 2^40",
         ist_prim(P40) and not any(ist_prim(k) for k in range(2 ** 40 + 1, P40))),
        ("2^61 − 1 ist prim", ist_prim(2 ** 61 - 1)),
        ("2^61 − 5 = 3 · 643 · 1195356666259043 mit Primfaktoren",
         3 * 643 * 1195356666259043 == 2 ** 61 - 5 and all(ist_prim(q) for q in (3, 643, 1195356666259043))),
    ]
    for text, wahr in fakten:
        print(f"  {'ja  ' if wahr else 'NEIN'} {text}")
        ok &= wahr
    voll = [
        (2 ** 41, "2^41", 2 ** 18),
        (2 ** 58, "2^58", 2),
        (2 ** 59, "2^59", 1),
        (2 ** 64, "2^64 (Variante E)", 1),
        (2 ** 61 - 1, "2^61 − 1, prim (Variante F)", 1),
        (2 ** 61 - 5, "2^61 − 5, zusammengesetzt (Variante G)", 1),
        (P40, "1099511627791, Primzahl, 41 Bit", 1),
        (P20 ** 2, "1048583² = 1099526307889, 41 Bit", 1),
    ]
    print(f"  {'Modul':<40} {'größter Teiler ≤ n':>19} {'größte Lösungszahl':>19}")
    for m, text, erwartet in voll:
        g, n = groesste_loesungszahl_voll(m)
        print(f"  {text:<40} {g:>19} {n:>19}")
        ok &= n == erwartet

    if not ok:
        print("WIDERSPRUCH zur Erwartung.")
        return 1
    print("Alle Ergebnisse wie erwartet: Den Kernschritt von O-005 erfüllt jeder Modul ab 2^60,")
    print("Zweierpotenzen ab 2^59, eine Primzahl über 2^40 – und ebenso der zusammengesetzte Modul")
    print("1048583², der keinen kleinen Primfaktor hat (O-007).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
