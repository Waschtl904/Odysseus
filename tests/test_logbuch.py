"""Tests für werkzeuge/logbuch.py – einschließlich Manipulationsprüfung jedes Feldes."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "werkzeuge"))
import logbuch as lb  # noqa: E402


class LogbuchTest(unittest.TestCase):
    def setUp(self):
        self.wurzel = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.wurzel, ignore_errors=True)

    def drei_eintraege(self):
        lb.neuer_eintrag(self.wurzel, "HANDLUNG", "ki:claude", "Erster Eintrag")
        lb.neuer_eintrag(self.wurzel, "BEOBACHTUNG", "ki:gpt", "Zweiter Eintrag: Größe, Prüfung", fahrt="F01",
                         marken="E1 NEU-OFFEN P0")
        lb.neuer_eintrag(self.wurzel, "KORREKTUR", "mensch:waschtl904", "Berichtigt Nr. 2", bezug=[2])

    def zeilen(self):
        return lb.logbuch_pfad(self.wurzel).read_text(encoding="utf-8").splitlines()

    def schreibe(self, zeilen):
        lb.logbuch_pfad(self.wurzel).write_bytes(("\n".join(zeilen) + "\n").encode("utf-8"))

    def fehler(self):
        return lb.pruefe(lb.lade(self.wurzel))[0]

    def test_saubere_kette(self):
        self.drei_eintraege()
        self.assertEqual(self.fehler(), [])
        nr, h = lb.stand(lb.lade(self.wurzel))
        self.assertEqual(nr, 3)
        self.assertEqual(len(h), 64)

    def test_erster_eintrag_haengt_an_genesis(self):
        e = lb.neuer_eintrag(self.wurzel, "HANDLUNG", "ki:claude", "Start")
        self.assertEqual(e["vorgaenger"], lb.GENESIS)

    def test_marken_werden_normalisiert(self):
        self.drei_eintraege()
        self.assertEqual(lb.lade(self.wurzel)[1]["marken"], "E1 · NEU-OFFEN · P0")

    def test_jede_feldaenderung_wird_erkannt(self):
        self.drei_eintraege()
        zeilen = self.zeilen()
        original = json.loads(zeilen[1])
        aenderungen = {
            "nr": 9, "zeit": "2020-01-01T00:00:00Z", "art": "HYPOTHESE", "agent": "ki:perplexity",
            "fahrt": "F02", "text": "verändert", "bezug": [1], "marken": "E2 · NEU-OFFEN · P0",
            "vorgaenger": "f" * 64, "hash": "0" * 64,
        }
        self.assertEqual(set(aenderungen), set(lb.FELDER))
        for feld, wert in aenderungen.items():
            with self.subTest(feld=feld):
                verfaelscht = dict(original)
                verfaelscht[feld] = wert
                kopie = list(zeilen)
                kopie[1] = json.dumps(verfaelscht, ensure_ascii=False)
                self.schreibe(kopie)
                self.assertTrue(self.fehler(), f"Änderung an '{feld}' blieb unerkannt")
        self.schreibe(zeilen)
        self.assertEqual(self.fehler(), [])

    def test_loeschen_wird_erkannt(self):
        self.drei_eintraege()
        zeilen = self.zeilen()
        self.schreibe([zeilen[0], zeilen[2]])
        self.assertTrue(self.fehler())

    def test_vertauschen_wird_erkannt(self):
        self.drei_eintraege()
        zeilen = self.zeilen()
        self.schreibe([zeilen[0], zeilen[2], zeilen[1]])
        self.assertTrue(self.fehler())

    def test_anhaengen_an_beschaedigte_kette_verweigert(self):
        self.drei_eintraege()
        zeilen = self.zeilen()
        e = json.loads(zeilen[0])
        e["text"] = "nachträglich geändert"
        zeilen[0] = json.dumps(e, ensure_ascii=False)
        self.schreibe(zeilen)
        with self.assertRaises(lb.LogbuchFehler):
            lb.neuer_eintrag(self.wurzel, "HANDLUNG", "ki:claude", "noch einer")

    def test_korrektur_braucht_bezug(self):
        lb.neuer_eintrag(self.wurzel, "HANDLUNG", "ki:claude", "Start")
        with self.assertRaises(lb.LogbuchFehler):
            lb.neuer_eintrag(self.wurzel, "KORREKTUR", "ki:claude", "ohne Bezug")

    def test_bezug_nur_auf_fruehere_eintraege(self):
        lb.neuer_eintrag(self.wurzel, "HANDLUNG", "ki:claude", "Start")
        with self.assertRaises(lb.LogbuchFehler):
            lb.neuer_eintrag(self.wurzel, "HYPOTHESE", "ki:claude", "Bezug in die Zukunft", bezug=[5])

    def test_aufdeckung_braucht_vorhersage(self):
        lb.neuer_eintrag(self.wurzel, "HANDLUNG", "ki:claude", "Start")
        with self.assertRaises(lb.LogbuchFehler):
            lb.neuer_eintrag(self.wurzel, "AUFDECKUNG", "ki:claude", "falscher Bezug", bezug=[1])

    def test_agent_art_und_fahrt_werden_geprueft(self):
        for agent in ("claude", "KI:claude", "ki:", "roboter:claude"):
            with self.subTest(agent=agent), self.assertRaises(lb.LogbuchFehler):
                lb.neuer_eintrag(self.wurzel, "HANDLUNG", agent, "Text")
        with self.assertRaises(lb.LogbuchFehler):
            lb.neuer_eintrag(self.wurzel, "HANDLUNG", "ki:claude", "Text", fahrt="Fahrt1")
        with self.assertRaises(lb.LogbuchFehler):
            lb.neuer_eintrag(self.wurzel, "UNSINN", "ki:claude", "Text")
        self.assertEqual(lb.lade(self.wurzel), [])

    def test_marken_regeln(self):
        self.assertEqual(lb.normalisiere_marken("[E3 · NEU-HIER · P0 · unter H1–H4]"),
                         "E3 · NEU-HIER · P0 · unter H1–H4")
        self.assertEqual(lb.normalisiere_marken("E1, BEKANNT | P1 SACKGASSE"), "E1 · BEKANNT · P1 · SACKGASSE")
        self.assertEqual(lb.normalisiere_marken("E2 · NEU · P2"), "E2 · NEU · P2")
        falsche = ("E5 · BEKANNT · P0", "E1 · P0", "E1 · E2 · BEKANNT · P0", "E1 · NEU · P0",
                   "E1 · BEKANNT · P0 · unter", "E1 · BEKANNT · P0 · WIDERLEGT · SACKGASSE")
        for falsch in falsche:
            with self.subTest(marken=falsch), self.assertRaises(lb.LogbuchFehler):
                lb.normalisiere_marken(falsch)

    def test_windows_zeilenenden_und_bom_bleiben_gueltig(self):
        self.drei_eintraege()
        roh = ("\r\n".join(self.zeilen()) + "\r\n").encode("utf-8")
        lb.logbuch_pfad(self.wurzel).write_bytes(b"\xef\xbb\xbf" + roh)
        self.assertEqual(self.fehler(), [])

    def test_leeres_logbuch(self):
        self.assertEqual(lb.lade(self.wurzel), [])
        self.assertEqual(lb.stand([]), (0, lb.GENESIS))
        self.assertEqual(lb.pruefe([]), ([], []))

    def test_kommandozeile(self):
        basis = ["--wurzel", str(self.wurzel)]
        self.assertEqual(lb.main(basis + ["neu", "--art", "handlung", "--agent", "ki:claude", "--text", "per Kommandozeile"]), 0)
        self.assertEqual(lb.main(basis + ["pruefen"]), 0)
        self.assertEqual(lb.main(basis + ["neu", "--art", "KORREKTUR", "--agent", "ki:claude", "--text", "ohne Bezug"]), 1)
        self.assertEqual(len(lb.lade(self.wurzel)), 1)


if __name__ == "__main__":
    unittest.main()
