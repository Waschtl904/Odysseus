"""Reine Logiktests mit erfundenen Konstanten. Kein Prüfer, kein Lauf, keine Uhr."""
import json
import sys
import unittest
from io import StringIO
from unittest.mock import patch

import auswertung as a


def muster():
    """Ein bewusst künstliches Protokoll, unabhängig von a.reihenfolge."""
    zeilen = []
    alphabet = "ABCDEFG"
    basis = {"versuch": "F01-E2/1.0", "build_sha256": "a" * 64, "exitcode": 0}
    faelle = ("K0", "K1", "K2", "K3", "K4", "K5a", "K5b", "K5c")

    def gruppe(phase, fall, block, folge):
        for pos, v in enumerate(folge, 1):
            soll = "ANNEHMEN" if fall == "K0" else "ABLEHNEN"
            zeit = dict(A=100, B=105, C=101, D=90, E=103, F=102, G=104)[v]
            zeilen.append(dict(
                basis, phase=phase, fall=fall, block=block, position=pos, variante=v,
                eingabe_sha256=str(faelle.index(fall)) * 64,
                soll=soll, ist=soll, zeit_ns=zeit if phase == "haupt" else 999,
                cpu_ns=0, peak_bytes=2**20, joule=None, domaene=None,
                energie_fehler="Test ohne Messgerät",
                runden=int(v not in "AB" and fall in faelle[:4]),
                zufallsprotokoll=None if v in "AB" else f"test/{len(zeilen)}.txt",
                abweichung=None))
    for fall in faelle:
        gruppe("funktion", fall, 0, alphabet)
    zeilen.append(dict(basis, phase="komponente", fall="K6", variante="-",
                       block=0, position=0, soll="BESTANDEN", ist="BESTANDEN"))
    rot = [alphabet[j:] + alphabet[:j] for j in range(7)]
    for b, folge in enumerate(rot + [v[::-1] for v in rot], 1):
        gruppe("haupt", "K0", b, folge)
    for b, folge in enumerate(rot[:3], 1):
        gruppe("diagnose", "K" + str(b), b, folge)
    return zeilen


class Logik(unittest.TestCase):
    def test_vollstaendig(self):
        r = a.auswerten(muster())
        self.assertEqual(r["fehler"], [])
        self.assertEqual(len(r["aufrufe"]), 175)
        self.assertEqual(r["aufrufe"][0]["spitze_MiB"], "1")
        self.assertEqual(len(r["zeit"]["paare"]), 42)
        self.assertEqual(r["zeit"]["teilfrage_1"]["sieger"], ["D"])
        self.assertEqual(r["zeit"]["teilfrage_2"]["entscheidung"], "DAFÜR")
        self.assertEqual(r["energie_nach_domaene"], {})
        self.assertIn("GRENZE", r["energie_hinweis"])
        p = r["zeit"]["paare"]
        self.assertEqual(p["DA"]["median_einsparung"], "1/10")
        self.assertEqual(p["AD"]["median_einsparung"], "-1/9")
        self.assertEqual(p["AD"]["urteil"], "NACHTEIL")
        self.assertEqual(p["DA"]["quotienten"], ["9/10"] * 14)

    def test_sperren(self):
        for nr, schluessel, wert in [
                (0, "versuch", "falsch"), (57, "block", True),
                (55, "soll", "ANNEHMEN"), (156, "ist", "ANNEHMEN"),
                (56, "ist", "ABBRUCH"), (56, "exitcode", 1),
                (59, "eingabe_sha256", "9" * 64), (43, "build_sha256", "0" * 64),
                (43, "build_sha256", "g" * 64), (58, "zeit_ns", 0),
                (59, "zeit_ns", 1.0), (59, "runden", 0), (40, "runden", 1),
                (2, "zufallsprotokoll", "../andere"), (3, "zufallsprotokoll", "test/2.txt"),
                (2, "zufallsprotokoll", "C:/nicht-relativ"), (0, "abweichung", "Fehler")]:
            with self.subTest(nr=nr, schluessel=schluessel, wert=wert):
                z = muster()
                z[nr][schluessel] = wert
                self.assertGesperrt(z)
        z = muster()
        self.assertGesperrt(z[:-1])
        self.assertGesperrt(z[:56] + z[57:])
        self.assertGesperrt(z + [z[-1]])
        z[57], z[58] = z[58], z[57]
        self.assertGesperrt(z)

    def assertGesperrt(self, z):
        r = a.auswerten(z)
        self.assertEqual(r["status"], "GRENZE")
        self.assertEqual(r["zeit"]["teilfrage_1"]["entscheidung"], "GRENZE")
        self.assertEqual(r["zeit"]["teilfrage_2"]["entscheidung"], "GRENZE")
        self.assertTrue(all(p["urteil"] == "GRENZE" for p in r["zeit"]["paare"].values()))

    def test_grenzen_und_gegenbefund(self):
        def zeit(werte):
            return a.vergleichen({(b, v): werte[v] for b in range(1, 15)
                                   for v in "ABCDEFG"}, False)
        r = zeit(dict(A=50, B=100, C=80, D=100, E=100, F=100, G=100))
        self.assertEqual(r["teilfrage_1"]["entscheidung"], "DAGEGEN")
        self.assertEqual(r["teilfrage_2"]["entscheidung"], "DAGEGEN")
        # A und B sind schneller als D und F, aber kein Prüfer ohne Primzahl
        # ist überlegen. Die zweite Teilfrage muss unentschieden bleiben.
        r = zeit(dict(A=50, B=50, C=100, D=100, E=100, F=100, G=100))
        self.assertEqual(r["teilfrage_2"]["entscheidung"], "GRENZE")
        self.assertEqual(r["paare"]["DF"]["strikte_siege"], 0)
        # D schlägt A, aber nicht B. Kein Vorteil gegenüber beiden zusammen.
        r = zeit(dict(A=100, B=90, C=100, D=90, E=100, F=100, G=100))
        self.assertEqual(r["teilfrage_1"]["entscheidung"], "GRENZE")

    def test_siege_und_exakte_grenze(self):
        z = {(b, v): 100 for b in range(1, 15) for v in "AB"}
        for b in range(1, 11):
            z[b, "A"] = 90
        self.assertFalse(a.paar(z, "A", "B")[1])
        z[11, "A"] = 99
        self.assertTrue(a.paar(z, "A", "B")[1])
        for b in range(1, 15):
            z[b, "A"] = 90 * 10**30 + 1
            z[b, "B"] = 100 * 10**30
        self.assertFalse(a.paar(z, "A", "B")[1])
        for b in range(1, 15):
            z[b, "A"] = 89 if b <= 7 else 91
            z[b, "B"] = 100
        self.assertEqual(a.paar(z, "A", "B")[0]["median_einsparung"], "1/10")

    def test_energie_getrennt(self):
        z = muster()
        for x in z:
            if x["phase"] == "haupt":
                x.update(joule="0.09" if x["variante"] == "F" else "0.1",
                         domaene="Paket", energie_fehler=None)
        r = a.auswerten(z)
        self.assertEqual(r["energie_nach_domaene"]["Paket"]["teilfrage_2"]["sieger"], ["F"])
        z[57]["domaene"] = "System"
        z[58]["joule"] = "0"
        r = a.auswerten(z)
        self.assertEqual(r["zeit"]["teilfrage_2"]["sieger"], ["D"])
        for d in r["energie_nach_domaene"].values():
            self.assertEqual(d["teilfrage_2"]["entscheidung"], "GRENZE")
        self.assertEqual(r["energie_nach_domaene"]["Paket"]["paare"]["FC"]["urteil"],
                         "VORTEIL")

    def test_jsonl_cli(self):
        for daten, code in [
                ("\n".join(map(json.dumps, muster())), 0),
                ('{"a": 1, "a":2}', 2), ("NaN", 2), ("", 2)]:
            with patch.object(a.Path, "open", return_value=StringIO(daten)), \
                    patch.object(sys, "stdout", new_callable=StringIO) as ausgabe:
                status = a.main(["nur-test"])
                bericht = json.loads(ausgabe.getvalue())
            self.assertEqual(status, code)
            self.assertEqual(bool(bericht["fehler"]), code != 0)


if __name__ == "__main__":
    ergebnis = unittest.TestResult()
    unittest.defaultTestLoader.loadTestsFromTestCase(Logik).run(ergebnis)
    for test, grund in ergebnis.failures + ergebnis.errors:
        print(test, grund, file=sys.stderr)
    print("Synthetische Logiktests:", ergebnis.testsRun)
    sys.exit(0 if ergebnis.wasSuccessful() else 1)
