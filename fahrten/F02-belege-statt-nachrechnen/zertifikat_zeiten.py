#!/usr/bin/env python3
"""Fahrt F02 – Erkundung zu O-009: Primzahlbeweis erzeugen, prüfen oder schnell testen?

Nimmt je eine Primzahl nextprime(random(10^d)) mit d = 100, 200, 300 und 400 in PARI/GP.
Das legt die Stellenzahl nicht genau fest; ausgegeben wird die tatsächliche, mit setrand(20261224)
in PARI/GP 2.19.1 sind es 100, 199, 300 und 400 Stellen (Logbuch Nr. 58, 62). Das Skript misst:
- den Schnelltest ispseudoprime (BPSW, für den kein Gegenbeispiel bekannt ist),
- einen Beweis ohne Zertifikat mit isprime (O-011),
- das Erzeugen eines ECPP-Zertifikats mit primecert,
- das Prüfen dieses Zertifikats mit primecertisvalid,
und zum Vergleich einen Miller-Rabin-Test einer 64-Bit-Zahl in reinem Python.

Erkundung ohne Vorab-Festlegung, daher E0: Die Zeiten hängen vom Rechner ab und schwanken von
Lauf zu Lauf; aussagekräftig sind nur die Größenordnungen. Nicht Teil der GitHub-Prüfung,
denn es braucht die Bibliothek cypari2 (pip install cypari2).
"""
import sys
import time

PSI12 = 318665857834031151167461  # Miller-Rabin mit den Basen 2 bis 37 ist darunter sicher


def miller_rabin(n: int) -> bool:
    assert 37 < n < PSI12
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for b in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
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


def main() -> int:
    import cypari2
    pari = cypari2.Pari()
    pari.allocatemem(2 * 10 ** 9, silent=True)  # primecert braucht mehr als den Standardstapel
    pari("setrand(20261224)")

    def zeit(ausdruck: str, wiederholen: int = 1):
        start = time.perf_counter()
        for _ in range(wiederholen):
            ergebnis = pari(ausdruck)
        return (time.perf_counter() - start) / wiederholen, ergebnis

    start = time.perf_counter()
    for _ in range(10000):
        assert miller_rabin(2 ** 61 - 1)
    print(f"PARI {pari.version()}; 64-Bit-Zahl 2^61 − 1, Miller-Rabin in Python: "
          f"{(time.perf_counter() - start) / 10000 * 1e3:.2f} ms")
    print(f"{'Stellen':>7} {'davon':>5} {'Schnelltest':>12} {'Beweis prüfen':>14} {'Beweis erzeugen':>16} "
          f"{'nur Beweis':>11} {'Erzeugen/Prüfen':>16} {'Prüfen/Schnelltest':>19}")
    for stellen in (100, 200, 300, 400):
        pari(f"p = nextprime(random(10^{stellen}))")
        t_schnell, _ = zeit("ispseudoprime(p)", 20)
        t_beweis, _ = zeit("isprime(p)")
        t_erzeugen, _ = zeit("c = primecert(p)")
        t_pruefen, gueltig = zeit("primecertisvalid(c)", 3)
        if not gueltig:
            print("Zertifikat ungültig")
            return 1
        echt = len(str(pari("p")))
        print(f"{stellen:>7} {echt:>5} {t_schnell * 1e3:>9.2f} ms {t_pruefen * 1e3:>11.1f} ms "
              f"{t_erzeugen * 1e3:>13.0f} ms {t_beweis * 1e3:>8.0f} ms "
              f"{t_erzeugen / t_pruefen:>15.0f}× {t_pruefen / t_schnell:>18.0f}×")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
