"""Tests für werkzeuge/siegel.py."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "werkzeuge"))
import logbuch as lb  # noqa: E402
import siegel as sg  # noqa: E402


class SiegelTest(unittest.TestCase):
    def setUp(self):
        self.wurzel = Path(tempfile.mkdtemp())
        self.extern = Path(tempfile.mkdtemp())
        self.vorhersage = self.extern / "vorhersage.md"
        self.vorhersage.write_text("# Vorhersage\n\nVerhältnis Prüfen zu Neu-Erzeugen < 0,2\n", encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.wurzel, ignore_errors=True)
        shutil.rmtree(self.extern, ignore_errors=True)

    def versiegeln(self):
        return sg.versiegeln(self.wurzel, self.vorhersage, "F01/2: Testfestlegung", "ki:gpt", fahrt="F01")

    def test_versiegeln_aufdecken_pruefen(self):
        s = self.versiegeln()
        self.assertEqual(s["warnungen"], [])
        oeffentlich = (self.wurzel / "siegel" / f"{s['id']}.json").read_text(encoding="utf-8")
        self.assertNotIn("Verhältnis", oeffentlich)
        self.assertTrue((self.wurzel / ".versiegelt" / f"{s['id']}.md").exists())
        fehler, hinweise = sg.pruefe_siegel(self.wurzel)
        self.assertEqual(fehler, [])
        self.assertTrue(any("noch versiegelt" in h for h in hinweise))
        r = sg.aufdecken(self.wurzel, s["id"], "ki:claude")
        self.assertEqual(sg.pruefe_siegel(self.wurzel)[0], [])
        eintraege = lb.lade(self.wurzel)
        self.assertEqual([e["art"] for e in eintraege], ["VORHERSAGE", "AUFDECKUNG"])
        self.assertEqual(eintraege[1]["bezug"], [s["logbuch_nr"]])
        self.assertEqual(lb.pruefe(eintraege)[0], [])
        self.assertEqual(r["logbuch_nr"], 2)

    def test_falsches_salz_verweigert(self):
        s = self.versiegeln()
        with self.assertRaises(sg.SiegelFehler):
            sg.aufdecken(self.wurzel, s["id"], "ki:claude", salz="f" * 32)
        self.assertFalse((self.wurzel / "siegel" / f"{s['id']}.aufgedeckt.md").exists())
        self.assertEqual(len(lb.lade(self.wurzel)), 1)

    def test_nachtraeglich_geaenderte_vorhersage_verweigert(self):
        s = self.versiegeln()
        privat = self.wurzel / ".versiegelt" / f"{s['id']}.md"
        privat.write_text(privat.read_text(encoding="utf-8").replace("0,2", "0,5"), encoding="utf-8")
        with self.assertRaises(sg.SiegelFehler):
            sg.aufdecken(self.wurzel, s["id"], "ki:claude")

    def test_manipulierte_aufdeckung_wird_erkannt(self):
        s = self.versiegeln()
        sg.aufdecken(self.wurzel, s["id"], "ki:claude")
        pfad = self.wurzel / "siegel" / f"{s['id']}.aufgedeckt.md"
        pfad.write_text(pfad.read_text(encoding="utf-8").replace("0,2", "0,5"), encoding="utf-8")
        self.assertTrue(sg.pruefe_siegel(self.wurzel)[0])

    def test_manipulierter_fingerabdruck_wird_erkannt(self):
        s = self.versiegeln()
        pfad = self.wurzel / "siegel" / f"{s['id']}.json"
        daten = json.loads(pfad.read_text(encoding="utf-8"))
        daten["fingerabdruck"] = "a" * 64
        pfad.write_text(json.dumps(daten), encoding="utf-8")
        self.assertTrue(sg.pruefe_siegel(self.wurzel)[0])

    def test_fehlendes_siegel_wird_erkannt(self):
        s = self.versiegeln()
        (self.wurzel / "siegel" / f"{s['id']}.json").unlink()
        self.assertTrue(sg.pruefe_siegel(self.wurzel)[0])

    def test_zeilenenden_aendern_den_fingerabdruck_nicht(self):
        self.assertEqual(sg.fingerabdruck("a\r\nb\r\n", "s" * 16), sg.fingerabdruck("a\nb\n", "s" * 16))

    def test_kurzes_salz_und_leere_vorhersage_verweigert(self):
        with self.assertRaises(sg.SiegelFehler):
            sg.versiegeln(self.wurzel, self.vorhersage, "Titel", "ki:gpt", salz="kurz")
        leer = self.extern / "leer.md"
        leer.write_text("  \n", encoding="utf-8")
        with self.assertRaises(sg.SiegelFehler):
            sg.versiegeln(self.wurzel, leer, "Titel", "ki:gpt")

    def test_doppelt_aufdecken_verweigert(self):
        s = self.versiegeln()
        sg.aufdecken(self.wurzel, s["id"], "ki:claude")
        with self.assertRaises(sg.SiegelFehler):
            sg.aufdecken(self.wurzel, s["id"], "ki:claude")

    def test_ungueltiger_agent_schreibt_nichts(self):
        with self.assertRaises(sg.SiegelFehler):
            sg.versiegeln(self.wurzel, self.vorhersage, "Titel", "gpt")
        self.assertFalse((self.wurzel / ".versiegelt").exists())
        self.assertEqual(lb.lade(self.wurzel), [])

    def test_warnung_bei_vorhersage_im_repo(self):
        im_repo = self.wurzel / "vorhersage.md"
        im_repo.write_text("geheim\n", encoding="utf-8")
        s = sg.versiegeln(self.wurzel, im_repo, "Titel", "ki:gpt")
        self.assertTrue(s["warnungen"])

    def test_zweites_siegel_bekommt_naechste_nummer(self):
        a = self.versiegeln()
        b = self.versiegeln()
        self.assertEqual((a["id"], b["id"]), ("S001", "S002"))
        self.assertEqual(sg.pruefe_siegel(self.wurzel)[0], [])


if __name__ == "__main__":
    unittest.main()
