"""Nur Funktion. Weder Messuhr noch UCI, auch kein Aufruf von lauf.serie."""
from contextlib import chdir
from pathlib import Path
import tempfile
from unittest.mock import patch

import auswertung
import lauf
import pruefer
import referenz
from test_referenz import _mappe


def muster(anzahl):
    if anzahl == 1:
        return b"\x0f"
    return b"".join(j.to_bytes(5, "little") for j in range(1, anzahl // 5 + 1))


def test_verbund():
    reihe = list(lauf.plan())
    assert len(reihe) == 176 and reihe[56] == auswertung.K6
    assert reihe[:56] + reihe[57:] == list(auswertung.reihenfolge())
    assert len(lauf.k6()) == 3
    with tempfile.TemporaryDirectory() as tmp, chdir(tmp):
        mini = Path(tmp) / "mini.xlsx"
        _mappe(mini)
        y = Path(tmp) / "y"
        y.mkdir()
        with patch("referenz.secrets.randbelow", return_value=0):
            info = referenz.erzeuge(mini, y)
        with chdir(y), lauf.sperre(mini), lauf.sperre(lauf.ROOT / "kern.dll"):
            for phase, fall, _, _, v in reihe[:56]:
                datei = fall + ".bin"
                log = None if v in "AB" else Path(f"{fall}-{v}.dat")
                with lauf.sperre(Path(datei).resolve()):
                    z = pruefer.entscheide(mini, datei, v, log, muster)
                assert z["statistik"] == {k: info[k] for k in lauf.STATISTIK}
                assert z["ist"] == info["soll"][fall], (v, fall)
                assert z["runden"] == int(v in "CDEFG" and fall in lauf.FAELLE[:4])
                if log:
                    assert log.read_bytes() == muster(20) + (b"\x0f" if v == "D" else b"")
        for fehler in ("doppelt", "formel", "b", "e", "d", "n", "s"):
            probe = Path(tmp) / (fehler + ".xlsx")
            _mappe(probe, fehler)
            try:
                pruefer.lies(probe)
            except ValueError:
                continue
            raise AssertionError(fehler)


if __name__ == "__main__":
    test_verbund()
    print("Mini-XLSX: SQL, zweiter Leser, 56 Dateiurteile, K6 und Reihenfolge OK.")
