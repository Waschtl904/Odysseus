#!/usr/bin/env python3
"""Fahrt F01 – numerische Gegenprüfung zu O-002b.

ki:gpt gibt als Rosser und Schoenfeld (1962), Satz 8, wieder:

    1 − 1/(2 ln² x)  <  (∏_{p ≤ x} p/(p−1)) / (e^γ · ln x)  <  1 + 1/(2 ln² x)    für x ≥ 286.

Geprüft wird für alle reellen x mit 286 ≤ x ≤ N (Standard N = 10^7). Zwischen zwei
Primzahlen ist das Produkt konstant, während beide Schranken in x wachsen. Daher genügt es,
in jedem Intervall die obere Schranke am linken Rand und die untere am rechten Rand zu prüfen.
Zur Einordnung wird auch gezeigt, wo die Schranken unterhalb von 286 verletzt sind.

Grenze: Eine endliche Prüfung (E2) der zitierten Schranken, kein Beweis und kein Ersatz
für das Lesen des Originals.

Nur Python-Standardbibliothek.
"""
import math
import sys
from itertools import compress

GAMMA = 0.57721566490153286061
START = 286


def primzahlen_bis(n: int) -> list:
    sieb = bytearray([1]) * (n + 1)
    sieb[0] = sieb[1] = 0
    for p in range(2, int(n ** 0.5) + 1):
        if sieb[p]:
            sieb[p * p :: p] = bytes(len(range(p * p, n + 1, p)))
    return list(compress(range(n + 1), sieb))


def abstand_oben(produkt: float, x: float) -> float:
    lnx = math.log(x)
    return (1 + 1 / (2 * lnx * lnx)) - produkt / (math.exp(GAMMA) * lnx)


def abstand_unten(produkt: float, x: float) -> float:
    lnx = math.log(x)
    return produkt / (math.exp(GAMMA) * lnx) - (1 - 1 / (2 * lnx * lnx))


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 7
    ps = primzahlen_bis(n)
    log_summe = 0.0
    min_oben = min_unten = math.inf
    verletzt_unter_start = {"oben": [], "unten": []}
    for i, p in enumerate(ps):
        log_summe += math.log1p(1.0 / (p - 1))
        produkt = math.exp(log_summe)
        rechts = ps[i + 1] if i + 1 < len(ps) else n  # Intervall [p, rechts)
        if p < START:  # nur zur Einordnung
            if abstand_oben(produkt, p) <= 0:
                verletzt_unter_start["oben"].append(p)
            if abstand_unten(produkt, min(rechts, START)) <= 0:
                verletzt_unter_start["unten"].append(p)
        if rechts <= START:
            continue
        links = max(p, START)
        min_oben = min(min_oben, abstand_oben(produkt, links))
        min_unten = min(min_unten, abstand_unten(produkt, rechts))
    tausender = lambda z: f"{z:,}".replace(",", ".")  # noqa: E731
    print(f"Geprüft: alle x mit {START} ≤ x ≤ {tausender(n)} ({tausender(len(ps))} Primzahlen)")
    print(f"  kleinster Abstand zur oberen Schranke: {min_oben:.6f}")
    print(f"  kleinster Abstand zur unteren Schranke: {min_unten:.6f}")
    for seite in ("oben", "unten"):
        stellen = verletzt_unter_start[seite]
        if stellen:
            text = f"verletzt in den Intervallen ab den Primzahlen {stellen[0]} … {stellen[-1]} ({len(stellen)} Intervalle)"
        else:
            text = "nirgends verletzt"
        print(f"  unterhalb von {START}, {seite}: {text}")
    if min_oben <= 0 or min_unten <= 0:
        print("WIDERSPRUCH: Die zitierte Schranke gilt im geprüften Bereich nicht.")
        return 1
    print("Beide Schranken gelten im ganzen geprüften Bereich.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
