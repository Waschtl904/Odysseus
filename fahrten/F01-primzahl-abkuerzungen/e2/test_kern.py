"""Reine Funktionstests von kern.cpp an erfundenen Miniaturen (ki:gpt).

python -B test_kern.py [Pfad/zu/kern.exe oder kern.dll]
Keine Arbeitsmappe, keine Zufallsziehung und keine Erfassung von Leistungsdaten.
"""
import ctypes
import os
import struct
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def u32(v):
    return struct.pack("<I", v)


def u64(v):
    return struct.pack("<Q", v)


def header(labels):
    return u32(len(labels)) + b"".join(u32(len(s)) + s for s in labels)


def wire(labels, baskets):
    return (u32(len(baskets)) + header(labels)
            + b"".join(u32(len(b)) + b"".join(map(u32, b)) for b in baskets))


def matrix(labels, rows):
    return b"ODY1" + header(labels) + b"".join(u64(v) for row in rows for v in row)


def expected_table(q, baskets):
    sets = [{i for i, b in enumerate(baskets) if j in b} for j in range(q)]
    return [[len(a & b) for b in sets] for a in sets]


def vector(method, values):
    data = b"".join(map(u64, values)) if method in "CDEFG" else b""
    if method == "D":
        data += u64((1 << 61) - 31)
    return data


def test(executable, folder):
    path = folder / "test.ody"
    via_dll = executable.suffix.lower() == ".dll"
    if via_dll:
        verify = ctypes.CDLL(str(executable)).pruefe
        verify.argtypes = [ctypes.c_char, ctypes.c_char_p, ctypes.c_char_p, ctypes.c_size_t]
        verify.restype = ctypes.c_int

    def run(method, stdin, y, expected, *, precheck=False):
        path.write_bytes(y)
        if via_dll:
            rc = verify(method.encode(), path.name.encode(), stdin, len(stdin))
            target = {"ANNEHMEN": 0, "ABLEHNEN": 2 if precheck else 1, "ABBRUCH": -1}[expected]
            if rc != target:
                raise AssertionError((method, target, rc))
            return
        p = subprocess.run([str(executable), method, path.name], input=stdin,
                           capture_output=True, cwd=folder)
        if expected == "ABBRUCH":
            ok = p.returncode != 0 and p.stderr.startswith(b"ABBRUCH") and not p.stdout
        else:
            ok = p.returncode == 0 and p.stdout.strip() == expected.encode() and not p.stderr
        if not ok:
            raise AssertionError((method, expected, p.returncode, p.stdout, p.stderr))

    labels = [b"01", b"A", b"a", "\u00dc".encode("utf-8")]
    baskets = [[0, 2], [1, 3], [0, 1, 2, 3], [0], [1], [2], [3]]
    x = wire(labels, baskets)
    t = expected_table(4, baskets)
    good = matrix(labels, t)
    r = [0, 1, 257, (1 << 40) - 1]
    changed = [row.copy() for row in t]
    # Gleiche Zeilensummen, Diagonalen und Symmetrie bei vier falschen Paaren.
    for i, j, d in ((0, 1, 1), (2, 3, 1), (0, 2, -1), (1, 3, -1)):
        changed[i][j] += d
        changed[j][i] += d
    wrong = matrix(labels, changed)
    for method in "ABCDEFG":
        payload = x + vector(method, r)
        run(method, payload, good, "ANNEHMEN")
        run(method, payload, wrong, "ABLEHNEN")
        # Absichtlich konstantes r liefert bei diesem Gegenfall eine Kollision.
        if method in "CDEFG":
            run(method, x + vector(method, [1] * 4), wrong, "ANNEHMEN")

    # r=0 hilft, die Vorpruefung unabhaengig vom Projektionsvergleich zu testen.
    pre = x + vector("C", [0] * 4)
    for invalid in (b"", b"XXX1" + good[4:], good[:4] + u32(2**32-1) + good[8:],
                    good[:8] + u32(2**32-1) + good[12:], good[:-1], good + b"x",
                    matrix([b"10"] + labels[1:], t), matrix(labels[::-1], t)):
        run("C", pre, invalid, "ABLEHNEN", precheck=True)
    for i, j, value, mirror in ((0, 0, 2, True), (1, 2, 2, False), (0, 3, 4, True),
                                (1, 3, 8, True), (1, 2, (1 << 32) + 1, True)):
        invalid = [row.copy() for row in t]
        invalid[i][j] = value
        if mirror:
            invalid[j][i] = value
        run("C", pre, matrix(labels, invalid), "ABLEHNEN", precheck=True)
    for payload in (x[:-1], x + b"x", wire(labels, [[0, 0], *baskets]),
                    wire(labels, [[1, 0], *baskets]), wire(labels, [[4], *baskets])):
        run("A", payload, good, "ABBRUCH")
    run("E", x + vector("E", [0, 1, 2, 1 << 40]), good, "ABBRUCH")
    run("D", pre + u64(1 << 60), good, "ABBRUCH")

    # Drei Bitwoerter, leere und belegte Bloecke, Symmetrie ueber Blockgrenze.
    q = 35
    labels = [f"{i:02d}".encode() for i in range(q)]
    baskets = [[0, 1] if i % 2 else [0] for i in range(130)]
    for j in range(2, q):
        baskets[j].append(j)
    baskets[64].append(33)
    baskets[129].append(34)
    t = expected_table(q, baskets)
    x = wire(labels, baskets)
    for method in "AB":
        run(method, x, matrix(labels, t), "ANNEHMEN")
    t[2][34] += 1
    run("C", x + vector("C", [0] * q), matrix(labels, t), "ABLEHNEN", precheck=True)


if __name__ == "__main__":
    exe = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("kern.exe")
    exe = exe.resolve()
    initial = Path.cwd()
    with TemporaryDirectory() as temp:
        folder = Path(temp).resolve()
        try:
            os.chdir(folder)
            test(exe, folder)
        finally:
            os.chdir(initial)
    print("Synthetische Schnittstellen- und Funktionstests von kern.cpp: OK")
