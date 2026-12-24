"""Reine Funktionstests mit künstlichen XLSX-Minimaldaten. Keine Messungen."""
import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

import referenz


def _mappe(datei, fehler=None):
    schema = "http://schemas.openxmlformats.org/"
    rel = schema + "officeDocument/2006/relationships"
    ns = schema + "spreadsheetml/2006/main"
    tabelle = []

    def zeile(*zellen):
        nr = len(tabelle) + 1
        xml = [f'<row r="{nr}">']
        for spalte, typ, wert in zellen:
            if typ == "inlineStr":
                inhalt = f"<is><t>{wert}</t></is>"
            elif typ == "formel":
                typ, inhalt = "n", "<f>1+1</f><v>2</v>"
            else:
                inhalt = f"<v>{wert}</v>"
            xml.append(f'<c r="{spalte}{nr}" t="{typ}">{inhalt}</c>')
        tabelle.append("".join(xml) + "</row>")

    zeile(("A", "s", 0), ("C", "s", 1), ("E", "s", 2),
          ("F", "inlineStr", "InvoiceNo" if fehler == "doppelt" else "Sonstiges"))
    for nr in ("002", 2, 3, 4):
        feld = ("A", "inlineStr", nr) if nr == "002" else ("A", "n", nr)
        zeile(feld, ("C", "s", 3), ("E", "n", "1.5"), ("F", "b", "1"))
        zeile(feld, ("C", "inlineStr", " Z "), ("E", "n", 1))
    zeile(("A", "n", 5), ("C", "n", "1.0"), ("E", "n", 1))
    zeile(("A", "n", "5E0"), ("C", "inlineStr", "Ä"), ("E", "n", 1))
    zeile(("A", "str", " 2 "), ("C", "str", "Z"), ("E", "n", 2))
    zeile(("C", "str", "X"))
    zeile(("A", "str", "CX"), ("E", "n", 0))
    zeile(("A", "str", "C9"), ("C", "str", "X"))
    zeile(("A", "str", " c6 "), ("C", "str", "X"), ("E", "n", -1))
    zeile(("A", "str", "C6"), ("C", "str", "X"), ("E", "n", 1))
    for wert in (0, -2):
        zeile(("A", "n", 7), ("C", "str", "X"), ("E", "n", wert))
    if fehler and fehler != "doppelt":
        zeile(("A", fehler, "1.5"), ("C", "str", "X"), ("E", "n", 1))
    with ZipFile(datei, "w") as z:
        z.writestr("xl/workbook.xml",
                   f'<workbook xmlns="{ns}" xmlns:r="{rel}"><sheets>'
                   '<sheet r:id="w9"/><sheet r:id="w1"/></sheets></workbook>')
        z.writestr("xl/_rels/workbook.xml.rels",
                   f'<Relationships xmlns="{schema}package/2006/relationships">'
                   f'<Relationship Id="t" Type="{rel}/sharedStrings" Target="sharedStrings.xml"/>'
                   f'<Relationship Id="w1" Type="{rel}/worksheet" Target="worksheets/other.xml"/>'
                   f'<Relationship Id="w9" Type="{rel}/worksheet" Target="/xl/worksheets/x.xml"/>'
                   '</Relationships>')
        z.writestr("xl/sharedStrings.xml",
                   f'<sst xmlns="{ns}"><si><t>InvoiceNo</t></si><si><t>StockCode</t></si>'
                   '<si><t>Quantity</t></si><si><r><t>00</t></r><r><t>1</t></r>'
                   '<rPh><t>Ignorieren</t></rPh></si></sst>')
        z.writestr("xl/worksheets/other.xml", "<worksheet/>")
        z.writestr("xl/worksheets/x.xml", f'<worksheet xmlns="{ns}"><sheetData>'
                   + "".join(tabelle) + "</sheetData></worksheet>")


def test_faelle():
    with TemporaryDirectory() as tmp:
        datei = Path(tmp) / "mini.xlsx"
        _mappe(datei)
        ziel = Path(tmp) / "faelle"
        ziel.mkdir()
        with patch("referenz.secrets.randbelow", return_value=0):
            info = referenz.erzeuge(datei, ziel)
        json.dumps(info)
        assert (info["zeilen"], info["n"], info["q"]) == (18, 5, 4)
        assert info["eindeutige_paare"] == 10 and info["duplikate"] == 1
        assert list(info["ausgeschlossen"].values()) == [1, 1, 1, 2, 2]
        assert len(info["soll"]) == len(list(ziel.iterdir())) == 8
        kopf = b"ODY1" + struct.pack("<I", 4)
        for name in ("001", "1", "Z", "Ä"):
            b = name.encode()
            kopf += struct.pack("<I", len(b)) + b
        t = [4, 0, 4, 0, 0, 1, 0, 1, 4, 0, 4, 0, 0, 1, 0, 1]

        def erwartet(**ersatz):
            daten = t.copy()
            for idx, wert in ersatz.items():
                daten[int(idx[1:])] = wert
            return kopf + struct.pack("<16Q", *daten)

        def lade(fall):
            return (ziel / (fall + ".bin")).read_bytes()

        assert lade("K0") == erwartet()
        assert lade("K1") == erwartet(i1=1, i4=1)
        assert lade("K2") == erwartet(i1=1, i4=1, i11=1, i14=1, i2=3, i8=3, i7=0, i13=0)
        assert lade("K3") == erwartet(i2=0, i8=0)
        assert lade("K4") == erwartet(i1=1)
        assert lade("K5a") == erwartet(i0=6)
        assert lade("K5b") == erwartet()[:-1]
        assert lade("K5c") == erwartet()[:12] + b"!!!" + erwartet()[15:]
        try:
            referenz.erzeuge(datei, ziel)
        except ValueError:
            pass
        else:
            raise AssertionError("Vorhandene Dateien überschrieben")


def test_rang_und_grenzen():
    t = [[4 if i == j else 2 for j in range(4)] for i in range(4)]
    optionen = [(i, j, s) for i in range(4) for j in range(i+1, 4) for s in (-1, 1)]
    for rang, soll in enumerate(optionen):
        with patch("referenz.secrets.randbelow", return_value=rang) as los:
            m = referenz._mutationen(t)
            los.assert_called_once_with(len(optionen))
            assert m["K1"]["delta"] == [soll]
            assert m["K2"]["tupel"] == (0, 1, 2, 3)
            assert m["K3"]["delta"] == [(0, 1, -2)]
    try:
        referenz._k2([14, 12, 8, 0], [0, 0, 0, 0])
    except referenz.Grenze:
        pass
    else:
        raise AssertionError("Fehlendes K2-Tupel akzeptiert")


def test_fehler():
    with TemporaryDirectory() as tmp:
        datei = Path(tmp) / "fehler.xlsx"
        for fehler in ("doppelt", "b", "e", "d", "n", "formel", "s"):
            _mappe(datei, fehler)
            try:
                referenz._tabelle(datei)
            except referenz.Grenze:
                raise
            except ValueError:
                pass
            else:
                raise AssertionError(f"Unerwartet akzeptiert: {fehler}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Tests ohne -O starten")
    test_faelle()
    test_rang_und_grenzen()
    test_fehler()
    print("Synthetische Referenztests bestanden.")
