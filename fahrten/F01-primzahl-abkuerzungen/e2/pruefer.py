"""F01-E2/1.0, ki:gpt. Ein isolierter Prüferaufruf auf dem festgelegten Windows-Host."""
import ctypes as ct
import json
import os
from pathlib import Path
import struct
import sys

from leser import lies
from primliste import D


def paket(artikel, koerbe, v, protokoll, ziehen=os.urandom):
    if v not in tuple("ABCDEFG") or (v in "AB") != (protokoll is None):
        raise ValueError("Variante oder Zufallsprotokoll")
    q = len(artikel)
    daten = bytearray(struct.pack("<II", len(koerbe), q))
    for code in artikel:
        b = code.encode("utf-8")
        daten.extend(struct.pack("<I", len(b)))
        daten.extend(b)
    for korb in koerbe:
        daten.extend(struct.pack(f"<I{len(korb)}I", len(korb), *korb))
    if protokoll is not None:
        # Frisch im Kindprozess. Getrennte vier Bits für D. Die Datei enthält
        # genau 5*q Bytes (LE) und nur für D ein Byte für den Index 0..15.
        r = ziehen(5 * q)
        index = bytes([ziehen(1)[0] & 15]) if v == "D" else b""
        with protokoll.open("xb") as f:
            f.write(r + index)
        for i in range(0, 5*q, 5):
            daten.extend(struct.pack("<Q", int.from_bytes(r[i:i+5], "little")))
        if index:
            daten.extend(struct.pack("<Q", D[index[0]]))
    return bytes(daten)


def entscheide(xlsx, y_name, v, protokoll, ziehen=os.urandom):
    if Path(y_name).name != y_name or not y_name.isascii():
        raise ValueError("Y-Dateiname")
    artikel, koerbe, info = lies(xlsx)
    eingabe = paket(artikel, koerbe, v, protokoll, ziehen)
    pruefe = ct.CDLL(str(Path(__file__).with_name("kern.dll").resolve())).pruefe
    pruefe.argtypes = [ct.c_char, ct.c_char_p, ct.c_char_p, ct.c_size_t]
    pruefe.restype = ct.c_int
    code = pruefe(v.encode("ascii"), y_name.encode("ascii"), eingabe, len(eingabe))
    if code not in (0, 1, 2):
        raise RuntimeError("Fehler im Rechenkern")
    return dict(ist="ANNEHMEN" if code == 0 else "ABLEHNEN",
                runden=int(v not in "AB" and code != 2), statistik=info)


def spitze():
    # PROCESS_MEMORY_COUNTERS (Win64). Unmittelbar vor Ausgabe und Prozessende.
    class PMC(ct.Structure):
        _fields_ = [("cb", ct.c_uint32), ("faults", ct.c_uint32),
                    ("peak", ct.c_size_t), ("rest", ct.c_size_t * 7)]
    p = PMC()
    p.cb = ct.sizeof(p)
    if ct.windll.psapi.GetProcessMemoryInfo(ct.c_void_p(-1), ct.byref(p), p.cb):
        return p.peak or None
    return None


if __name__ == "__main__":
    try:
        _, v, xlsx, y, log = sys.argv
        if os.environ.get("ODY_F01_ABLAUF") != "F01-E2/1.0":
            raise ValueError("Nur über lauf.py starten")
        result = entscheide(Path(xlsx), y, v, None if log == "-" else Path(log))
        result["peak_bytes"] = spitze()
        print(json.dumps(result, ensure_ascii=True))
    except Exception as exc:
        print(f"ABBRUCH: {exc!r}", file=sys.stderr)
        sys.exit(2)
