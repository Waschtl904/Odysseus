"""F01-E2/1.0, Variante D. Nur Konstanten beim Import, Prüfung beim CLI-Aufruf.

Die Basen dienen der Suche. Die unabhängige, vollständige Probedivision in
pruefe_primliste.cpp ist der Beleg für die verwendeten festen Werte.
"""
import sys

F = (1 << 61) - 1
D: list[int] = [
    2305843009213693921, 2305843009213693907,
    2305843009213693723, 2305843009213693693,
    2305843009213693669, 2305843009213693613,
    2305843009213693561, 2305843009213693549,
    2305843009213693487, 2305843009213693421,
    2305843009213693373, 2305843009213693277,
    2305843009213693193, 2305843009213693153,
    2305843009213693133, 2305843009213693123,
]
BASEN = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def _kandidat(n):
    """Miller-Rabin mit den zwölf ersten Primzahlen für den festen Suchbereich."""
    if n % 2 == 0:
        return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for basis in BASEN:
        x = pow(basis, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def erzeuge():
    liste = []
    for n in range(F - 2, 1 << 60, -2):
        if _kandidat(n):
            liste.append(n)
            if len(liste) == 16:
                return liste
    raise ValueError("Zu wenige Kandidaten im festgelegten Intervall")


if __name__ == "__main__":
    liste = erzeuge()
    if not _kandidat(F) or liste != D:
        sys.exit("Abweichung bei der Primzahlliste oder bei F")
    print(F, *liste, sep="\n")
