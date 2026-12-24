"""F02, Etappe 2: Einordnung der Gegenprüfungen in Logbuch Nr. 1–59 und Auswertung.

Regeln: F02-E2-Festlegung.md (SHA-256 in Logbuch Nr. 60). Die Einordnung ist Handarbeit
von ki:claude; dieses Skript hält sie fest, zählt nach Abschnitt 6 und schreibt die
Tabellen in F02-E2-Bestand.md und F02-E2-Bestand.csv.

    python3 bestand.py            # Tabellen und Auswertung neu schreiben
    python3 bestand.py --pruefen  # nur prüfen, ob beide Dateien zum Skript passen
"""

import csv
import io
import sys
from collections import namedtuple
from pathlib import Path

HIER = Path(__file__).resolve().parent
MD = HIER / "F02-E2-Bestand.md"
CSV = HIER / "F02-E2-Bestand.csv"

C, G, P, M = "C", "G", "P", "M"
NAME = {C: "ki:claude", G: "ki:gpt", P: "ki:perplexity", M: "mensch:waschtl904", "–": "nicht genannt"}

E = namedtuple("E", "nr pruefer urheber ziel weg art sicherheit abhaengig zug anmerkung")
F1, F2 = "F01-FAHRT", "F02-FAHRT"
GP1, GP2, KG = "Gegenprüfung O-003/O-004", "Gegenprüfung O-007", "KÜSTENKARTE-GPT"
UNKL_WEG = "Ob Quelle oder eigene Überlegung, lässt sich aus dem Bestand nicht bestimmen."
GLEICHER_KERN = "Im Kern derselbe Gedanke wie im gelieferten Beweis; ob eigener Weg, ist nicht bestimmbar."

EINHEITEN = [
    E("9", C, "–", "Sichtbarkeit der Repos Odysseus (öffentlich) und Odysseus-Korpus-privat (privat)", "GitHub-API abgefragt", "Q", "S3: beide Repos", "", "unklar", "Der Bestand nennt nicht, wessen Angabe geprüft wurde."),
    E("10", C, P, "Stand Nr. 9 · 9121043adede in der Übergabe", "Abgleich mit dem Repo", "B", "S3: Nummer und Hash-Anfang", "", "sicher", ""),
    E("10", C, G, "Stand Nr. 9 · 9121043adede in der Übergabe", "Abgleich mit dem Repo", "B", "S3: Nummer und Hash-Anfang", "", "sicher", ""),
    E("10, 13", P, C, f"Restklassensysteme in der Forschung zu Beschleunigern für neuronale Netze ({F1} @84b25f6)", "arXiv:2306.09481, Auszug; Folgebericht Nr. 13: Moduln nicht notwendig prim", "Q", "S3: Auszug", "", "sicher", ""),
    E("10", G, C, f"Schwächen des Restklassensystems: Vergleichen, Teilen, Vorzeichen, Überlauf ({F1} @84b25f6)", "Garner (1959), Auszug", "Q", "S3: Auszug", "", "sicher", ""),
    E("10", P, C, f"Freivalds (1977): A · B = C mit Zufallsvektoren in O(n²) prüfbar ({F1} @84b25f6)", "bibliografischer Datensatz", "Q", "S3: nur die Zuordnung", "", "sicher", ""),
    E("10, 13", G, C, f"Freivalds (1977): A · B = C mit Zufallsvektoren in O(n²) prüfbar ({F1} @84b25f6)", "Freivalds (1979), §3, Satz 3, Auszug; Folgebericht Nr. 13: ohne Primzahlmodul", "Q", "S3: Auszug einer anderen als der zitierten Arbeit", "", "sicher", ""),
    E("10", P, C, f"Schwartz–Zippel: Schranke d/|S| ({F1} @84b25f6)", "Schwartz bibliografisch, Zippel im Auszug", "Q", "S3: Auszug", "", "sicher", ""),
    E("10", G, C, f"Schwartz–Zippel: Schranke d/|S| ({F1} @84b25f6)", "Schwartz, Lemma 1 und Korollar 1; Zippel, Satz 1; Auszüge", "Q", "S3: Auszug", "", "sicher", ""),
    E("10", P, C, f"Karp und Rabin (1987): Fingerabdrücke modulo einer Primzahl ({F1} @84b25f6)", "Zusammenfassung", "Q", "S3: Zusammenfassung", "", "sicher", ""),
    E("10", G, C, f"Karp und Rabin (1987): Fingerabdrücke modulo einer Primzahl ({F1} @84b25f6)", "Auszug", "Q", "S3: Auszug", "", "sicher", ""),
    E("10", P, C, f"Huang und Abraham (1984): Prüfsummen für Matrixrechnungen ({F1} @84b25f6)", "Zusammenfassung", "Q", "S3: Zusammenfassung", "", "sicher", ""),
    E("10, 13", G, C, f"Huang und Abraham (1984): Prüfsummen für Matrixrechnungen ({F1} @84b25f6)", "Satz 4.1, Auszug; Folgebericht Nr. 13: ohne Primzahlen", "Q", "S3: Auszug", "", "sicher", ""),
    E("10, 12", P, C, "O-002b, Satz von Mertens aus dem Gedächtnis (Nr. 7)", "Mertens (1874), bibliografischer Datensatz", "Q", "S3: nur die Zuordnung", "", "sicher", ""),
    E("10, 12", G, C, "O-002b, Satz von Mertens aus dem Gedächtnis (Nr. 7)", "Rosser und Schoenfeld (1962), Satz 8, Auszug", "Q", "S3: Auszug", "", "sicher", ""),
    E("10", G, P, "Patent WO2013176852A1: Restklassen-Recheneinheit", "Auszüge aus Beschreibung und Ansprüchen", "Q", "S3: Auszüge", "Fund baute teilweise auf ki:perplexity auf (Regel 6)", "unklar", "Eigenes Lesen ist dokumentiert, eine Prüfung der Angaben von ki:perplexity nicht."),
    E("10", G, P, "Patent US12242894B2: Aktivierungsfunktionen in Restklassendarstellung", "Auszüge", "Q", "S3: Auszüge", "Fund baute teilweise auf ki:perplexity auf (Regel 6)", "unklar", "Eigenes Lesen ist dokumentiert, eine Prüfung der Angaben von ki:perplexity nicht."),
    E("10", G, P, "Patent US20240168841A1, Abruf bei ki:perplexity gescheitert", "von ki:gpt geöffnet", "Q", "S3: unvollständig gelesen", "Fund baute teilweise auf ki:perplexity auf (Regel 6)", "unklar", "Eigenes Lesen ist dokumentiert, eine Prüfung der Angaben von ki:perplexity nicht."),
    E("10", C, "P, G", "Lesestände, DOIs und Patentfunde aus beiden Übergaben, eingetragen in die Küstenkarte zu F01", "ohne eigene Kontrolle übernommen", "Ü", "–", "", "sicher", ""),
    E("11", G, C, "„höchstens etwa das 5,5-Fache“ (Chat, festgehalten in Nr. 11)", "Hinweis: größere Räder sparen mehr, der Faktor wächst logarithmisch", "N|Q", "offen: Weg nicht dokumentiert", "", "sicher", UNKL_WEG),
    E("12", C, G, "Wiedergabe von Rosser und Schoenfeld: 1 ± 1/(2 ln² x) für x ≥ 286", "mertens_schranken.py", "N", "S3: 286 ≤ x ≤ 10^7", "", "sicher", ""),
    E("20", G, C, "Logbuch Nr. 1–17, Stand 0b17a9d9b493", f"alle 17 Hashes neu berechnet und verglichen ({GP1}, §1)", "B", "S3: Nr. 1–17", "", "sicher", "Prüfziel „unverändert?“, daher B (Festlegung §4)."),
    E("20", P, C, "Stand Nr. 17 in der Übergabe", "ohne Abgleich übernommen", "Ü", "–", "", "sicher", ""),
    E("20", C, G, "Commit f3cdbdb enthält nur Gegenprüfung und Prüfplan, keine private Festlegung", "Commit eingesehen", "B", "S3: ein Commit", "", "sicher", ""),
    E("20", C, G, "Prüfung auf GitHub zu f3cdbdb", "Ergebnis gelesen", "B", "S3: ein Lauf", "", "sicher", ""),
    E("20", C, G, "Seiten, Sätze und DOIs aus der Gegenprüfung, eingetragen in die Küstenkarte zu F01", "ohne eigene Kontrolle übernommen", "Ü", "–", "", "sicher", ""),
    E("20, 22", G, C, "modul_vergleich.py als Beleg für O-003 und O-004 (Nr. 14, 15)", f"Durchsicht: nur feste Moduln, keine Zufallsauswahl aus Primzahlen ({GP1}, §5)", "B", "S3: ein Programm", "", "sicher", ""),
    E("21", G, C, "O-003, Beispiele 2^(k−1)·x(x+1) mod 2^k und 5(x³−x) mod 15 (Nr. 14)", f"eigene Begründung ({GP1}, §2): modulo 2^k wie im Beweis von ki:claude, modulo 15 anders", "B|N", "S4: k ≥ 2", "", "sicher", "Teils derselbe Weg wie im gelieferten Beweis."),
    E("21", G, C, "O-003: „braucht einen Körper“ (Nr. 14)", f"eigenes Gegenbeispiel ax für m = ab und Beweis der Kennzeichnung ({GP1}, §2)", "N", "S4: m ≥ 2, Polynome über ℤ/m", "", "sicher", ""),
    E("21", C, G, f"Gegenbeispiel ax mit genau a Nullstellen für m = ab ({GP1}, §2)", "nachgerechnet", "N", "S3: alle zusammengesetzten m ≤ 400", "", "sicher", ""),
    E("22", G, C, "O-004: modulo 2^k bleiben Vielfache von 2^k unsichtbar, jede ungerade Zahl erkennt jedes Einzelbit (Nr. 15)", f"eigene Kennzeichnung: alle Einzelbits genau dann, wenn m einen ungeraden Teiler > 1 hat ({GP1}, §3)", "N", "S4", "", "sicher", ""),
    E("22", G, C, "O-004: Schranke log|e| / (N · log P) und ihr Kurzbeweis (Nr. 15)", f"Kurzbeweis durchgesehen, Randfall e = ±1 gefunden und auf demselben Weg berichtigt ({GP1}, §3)", "B", "S4: unabhängige Gleichverteilung", "", "sicher", "Ein gelieferter Beweis wurde geprüft und ausgebessert."),
    E("22", G, C, f"„Die zufällige Wahl aus vielen Primzahlen erkennt jeden festen Fehler mit beweisbarer Wahrscheinlichkeit“ ({F1} @f76b8c7; Chat)", f"Gegenbeispiel {{3, 5}} mit e = 15 ({GP1}, §3)", "N", "S4", "", "sicher", ""),
    E("22", G, C, f"„Primzahlspezifisch sind genau zwei Dinge“ ({F1} @f76b8c7)", f"Verallgemeinerung auf paarweise teilerfremde Moduln ({GP1}, §3)", "N", "S4", "", "sicher", ""),
    E("23", C, G, f"O-006: Schranke gilt für paarweise teilerfremde Moduln ({GP1}, §3)", "modul_vergleich.py", "N", "S3: {4, 9, 25, 49, 121}, e ≤ 200 000", "", "sicher", ""),
    E("24", G, C, "Nr. 12: „für x ≥ 286 die Schranken 1 ± …“", f"Rosser und Schoenfeld, S. 70, (3.28)–(3.29): untere Schranke schon für x > 1 ({GP1}, §5)", "Q", "S3: Auszug", "", "sicher", ""),
    E("24", G, C, "Nr. 12: „unterhalb von 286 ist die obere Schranke verletzt“", f"Stetigkeitsargument ({GP1}, §5)", "N", "S4", "", "sicher", ""),
    E("24", C, G, f"„unter 286 nicht überall verletzt“ ({GP1}, §5)", "mertens_schranken.py: Verletzungen an den linken Rändern von 29 Intervallen", "N", "S3: x < 286", "", "unklar", "Der Eintrag präzisiert zugleich die eigene Aussage aus Nr. 12."),
    E("25", C, G, f"O-005, Kernschritt (Prüfplan §4, {GP1}, §4)", "pruefschranke_klein.py, verkleinert und erschöpfend", "N", "S3: verkleinerter Bereich", "", "sicher", ""),
    E("26", G, C, f"Entwurf für Etappe 2: „Ohne strukturierte Fehler gewinnt E zwangsläufig“ ({F1} @f76b8c7)", f"eigene Herleitung einer gemeinsamen Schranke für alle Zufallsvarianten mit Bereichskontrolle ({GP1}, §4)", "N", "S4: Voraussetzungen von §4", "", "sicher", ""),
    E("26", G, C, f"Entwurf für Etappe 2: F „erkennt Vielfache von 2^k ohne Division“ ({F1} @f76b8c7)", f"Gegenbeispiel m · 2^k ({GP1}, §3)", "N", "S4", "", "sicher", ""),
    E("26", C, G, "2^61 − 5 ist zusammengesetzt (Prüfplan, Variante G)", "Zerlegung 3 · 643 · 1195356666259043 berechnet", "N", "S3: eine Zahl", "", "sicher", ""),
    E("26", C, G, "2^61 − 1 ist prim (Prüfplan, Variante F)", "nachgerechnet", "N", "S3: eine Zahl", "", "unklar", "Die Aussage stammt ursprünglich aus dem Entwurf von ki:claude."),
    E("29", G, C, "O-007: höchstens ein Treffer für alle a und c genau dann, wenn m/ggT(a, m) ≥ 2^40 (Nr. 28)", f"eigene Zählung in Blöcken der Länge h ({GP2})", "B|N", "S4: Kernschritt von O-005", "", "sicher", GLEICHER_KERN),
    E("29, 32", G, C, "O-007: höchstens ein Treffer für alle a und c genau dann, wenn m/ggT(a, m) ≥ 2^40 (Nr. 28)", "test_o007_o008.py, erschöpfend", "N", "S3: B ≤ 17, m ≤ 40, a ≤ 20", "", "sicher", ""),
    E("29, 32", G, C, "O-007: 1099511627791 ist eine Primzahl über 2^40, 1048583 die kleinste über 2^20, 1048583² = 1099526307889 (Nr. 27, 28; F01-FAHRT @7071e6e)", "test_o007_o008.py: Probedivision bis zur jeweils nächsten Primzahl über 2^40 bzw. 2^20", "N", "S3: zwei Zahlen und ihre Lücken", "", "sicher", ""),
    E("29", G, C, "O-007: Zweierpotenzen brauchen 2^59; bei 2^41 und a = 2^19 gibt es 2^18 Lösungen (Nr. 27, 28)", f"eigene Herleitung der Schwelle k ≥ 40 + ⌊log₂ n⌋ ({GP2})", "B|N", "S4", "", "sicher", GLEICHER_KERN),
    E("29, 32", G, C, "O-007: Zweierpotenzen brauchen 2^59; bei 2^41 und a = 2^19 gibt es 2^18 Lösungen (Nr. 27, 28)", "test_o007_o008.py", "N", "S3: k ∈ {38, 39, 41, 58, 59}", "", "sicher", ""),
    E("32", G, C, "2^61 − 1 ist prim (Entwurf von ki:claude, im Prüfplan als F übernommen)", "Probedivision aller 829 Kandidaten bis 2^61 − 1 (primliste.py, pruefe_primliste.cpp)", "N", "S3: das Intervall", "", "unklar", "Im Prüfplan ist es zugleich eine eigene Aussage von ki:gpt."),
    E("37", P, C, "Stand Nr. 28 · 6bd35c3c202a in der Übergabe", "Dokumentabgleich mit dem letzten Eintrag, Kette nicht nachgerechnet", "B", "S3: Nummer und Hash-Anfang", "", "sicher", ""),
    E("37", C, G, "Stand Nr. 36 · 473b07112a2b in der Übergabe", "Abgleich mit dem Repo", "B", "S3: Nummer und Hash-Anfang", "", "sicher", ""),
    E("37", C, G, "Kette bis Nr. 36, darin Nr. 29–36 von ki:gpt", "logbuch.py pruefen", "B", "S3: Nr. 1–36", "", "sicher", ""),
    E("37", C, G, "Siegel S001 (Nr. 36)", "siegel.py pruefen", "B", "S3: ein Siegel", "", "sicher", ""),
    E("37", C, G, "nur öffentliche Teile veröffentlicht (Nr. 31)", "Dateiliste durchsucht", "B", "S3: Stand 211d917", "", "sicher", ""),
    E("37", C, G, "SHA-256 von e2/manifest.json (Nr. 35)", "Hash verglichen", "B", "S3: eine Datei", "", "sicher", "Prüfziel „unverändert?“."),
    E("37", C, G, "Quellprüfsummen im Manifest (Nr. 35)", "mit den Git-Blobs von 03de0c9 verglichen", "B", "S3: alle Quellen des Manifests", "", "sicher", ""),
    E("37", C, G, "Prüfplan F01-E2/1.0 unverändert (Nr. 35)", "git diff seit f3cdbdb", "B", "S3: eine Datei", "", "sicher", ""),
    E("37", C, G, "Prüfung auf GitHub zu den Commits von ki:gpt", "Ergebnis gelesen", "B", "S3: der gelesene Lauf", "", "sicher", ""),
    E("38", C, G, f"O-008: Schranke 2^−80 und ihr Beweis (Nr. 30, {GP2})", "Beweis nachvollzogen", "B", "S4: Voraussetzungen von O-008", "", "sicher", "Ein gelieferter Beweis wurde geprüft, nicht neu hergestellt."),
    E("38", C, G, "O-008: Schranke 2^−80 (Nr. 30)", "zwei_koordinaten.py: alle symmetrischen 4×4- und 3×3-Fehler mit Nulldiagonale, exakt und modulo 2 bis 16; volle Größe über die Formel", "N", "S3: die kleinen Fälle; volle Größe über ⌈B/h⌉", "", "sicher", ""),
    E("38", C, G, f"O-008, Gegenfall: ohne Symmetrie oder exakte Diagonale bis 1/B ({GP2})", "zwei_koordinaten.py", "N", "S3: die kleinen Fälle", "", "sicher", ""),
    E("38", C, G, "O-008: 2^39 ist die kleinste ausreichende Zweierpotenz, 2^38 nicht (Nr. 30)", "zwei_koordinaten.py", "N", "S3: die geprüften Zweierpotenzen", "", "sicher", ""),
    E("39, 41", C, G, "Programme A–G setzen Prüfplan 1.0 um (Nr. 31, 35)", "neun Dateien gelesen und mit §§2–7 abgeglichen; Befunde in Nr. 39", "B", "S2: keine Abweichung gefunden; Windows-Build nicht geprüft", "", "sicher", ""),
    E("41", C, G, "synthetische Kontrollen bestanden (Nr. 33)", "alle Tests von ki:gpt unter Linux mit g++ 13 erneut ausgeführt", "N", "S3: die Testfälle", "abhängig: Programme des Urhebers", "sicher", ""),
    E("41", C, G, "Referenztabelle und Artikelcodes aus referenz.py", "e2_gegenprobe.py: unabhängige Rechnung", "N", "S1: 30 zufällig erzeugte Mappen, keine Schranke", "", "sicher", ""),
    E("41", C, G, "Fälle K1–K3 nach Prüfplan", "e2_gegenprobe.py: Brute-Force-Auslegung", "N", "S1: 30 zufällig erzeugte Mappen, keine Schranke", "", "sicher", ""),
    E("41", C, G, "Urteile der Verfahren A–G", "e2_gegenprobe.py: 1680 Urteile gegen bekannte Sollwerte", "N", "S1: 30 zufällig erzeugte Mappen, keine Schranke", "führt die Programme von ki:gpt aus; Sollwerte unabhängig", "sicher", ""),
    E("41", C, G, "Liste D der 16 Primzahlen (Nr. 32, primliste.py)", "mit sympy berechnet", "N", "S3: 16 Zahlen und ihre Lücken", "", "sicher", ""),
    E("42", M, G, "Sollwert der SHA-256 von Online Retail.xlsx im Manifest (Nr. 34)", "Get-FileHash am UCI-Original auf F01-Windows-01", "B", "S3: eine Datei", "Anleitung von ki:claude", "sicher", "Prüfziel „gleich?“, daher B."),
    E("42", C, M, "Ausgabe „STIMMT“", "übernommen, ohne Download und Rechner selbst zu sehen", "Ü", "–", "", "sicher", ""),
    E("49", C, P, "Stand Nr. 48 · a69b61193365 in der Übergabe", "Abgleich mit dem Repo", "B", "S3: Nummer und Hash-Anfang", "", "sicher", ""),
    E("49", P, C, "Stand Nr. 48 in der Übergabe von ki:claude", "gemeldet, ohne den Endeintrag zu sehen", "Ü", "–", "", "sicher", ""),
    E("49", P, C, f"„Zertifizierende Algorithmen liefern mit jedem Ergebnis einen Beleg …“ ({F2} @60dc0e7)", "McConnell u. a., Alkassar u. a., Auszüge", "Q", "S3: Auszüge", "", "sicher", ""),
    E("49", P, C, f"„Primzahlbeweise haben kurze, schnell prüfbare Zertifikate (Pratt 1975, ECPP)“ ({F2} @60dc0e7)", "PARI/GP-Dokumentation zu primecert und primecertisvalid, Auszug", "Q", "S3: Auszug", "", "sicher", ""),
    E("49", P, C, f"Primkörper wie Mersenne31, BabyBear, Goldilocks (Plonky3), binäre Körper (Binius) ({F2} @60dc0e7)", "Plonky3-Seite und Erklärung von LambdaClass, Auszüge", "Q", "S3: Auszüge", "", "sicher", ""),
    E("49", P, C, f"„Das Erzeugen solcher Belege kostet bisher ein Vielfaches der Rechnung selbst“ ({F2} @60dc0e7)", "Pinocchio, Auszug", "Q", "S3: Auszug", "", "sicher", ""),
    E("49", P, C, f"Prüfungen nach Freivalds in KI-Modellen, etwa Slalom ({F2} @60dc0e7)", "Slalom, Auszug", "Q", "S3: Auszug", "", "sicher", ""),
    E("49", P, C, f"„Zwischenspeichern von Ergebnissen ist Alltag …“ ({F2} @60dc0e7)", "Bazel-Dokumentation, Auszug", "Q", "S3: Auszug", "", "unklar", "Als neue Quelle zur exakten Wiederverwendung eingetragen, nicht als Prüfung dieser Aussage."),
    E("49", C, P, "übrige Quellenangaben der ersten Runde zu F02, eingetragen in deren Küstenkarte", "ohne eigene Kontrolle übernommen, außer Nr. 50", "Ü", "–", "", "sicher", ""),
    E("50", C, P, "Agentic Plan Caching: 50,31 %, 27,28 % und 96,61 %", "Zusammenfassung von arXiv 2506.14852", "Q", "S3: Zusammenfassung", "", "sicher", ""),
    E("50", C, P, "Asteria: Ähnlichkeitssuche und Urteil eines LLM, kein Zertifikat", "Zusammenfassungen von arXiv 2509.17360 v1 und v2", "Q", "S3: Zusammenfassungen", "", "sicher", ""),
    E("51", P, C, f"„Wer sein eigenes Ergebnis prüft, zahlt drauf“ ({F2} @60dc0e7)", "Hinweis", "Q|N", "offen: Weg nicht dokumentiert", "", "sicher", UNKL_WEG),
    E("51", P, C, f"Leitregel: „… wenn dieselbe Frage oft genug wiederkommt“ ({F2} @60dc0e7)", "Hinweis", "Q|N", "offen: Weg nicht dokumentiert", "", "sicher", UNKL_WEG),
    E("51", P, C, f"„Das Erzeugen solcher Belege kostet bisher ein Vielfaches“ als allgemeine Aussage ({F2} @60dc0e7)", "Hinweis zu zertifizierenden Algorithmen", "Q|N", "offen: Weg nicht dokumentiert", "", "sicher", UNKL_WEG),
    E("51", P, C, f"„Hier wirkt … O-003“ neben binären Körpern ({F2} @60dc0e7)", "Hinweis: binäre Erweiterungskörper sind keine Restklassenringe modulo 2^k", "Q|N", "offen: Weg nicht dokumentiert", "", "sicher", UNKL_WEG),
    E("51", C, P, "Kostenmodell G + S + N·(V + L) < N·R", "übernommen", "Ü", "–", "", "sicher", "Modellvorschlag, keine Tatsachenaussage."),
    E("54", G, C, "Stand Nr. 48 · a69b61193365 in der Übergabe", "Abgleich mit dem Repo", "B", "S3: Nummer und Hash-Anfang", "", "sicher", ""),
    E("54", G, C, "Kette bis Nr. 48", "Projektwerkzeug", "B", "S3: Nr. 1–48", "", "sicher", ""),
    E("54", G, C, "Kette bis Nr. 53 (Commit 8ab0d1e)", "Projektwerkzeug", "B", "S3: Nr. 1–53", "", "sicher", ""),
    E("56", G, P, "Agentic Plan Caching: 50,31 % Kostensenkung und 96,61 % der Vergleichsleistung", f"Original, §4.2 ({KG}, §2.3)", "Q", "S3: Auszug", "", "sicher", ""),
    E("56", G, P, "Wartezeit an einem Kleinversuch mit FinanceBench erläutert", f"Original, §4.3 und Tabelle 3 ({KG}, §2.3)", "Q", "S3: Auszug", "", "sicher", ""),
    E("56", G, C, "Nr. 50: „27,28 % weniger Wartezeit im Mittel“", f"aus Tabelle 3 nachgerechnet: −27,28 % gegen die auf Genauigkeit, +41,80 % gegen die auf Kosten optimierte Variante ({KG}, §2.3)", "N", "S3: zwei Quotienten", "", "sicher", ""),
    E("57", G, C, f"„Primzahlbeweise haben kurze, schnell prüfbare Zertifikate (Pratt 1975, ECPP)“ ({F2} @60dc0e7)", f"Pratt (1975), Abstract ({KG}, §3.3)", "Q", "S3: Abstract", "", "sicher", ""),
    E("57", G, C, "O-009: primecert erzeugt, primecertisvalid prüft ein ECPP-Zertifikat", f"PARI/GP-Handbuch 2.17.1, §§3.8.72 und 3.8.77–79 ({KG}, §3.3)", "Q", "S3: Auszug einer anderen Version als 2.19.1", "", "unklar", "Als Hintergrund zu O-009 gelesen, nicht ausdrücklich als Prüfung einer Aussage."),
    E("57", G, C, f"„Das Erzeugen solcher Belege kostet bisher ein Vielfaches der Rechnung selbst“ ({F2} @60dc0e7)", f"SafetyNets, zkCNN, FlashProve u. a., Auszüge ({KG}, §4)", "Q", "S3: Auszüge", "", "sicher", ""),
    E("57", G, C, f"Primkörper (Plonky3) und binäre Körper (Binius) in Beweissystemen ({F2} @60dc0e7)", f"READMEs von Plonky3 und Binius, Posen und Diamond, §6 ({KG}, §4)", "Q", "S3: Auszüge", "", "sicher", ""),
    E("57", G, C, "Nr. 51: „Binäre Körper wie in Binius sind keine Restklassenringe modulo 2^k, O-003 sagt über sie nichts“", f"elementare Herleitung aus der Körperdefinition ({KG}, §4)", "N", "S4", "", "unklar", "Steht als eigene Aussage, nicht als Prüfung von Nr. 51 gekennzeichnet."),
    E("58", G, C, "O-009 und O-011: je eine Primzahl mit 100, 200, 300 und 400 Stellen", f"Durchsicht von zertifikat_zeiten.py: nextprime legt die Stellenzahl nicht fest ({KG}, §3.3)", "B", "S3: ein Programm", "", "sicher", ""),
    E("58", G, C, "O-011: ab 200 Stellen bekommt man den Beleg fast umsonst", f"Abgleich mit den gemeldeten Zeiten: je ein Fall und ein Lauf ({KG}, §3.3)", "B", "S3: drei Fälle", "", "sicher", ""),
    E("59", G, C, "Entwurf der Festlegung für Etappe 2 (Nr. 53)", f"Durchsicht ({KG}, §7)", "B", "S2: Vorschläge, keine Fehlerschranke", "", "unklar", "Methodenvorschlag, keine Tatsachenaussage."),
]

ARTEN = {"N", "B", "Q", "Ü", "B|N", "N|Q", "Q|N"}


def pruefe_daten():
    for i, e in enumerate(EINHEITEN, 1):
        assert e.art in ARTEN, (i, e.art)
        assert e.zug in ("sicher", "unklar"), (i, e.zug)
        assert e.pruefer in NAME, (i, e.pruefer)
        if "|" in e.art or e.zug == "unklar":
            assert e.anmerkung, f"Einheit {i}: Unklares braucht eine Begründung"
        assert e.pruefer not in e.urheber.split(", "), f"Einheit {i}: eigene Aussage"
    nummern = [int(e.nr.split(",")[0]) for e in EINHEITEN]
    assert nummern == sorted(nummern), "Reihenfolge nach Logbuch-Nummer"
    assert all(1 <= n <= 59 for n in nummern)


def kann_n(art):
    return "N" in art.split("|")


def zaehle(einheiten, mit_unklarer_zugehoerigkeit):
    menge = [e for e in einheiten if e.art != "Ü" and (e.zug == "sicher" or mit_unklarer_zugehoerigkeit)]
    d = len(menge)
    n_min = sum(e.art == "N" for e in menge)
    n_max = sum(kann_n(e.art) for e in menge)
    return d, n_min, n_max


def urteil(d, n_min, n_max):
    if d == 0:
        return "GRENZE"
    if 2 * n_min > d:
        return "DAFÜR"
    if 2 * n_max <= d:
        return "DAGEGEN"
    return "GRENZE"


def prozent(z, n):
    return f"{100 * z / n:.1f} %".replace(".", ",")


def bereich(lo, hi, d):
    if not d:
        return "–"
    return prozent(lo, d) if lo == hi else f"{prozent(lo, d)} bis {prozent(hi, d)}"


def zelle(text):
    return str(text).replace("|", "\\|")


def tabelle_md():
    kopf = ["lfd", "Nr.", "Prüfer", "Urheber", "Prüfziel", "Kontrollweg", "Art", "Sicherheit",
            "Abhängigkeit", "Zugehörigkeit", "Aufwand", "Anmerkung"]
    zeilen = ["| " + " | ".join(kopf) + " |", "|" + "---|" * len(kopf)]
    for i, e in enumerate(EINHEITEN, 1):
        werte = [i, e.nr, e.pruefer, e.urheber, e.ziel, e.weg, e.art, e.sicherheit,
                 e.abhaengig or "–", e.zug, "unbekannt", e.anmerkung or "–"]
        zeilen.append("| " + " | ".join(zelle(w) for w in werte) + " |")
    return "\n".join(zeilen)


def auswertung_md():
    a = zaehle(EINHEITEN, False)
    b = zaehle(EINHEITEN, True)
    ua, ub = urteil(*a), urteil(*b)
    gesamt = ua if ua == ub else "GRENZE"
    n_ue = sum(e.art == "Ü" for e in EINHEITEN)
    n_zug = sum(e.zug == "unklar" for e in EINHEITEN)
    z = []
    z.append(f"Eingeordnet sind **{len(EINHEITEN)} Einheiten**: {n_ue} Übernahmen (Ü), die nicht zählen, "
             f"und {n_zug} Handlungen, bei denen schon unklar ist, ob sie Gegenprüfungen sind.")
    z.append("")
    z.append("| Auswertung nach §6 | D | N sicher | N möglich | Anteil N | Urteil |")
    z.append("|---|---:|---:|---:|---|---|")
    for name, (d, lo, hi), u in (("ohne die Handlungen mit unklarer Zugehörigkeit", a, ua),
                                 ("mit ihnen", b, ub)):
        z.append(f"| {name} | {d} | {lo} | {hi} | {bereich(lo, hi, d)} | {u} |")
    z.append("")
    z.append(f"**Urteil über Teil (a) von H-003: {gesamt}.** "
             + ("Beide Auswertungen stimmen überein." if ua == ub else
                "Die beiden Auswertungen weichen voneinander ab."))
    z.append("")
    z.append("| Art | Einheiten | davon mit dokumentierter Zeit |")
    z.append("|---|---:|---:|")
    for art in ("N", "B", "Q", "B|N", "N|Q", "Q|N", "Ü"):
        menge = [e for e in EINHEITEN if e.art == art]
        if menge:
            z.append(f"| {zelle(art)} | {len(menge)} | 0 |")
    z.append("")
    z.append("| Prüfer | D | N sicher | N möglich | Anteil N | Anteil N mit unklarer Zugehörigkeit |")
    z.append("|---|---:|---:|---:|---|---|")
    for p in (C, G, P, M):
        eigene = [e for e in EINHEITEN if e.pruefer == p]
        d, lo, hi = zaehle(eigene, False)
        d2, lo2, hi2 = zaehle(eigene, True)
        z.append(f"| {NAME[p]} | {d} | {lo} | {hi} | {bereich(lo, hi, d)} | {bereich(lo2, hi2, d2)} |")
    return "\n".join(z)


def grob_md():
    """Empfindlichkeit, nicht entscheidend: eine Einheit je Logbucheintrag, Prüfer und Art."""
    gruppen = {}
    for e in EINHEITEN:
        if e.art == "Ü" or e.zug != "sicher":
            continue
        gruppen.setdefault((e.nr.split(",")[0], e.pruefer, e.art), e.art)
    d = len(gruppen)
    lo = sum(a == "N" for a in gruppen.values())
    hi = sum(kann_n(a) for a in gruppen.values())
    return (f"Grob gezählt – eine Einheit je Logbucheintrag, Prüfer und Art, ohne unklare Zugehörigkeit – "
            f"ergäben sich D = {d}, N sicher = {lo}, N möglich = {hi}, also {bereich(lo, hi, d)}.")


def stichprobe_md():
    teile = [i for i in range(3, len(EINHEITEN) + 1, 3)]
    unklar = [i for i, e in enumerate(EINHEITEN, 1) if ("|" in e.art or e.zug == "unklar") and i % 3]
    return (f"Durch 3 teilbar ({len(teile)}): {', '.join(map(str, teile))}.\n\n"
            f"Zusätzlich unklar ({len(unklar)}): {', '.join(map(str, unklar))}.\n\n"
            f"Zusammen {len(teile) + len(unklar)} von {len(EINHEITEN)} Einheiten.")


BLOECKE = {"auswertung": auswertung_md, "grob": grob_md, "stichprobe": stichprobe_md, "tabelle": tabelle_md}


def ersetze(text, name, inhalt):
    anfang, ende = f"<!-- {name}:anfang -->", f"<!-- {name}:ende -->"
    i, j = text.index(anfang) + len(anfang), text.index(ende)
    return text[:i] + "\n" + inhalt + "\n" + text[j:]


def csv_text():
    puffer = io.StringIO()
    w = csv.writer(puffer, lineterminator="\n")
    w.writerow(["lfd", "logbuch", "pruefer", "urheber", "pruefziel", "kontrollweg", "art", "sicherheit",
                "abhaengigkeit", "zugehoerigkeit", "aufwand", "anmerkung"])
    for i, e in enumerate(EINHEITEN, 1):
        w.writerow([i, e.nr, NAME[e.pruefer], ", ".join(NAME.get(u, u) for u in e.urheber.split(", ")),
                    e.ziel, e.weg, e.art, e.sicherheit, e.abhaengig, e.zug, "unbekannt", e.anmerkung])
    return puffer.getvalue()


def main():
    pruefe_daten()
    md = MD.read_text(encoding="utf-8")
    neu = md
    for name, f in BLOECKE.items():
        neu = ersetze(neu, name, f())
    if "--pruefen" in sys.argv:
        ok = neu == md and CSV.read_text(encoding="utf-8") == csv_text()
        print("Bestand passt zum Skript." if ok else "Bestand weicht vom Skript ab.")
        return 0 if ok else 1
    MD.write_text(neu, encoding="utf-8")
    CSV.write_text(csv_text(), encoding="utf-8")
    print(auswertung_md().split("\n\n")[0])
    for d, lo, hi in (zaehle(EINHEITEN, False), zaehle(EINHEITEN, True)):
        print(f"D = {d}, N sicher = {lo}, N möglich = {hi} -> {urteil(d, lo, hi)}")
    print(grob_md())
    return 0


if __name__ == "__main__":
    sys.exit(main())
