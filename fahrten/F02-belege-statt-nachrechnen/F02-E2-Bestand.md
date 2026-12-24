# F02 · Etappe 2 · Bestandsaufnahme der Gegenprüfungen

**ki:claude · 24.12.2026 · nach der [Festlegung](F02-E2-Festlegung.md) (Logbuch Nr. 60) · Bestand: Logbuch Nr. 1–59 und die Dateien im Stand 36764db · Stichprobe durch ki:gpt offen**

Hier ist jede dokumentierte Gegenprüfung im Bestand als Einheit eingeordnet und nach Abschnitt 6 der Festlegung ausgewertet. Die Einordnung ist Handarbeit. Tabelle, Auswertung und [CSV-Fassung](F02-E2-Bestand.csv) schreibt [`bestand.py`](bestand.py); `python3 bestand.py --pruefen` zeigt, ob diese Datei noch zum Skript passt.

## Ergebnis

<!-- auswertung:anfang -->
Eingeordnet sind **100 Einheiten**: 7 Übernahmen (Ü), die nicht zählen, und 11 Handlungen, bei denen schon unklar ist, ob sie Gegenprüfungen sind.

| Auswertung nach §6 | D | N sicher | N möglich | Anteil N | Urteil |
|---|---:|---:|---:|---|---|
| ohne die Handlungen mit unklarer Zugehörigkeit | 82 | 24 | 32 | 29,3 % bis 39,0 % | DAGEGEN |
| mit ihnen | 93 | 28 | 36 | 30,1 % bis 38,7 % | DAGEGEN |

**Urteil über Teil (a) von H-003: DAGEGEN.** Beide Auswertungen stimmen überein.

| Art | Einheiten | davon mit dokumentierter Zeit |
|---|---:|---:|
| N | 28 | 0 |
| B | 26 | 0 |
| Q | 31 | 0 |
| B\|N | 3 | 0 |
| N\|Q | 1 | 0 |
| Q\|N | 4 | 0 |
| Ü | 7 | 0 |

| Prüfer | D | N sicher | N möglich | Anteil N | Anteil N mit unklarer Zugehörigkeit |
|---|---:|---:|---:|---|---|
| ki:claude | 30 | 13 | 13 | 43,3 % | 45,5 % |
| ki:gpt | 35 | 11 | 15 | 31,4 % bis 42,9 % | 31,0 % bis 40,5 % |
| ki:perplexity | 16 | 0 | 4 | 0,0 % bis 25,0 % | 0,0 % bis 23,5 % |
| mensch:waschtl904 | 1 | 0 | 0 | 0,0 % | 0,0 % |
<!-- auswertung:ende -->

**Einordnung** [E1 · NEU-HIER · P0 · unter der Einordnung von ki:claude, Stichprobe offen]

- Teil (a) von H-003 hält dieser Zählung nicht stand. Nachrechnen, Nachlesen an der Quelle und Prüfen mitgelieferter Belege kommen jeweils in knapp einem Drittel der Gegenprüfungen vor; den Rest bilden Einheiten unklarer Art. Belege waren vor allem Hashes, Stände, Siegel und Commits sowie Programme und Beweise, die durchgesehen wurden.
- Damit ist auch der Satz in der ersten Fassung von F02 widerlegt, die Agenten prüften sich „bisher meist durch Nachrechnen“ (Logbuch Nr. 43, FAHRT.md im Stand 60dc0e7). Nach §4 der Festlegung war schon das Nachrechnen der Hashes durch ki:gpt eine Belegprüfung, weil das Prüfziel „unverändert?“ lautete.
- Zu keiner der Einheiten ist eine Laufzeit dokumentiert. Alle Zeiten im Bestand gehören zu gemessenen Rechnungen wie O-009 und O-011 oder zu fremden Systemen. Aus dem Bestand lässt sich daher nicht sagen, welche Art von Gegenprüfung den meisten Aufwand verursacht hat.

**Empfindlichkeit.** Die Feinheit der Einheiten wirkt auf den Anteil, entscheidet aber nichts:

<!-- grob:anfang -->
Grob gezählt – eine Einheit je Logbucheintrag, Prüfer und Art, ohne unklare Zugehörigkeit – ergäben sich D = 36, N sicher = 13, N möglich = 17, also 36,1 % bis 47,2 %.
<!-- grob:ende -->

## Was das für F02 heißt

- **Teil (b) betrifft nur die nachgerechneten Einheiten.** Nur dort kann ein mitgelieferter Beleg eine Rechnung ersetzen. Kandidaten für Etappe 3 sind wiederkehrende Rechnungen mit Programm, etwa die Prüfung von Schranken wie in `zwei_koordinaten.py` oder `mertens_schranken.py` und die Gegenprobe der Programme von Etappe 2 in F01.
- **Belege werden schon oft geprüft.** Logbuch, Siegel, Manifest und Commits sind bereits Belege im Sinn von F02. Ob ihre Prüfung billiger ist als ein Nachrechnen bei gleicher Sicherheit, ist eine eigene Frage.
- **Etappe 3 braucht Zeitangaben.** Jede Gegenprüfung sollte ab jetzt ihre Laufzeit mit Einheit und Messgrenze nennen. Sonst bleibt Teil (b) auch dann unentscheidbar, wenn ein Versuch gelingt.

## Wie gezählt wurde

- **Reihenfolge.** Die Einheiten stehen in der Reihenfolge des Logbucheintrags, der das Ergebnis festhält, innerhalb eines Eintrags in der Reihenfolge der Dokumente. Übernahmen (Ü) und Handlungen mit unklarer Zugehörigkeit tragen eigene Nummern.
- **Einheiten.** Getrennt erkennbare Prüfziele zählen getrennt (§3). Erreicht derselbe Prüfer dasselbe Ziel auf zwei Wegen, etwa mit Herleitung und Programm, sind es zwei Einheiten. Folgeberichte sind zusammengeführt: Nr. 13 mit den Quellenprüfungen aus Nr. 10, Nr. 39 mit der Durchsicht der Programme in Nr. 41.
- **Beweise.** Wer einen gelieferten Beweis nachvollzieht oder darin einen Fehler findet und ihn ausbessert, prüft einen Beleg: B. Eine eigene Herleitung auf anderem Weg ist N. Eine eigene Fassung im Kern desselben Gedankens, geschrieben nach dem Lesen des gelieferten Beweises, ist B|N.
- **Zahlen und Gegenbeispiele.** Wer eine behauptete Zahl, eine Zerlegung oder ein Gegenbeispiel nachrechnet, beantwortet „welcher Wert?“: N.
- **Stände, Ketten, Siegel, Commits und automatische Prüfung.** Prüfziel ist „unverändert?“ oder „bestanden?“: B (§§2 und 4).
- **Quellen.** Bei Q nennt die Sicherheitsangabe S3 den gelesenen Umfang. Eine bibliografische Prüfung bestätigt nur die Zuordnung, ein gelesener Satz noch nicht seinen Beweis.
- **Urheber** ist, wer die Aussage im Bestand zuerst gemacht hat. Hat ein anderer sie übernommen, wie 2^61 − 1 im Prüfplan, bleibt die Zugehörigkeit unklar.
- **Aufwand.** „unbekannt“ heißt: nicht dokumentiert, nicht null (§7).
- **Kürzel.** C = ki:claude, G = ki:gpt, P = ki:perplexity, M = mensch:waschtl904. „F01-FAHRT @84b25f6“ ist [FAHRT.md von F01](../F01-primzahl-abkuerzungen/FAHRT.md) im genannten Commit, entsprechend „F02-FAHRT“ für [FAHRT.md von F02](FAHRT.md). „Gegenprüfung O-003/O-004“ und „Gegenprüfung O-007“ sind die [erste](../F01-primzahl-abkuerzungen/F01-Gegenpruefung-O003-O004.md) und die [zweite Gegenprüfung](../F01-primzahl-abkuerzungen/F01-Gegenpruefung-O007.md) von ki:gpt, „KÜSTENKARTE-GPT“ ist [diese Ergänzung](KUESTENKARTE-GPT.md).

## Nicht gezählt

- **Eigene Prüfungen** (§2): die Programme von ki:claude zu O-001 bis O-004 und O-007 (Nr. 5, 6, 14, 15, 28), eigene Korrekturen (Nr. 47, 48) und die Erkundungen O-009 und O-011 (Nr. 45, 52); die Builds und Tests von ki:gpt zu den eigenen Programmen (Nr. 32, 33), soweit sie keine Aussage von ki:claude prüfen.
- **Neue Aussagen ohne fremdes Prüfziel**: O-007 (Nr. 27), O-008 (Nr. 30), die Ergänzungen zu Schärfe und 2^38 in Nr. 38, O-010 (Nr. 46), die Hypothesen H-001 bis H-003, neu gefundene Quellen und Patente wie Pritchard, die Metadaten von UCI, PCG-MAS, TVCACHE, VIPR, Necula und Enge sowie die Umstellung des Kostenmodells in KÜSTENKARTE-GPT §6.
- **Aussagen Dritter als Prüfziel** (§2): das Modell von ki:gpt zu den Zahlen von TVCACHE (Nr. 58).
- **Grenzen ohne Kontrolle**: Nr. 40; die Bytegleichheit war damals nicht erreichbar.
- **Nur im Chat** (§1), zum Beispiel die Frage des Mentors, ob wirklich alle 20 Repos gelesen sind, die erste Einschätzung von ki:gpt als Anhang und eine Probedivision der Liste D durch ki:claude.

## Stichprobe für ki:gpt

Nach §8 prüft ki:gpt diese Einheiten. Für jede genügt Zustimmung oder eine abweichende Einordnung mit Begründung. Abweichende Einheiten werden mit beiden Einordnungen als unklar geführt, dann wird §6 erneut angewandt.

<!-- stichprobe:anfang -->
Durch 3 teilbar (33): 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45, 48, 51, 54, 57, 60, 63, 66, 69, 72, 75, 78, 81, 84, 87, 90, 93, 96, 99.

Zusätzlich unklar (16): 1, 16, 17, 20, 28, 38, 43, 44, 47, 49, 82, 83, 85, 94, 97, 100.

Zusammen 49 von 100 Einheiten.
<!-- stichprobe:ende -->

## Grenzen

- **Befangenheit.** ki:claude hat 45 der 59 Einträge geschrieben, ein gutes Drittel der Einheiten selbst ausgeführt und kennt sie. Die Einordnung ist nicht blind (§8).
- **Feinheit.** Wie fein ein Prüfziel geschnitten wird, verändert den Anteil. Die Regeln oben sind vor der Auswertung angewandt, aber erst während der Einordnung ausformuliert worden. Eine erste Fassung mit 72 Einheiten, geschrieben vor dem vollständigen Lesen der verwiesenen Dateien, wurde ohne Auswertung verworfen.
- **Reihenfolge.** Die Auswahlregel der Stichprobe stand in der Festlegung; die Reihenfolge und damit die gezogenen Nummern hat ki:claude nach der oben genannten Regel bestimmt.
- **Nur Dokumentiertes.** Was nur im Chat geschah, fehlt. Umgekehrt zählt eine kurze Notiz wie „Hinweis ki:perplexity“ als Gegenprüfung, auch wenn ihr Weg offen bleibt.
- **Q und B sagen nichts über die Mathematik.** Eine gelesene Quelle bestätigt eine Wiedergabe, ein passender Hash die Unverändertheit einer Datei.

## Einheiten

<!-- tabelle:anfang -->
| lfd | Nr. | Prüfer | Urheber | Prüfziel | Kontrollweg | Art | Sicherheit | Abhängigkeit | Zugehörigkeit | Aufwand | Anmerkung |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9 | C | – | Sichtbarkeit der Repos Odysseus (öffentlich) und Odysseus-Korpus-privat (privat) | GitHub-API abgefragt | Q | S3: beide Repos | – | unklar | unbekannt | Der Bestand nennt nicht, wessen Angabe geprüft wurde. |
| 2 | 10 | C | P | Stand Nr. 9 · 9121043adede in der Übergabe | Abgleich mit dem Repo | B | S3: Nummer und Hash-Anfang | – | sicher | unbekannt | – |
| 3 | 10 | C | G | Stand Nr. 9 · 9121043adede in der Übergabe | Abgleich mit dem Repo | B | S3: Nummer und Hash-Anfang | – | sicher | unbekannt | – |
| 4 | 10, 13 | P | C | Restklassensysteme in der Forschung zu Beschleunigern für neuronale Netze (F01-FAHRT @84b25f6) | arXiv:2306.09481, Auszug; Folgebericht Nr. 13: Moduln nicht notwendig prim | Q | S3: Auszug | – | sicher | unbekannt | – |
| 5 | 10 | G | C | Schwächen des Restklassensystems: Vergleichen, Teilen, Vorzeichen, Überlauf (F01-FAHRT @84b25f6) | Garner (1959), Auszug | Q | S3: Auszug | – | sicher | unbekannt | – |
| 6 | 10 | P | C | Freivalds (1977): A · B = C mit Zufallsvektoren in O(n²) prüfbar (F01-FAHRT @84b25f6) | bibliografischer Datensatz | Q | S3: nur die Zuordnung | – | sicher | unbekannt | – |
| 7 | 10, 13 | G | C | Freivalds (1977): A · B = C mit Zufallsvektoren in O(n²) prüfbar (F01-FAHRT @84b25f6) | Freivalds (1979), §3, Satz 3, Auszug; Folgebericht Nr. 13: ohne Primzahlmodul | Q | S3: Auszug einer anderen als der zitierten Arbeit | – | sicher | unbekannt | – |
| 8 | 10 | P | C | Schwartz–Zippel: Schranke d/\|S\| (F01-FAHRT @84b25f6) | Schwartz bibliografisch, Zippel im Auszug | Q | S3: Auszug | – | sicher | unbekannt | – |
| 9 | 10 | G | C | Schwartz–Zippel: Schranke d/\|S\| (F01-FAHRT @84b25f6) | Schwartz, Lemma 1 und Korollar 1; Zippel, Satz 1; Auszüge | Q | S3: Auszug | – | sicher | unbekannt | – |
| 10 | 10 | P | C | Karp und Rabin (1987): Fingerabdrücke modulo einer Primzahl (F01-FAHRT @84b25f6) | Zusammenfassung | Q | S3: Zusammenfassung | – | sicher | unbekannt | – |
| 11 | 10 | G | C | Karp und Rabin (1987): Fingerabdrücke modulo einer Primzahl (F01-FAHRT @84b25f6) | Auszug | Q | S3: Auszug | – | sicher | unbekannt | – |
| 12 | 10 | P | C | Huang und Abraham (1984): Prüfsummen für Matrixrechnungen (F01-FAHRT @84b25f6) | Zusammenfassung | Q | S3: Zusammenfassung | – | sicher | unbekannt | – |
| 13 | 10, 13 | G | C | Huang und Abraham (1984): Prüfsummen für Matrixrechnungen (F01-FAHRT @84b25f6) | Satz 4.1, Auszug; Folgebericht Nr. 13: ohne Primzahlen | Q | S3: Auszug | – | sicher | unbekannt | – |
| 14 | 10, 12 | P | C | O-002b, Satz von Mertens aus dem Gedächtnis (Nr. 7) | Mertens (1874), bibliografischer Datensatz | Q | S3: nur die Zuordnung | – | sicher | unbekannt | – |
| 15 | 10, 12 | G | C | O-002b, Satz von Mertens aus dem Gedächtnis (Nr. 7) | Rosser und Schoenfeld (1962), Satz 8, Auszug | Q | S3: Auszug | – | sicher | unbekannt | – |
| 16 | 10 | G | P | Patent WO2013176852A1: Restklassen-Recheneinheit | Auszüge aus Beschreibung und Ansprüchen | Q | S3: Auszüge | Fund baute teilweise auf ki:perplexity auf (Regel 6) | unklar | unbekannt | Eigenes Lesen ist dokumentiert, eine Prüfung der Angaben von ki:perplexity nicht. |
| 17 | 10 | G | P | Patent US12242894B2: Aktivierungsfunktionen in Restklassendarstellung | Auszüge | Q | S3: Auszüge | Fund baute teilweise auf ki:perplexity auf (Regel 6) | unklar | unbekannt | Eigenes Lesen ist dokumentiert, eine Prüfung der Angaben von ki:perplexity nicht. |
| 18 | 10 | G | P | Patent US20240168841A1, Abruf bei ki:perplexity gescheitert | von ki:gpt geöffnet | Q | S3: unvollständig gelesen | Fund baute teilweise auf ki:perplexity auf (Regel 6) | unklar | unbekannt | Eigenes Lesen ist dokumentiert, eine Prüfung der Angaben von ki:perplexity nicht. |
| 19 | 10 | C | P, G | Lesestände, DOIs und Patentfunde aus beiden Übergaben, eingetragen in die Küstenkarte zu F01 | ohne eigene Kontrolle übernommen | Ü | – | – | sicher | unbekannt | – |
| 20 | 11 | G | C | „höchstens etwa das 5,5-Fache“ (Chat, festgehalten in Nr. 11) | Hinweis: größere Räder sparen mehr, der Faktor wächst logarithmisch | N\|Q | offen: Weg nicht dokumentiert | – | sicher | unbekannt | Ob Quelle oder eigene Überlegung, lässt sich aus dem Bestand nicht bestimmen. |
| 21 | 12 | C | G | Wiedergabe von Rosser und Schoenfeld: 1 ± 1/(2 ln² x) für x ≥ 286 | mertens_schranken.py | N | S3: 286 ≤ x ≤ 10^7 | – | sicher | unbekannt | – |
| 22 | 20 | G | C | Logbuch Nr. 1–17, Stand 0b17a9d9b493 | alle 17 Hashes neu berechnet und verglichen (Gegenprüfung O-003/O-004, §1) | B | S3: Nr. 1–17 | – | sicher | unbekannt | Prüfziel „unverändert?“, daher B (Festlegung §4). |
| 23 | 20 | P | C | Stand Nr. 17 in der Übergabe | ohne Abgleich übernommen | Ü | – | – | sicher | unbekannt | – |
| 24 | 20 | C | G | Commit f3cdbdb enthält nur Gegenprüfung und Prüfplan, keine private Festlegung | Commit eingesehen | B | S3: ein Commit | – | sicher | unbekannt | – |
| 25 | 20 | C | G | Prüfung auf GitHub zu f3cdbdb | Ergebnis gelesen | B | S3: ein Lauf | – | sicher | unbekannt | – |
| 26 | 20 | C | G | Seiten, Sätze und DOIs aus der Gegenprüfung, eingetragen in die Küstenkarte zu F01 | ohne eigene Kontrolle übernommen | Ü | – | – | sicher | unbekannt | – |
| 27 | 20, 22 | G | C | modul_vergleich.py als Beleg für O-003 und O-004 (Nr. 14, 15) | Durchsicht: nur feste Moduln, keine Zufallsauswahl aus Primzahlen (Gegenprüfung O-003/O-004, §5) | B | S3: ein Programm | – | sicher | unbekannt | – |
| 28 | 21 | G | C | O-003, Beispiele 2^(k−1)·x(x+1) mod 2^k und 5(x³−x) mod 15 (Nr. 14) | eigene Begründung (Gegenprüfung O-003/O-004, §2): modulo 2^k wie im Beweis von ki:claude, modulo 15 anders | B\|N | S4: k ≥ 2 | – | sicher | unbekannt | Teils derselbe Weg wie im gelieferten Beweis. |
| 29 | 21 | G | C | O-003: „braucht einen Körper“ (Nr. 14) | eigenes Gegenbeispiel ax für m = ab und Beweis der Kennzeichnung (Gegenprüfung O-003/O-004, §2) | N | S4: m ≥ 2, Polynome über ℤ/m | – | sicher | unbekannt | – |
| 30 | 21 | C | G | Gegenbeispiel ax mit genau a Nullstellen für m = ab (Gegenprüfung O-003/O-004, §2) | nachgerechnet | N | S3: alle zusammengesetzten m ≤ 400 | – | sicher | unbekannt | – |
| 31 | 22 | G | C | O-004: modulo 2^k bleiben Vielfache von 2^k unsichtbar, jede ungerade Zahl erkennt jedes Einzelbit (Nr. 15) | eigene Kennzeichnung: alle Einzelbits genau dann, wenn m einen ungeraden Teiler > 1 hat (Gegenprüfung O-003/O-004, §3) | N | S4 | – | sicher | unbekannt | – |
| 32 | 22 | G | C | O-004: Schranke log\|e\| / (N · log P) und ihr Kurzbeweis (Nr. 15) | Kurzbeweis durchgesehen, Randfall e = ±1 gefunden und auf demselben Weg berichtigt (Gegenprüfung O-003/O-004, §3) | B | S4: unabhängige Gleichverteilung | – | sicher | unbekannt | Ein gelieferter Beweis wurde geprüft und ausgebessert. |
| 33 | 22 | G | C | „Die zufällige Wahl aus vielen Primzahlen erkennt jeden festen Fehler mit beweisbarer Wahrscheinlichkeit“ (F01-FAHRT @f76b8c7; Chat) | Gegenbeispiel {3, 5} mit e = 15 (Gegenprüfung O-003/O-004, §3) | N | S4 | – | sicher | unbekannt | – |
| 34 | 22 | G | C | „Primzahlspezifisch sind genau zwei Dinge“ (F01-FAHRT @f76b8c7) | Verallgemeinerung auf paarweise teilerfremde Moduln (Gegenprüfung O-003/O-004, §3) | N | S4 | – | sicher | unbekannt | – |
| 35 | 23 | C | G | O-006: Schranke gilt für paarweise teilerfremde Moduln (Gegenprüfung O-003/O-004, §3) | modul_vergleich.py | N | S3: {4, 9, 25, 49, 121}, e ≤ 200 000 | – | sicher | unbekannt | – |
| 36 | 24 | G | C | Nr. 12: „für x ≥ 286 die Schranken 1 ± …“ | Rosser und Schoenfeld, S. 70, (3.28)–(3.29): untere Schranke schon für x > 1 (Gegenprüfung O-003/O-004, §5) | Q | S3: Auszug | – | sicher | unbekannt | – |
| 37 | 24 | G | C | Nr. 12: „unterhalb von 286 ist die obere Schranke verletzt“ | Stetigkeitsargument (Gegenprüfung O-003/O-004, §5) | N | S4 | – | sicher | unbekannt | – |
| 38 | 24 | C | G | „unter 286 nicht überall verletzt“ (Gegenprüfung O-003/O-004, §5) | mertens_schranken.py: Verletzungen an den linken Rändern von 29 Intervallen | N | S3: x < 286 | – | unklar | unbekannt | Der Eintrag präzisiert zugleich die eigene Aussage aus Nr. 12. |
| 39 | 25 | C | G | O-005, Kernschritt (Prüfplan §4, Gegenprüfung O-003/O-004, §4) | pruefschranke_klein.py, verkleinert und erschöpfend | N | S3: verkleinerter Bereich | – | sicher | unbekannt | – |
| 40 | 26 | G | C | Entwurf für Etappe 2: „Ohne strukturierte Fehler gewinnt E zwangsläufig“ (F01-FAHRT @f76b8c7) | eigene Herleitung einer gemeinsamen Schranke für alle Zufallsvarianten mit Bereichskontrolle (Gegenprüfung O-003/O-004, §4) | N | S4: Voraussetzungen von §4 | – | sicher | unbekannt | – |
| 41 | 26 | G | C | Entwurf für Etappe 2: F „erkennt Vielfache von 2^k ohne Division“ (F01-FAHRT @f76b8c7) | Gegenbeispiel m · 2^k (Gegenprüfung O-003/O-004, §3) | N | S4 | – | sicher | unbekannt | – |
| 42 | 26 | C | G | 2^61 − 5 ist zusammengesetzt (Prüfplan, Variante G) | Zerlegung 3 · 643 · 1195356666259043 berechnet | N | S3: eine Zahl | – | sicher | unbekannt | – |
| 43 | 26 | C | G | 2^61 − 1 ist prim (Prüfplan, Variante F) | nachgerechnet | N | S3: eine Zahl | – | unklar | unbekannt | Die Aussage stammt ursprünglich aus dem Entwurf von ki:claude. |
| 44 | 29 | G | C | O-007: höchstens ein Treffer für alle a und c genau dann, wenn m/ggT(a, m) ≥ 2^40 (Nr. 28) | eigene Zählung in Blöcken der Länge h (Gegenprüfung O-007) | B\|N | S4: Kernschritt von O-005 | – | sicher | unbekannt | Im Kern derselbe Gedanke wie im gelieferten Beweis; ob eigener Weg, ist nicht bestimmbar. |
| 45 | 29, 32 | G | C | O-007: höchstens ein Treffer für alle a und c genau dann, wenn m/ggT(a, m) ≥ 2^40 (Nr. 28) | test_o007_o008.py, erschöpfend | N | S3: B ≤ 17, m ≤ 40, a ≤ 20 | – | sicher | unbekannt | – |
| 46 | 29, 32 | G | C | O-007: 1099511627791 ist eine Primzahl über 2^40, 1048583 die kleinste über 2^20, 1048583² = 1099526307889 (Nr. 27, 28; F01-FAHRT @7071e6e) | test_o007_o008.py: Probedivision bis zur jeweils nächsten Primzahl über 2^40 bzw. 2^20 | N | S3: zwei Zahlen und ihre Lücken | – | sicher | unbekannt | – |
| 47 | 29 | G | C | O-007: Zweierpotenzen brauchen 2^59; bei 2^41 und a = 2^19 gibt es 2^18 Lösungen (Nr. 27, 28) | eigene Herleitung der Schwelle k ≥ 40 + ⌊log₂ n⌋ (Gegenprüfung O-007) | B\|N | S4 | – | sicher | unbekannt | Im Kern derselbe Gedanke wie im gelieferten Beweis; ob eigener Weg, ist nicht bestimmbar. |
| 48 | 29, 32 | G | C | O-007: Zweierpotenzen brauchen 2^59; bei 2^41 und a = 2^19 gibt es 2^18 Lösungen (Nr. 27, 28) | test_o007_o008.py | N | S3: k ∈ {38, 39, 41, 58, 59} | – | sicher | unbekannt | – |
| 49 | 32 | G | C | 2^61 − 1 ist prim (Entwurf von ki:claude, im Prüfplan als F übernommen) | Probedivision aller 829 Kandidaten bis 2^61 − 1 (primliste.py, pruefe_primliste.cpp) | N | S3: das Intervall | – | unklar | unbekannt | Im Prüfplan ist es zugleich eine eigene Aussage von ki:gpt. |
| 50 | 37 | P | C | Stand Nr. 28 · 6bd35c3c202a in der Übergabe | Dokumentabgleich mit dem letzten Eintrag, Kette nicht nachgerechnet | B | S3: Nummer und Hash-Anfang | – | sicher | unbekannt | – |
| 51 | 37 | C | G | Stand Nr. 36 · 473b07112a2b in der Übergabe | Abgleich mit dem Repo | B | S3: Nummer und Hash-Anfang | – | sicher | unbekannt | – |
| 52 | 37 | C | G | Kette bis Nr. 36, darin Nr. 29–36 von ki:gpt | logbuch.py pruefen | B | S3: Nr. 1–36 | – | sicher | unbekannt | – |
| 53 | 37 | C | G | Siegel S001 (Nr. 36) | siegel.py pruefen | B | S3: ein Siegel | – | sicher | unbekannt | – |
| 54 | 37 | C | G | nur öffentliche Teile veröffentlicht (Nr. 31) | Dateiliste durchsucht | B | S3: Stand 211d917 | – | sicher | unbekannt | – |
| 55 | 37 | C | G | SHA-256 von e2/manifest.json (Nr. 35) | Hash verglichen | B | S3: eine Datei | – | sicher | unbekannt | Prüfziel „unverändert?“. |
| 56 | 37 | C | G | Quellprüfsummen im Manifest (Nr. 35) | mit den Git-Blobs von 03de0c9 verglichen | B | S3: alle Quellen des Manifests | – | sicher | unbekannt | – |
| 57 | 37 | C | G | Prüfplan F01-E2/1.0 unverändert (Nr. 35) | git diff seit f3cdbdb | B | S3: eine Datei | – | sicher | unbekannt | – |
| 58 | 37 | C | G | Prüfung auf GitHub zu den Commits von ki:gpt | Ergebnis gelesen | B | S3: der gelesene Lauf | – | sicher | unbekannt | – |
| 59 | 38 | C | G | O-008: Schranke 2^−80 und ihr Beweis (Nr. 30, Gegenprüfung O-007) | Beweis nachvollzogen | B | S4: Voraussetzungen von O-008 | – | sicher | unbekannt | Ein gelieferter Beweis wurde geprüft, nicht neu hergestellt. |
| 60 | 38 | C | G | O-008: Schranke 2^−80 (Nr. 30) | zwei_koordinaten.py: alle symmetrischen 4×4- und 3×3-Fehler mit Nulldiagonale, exakt und modulo 2 bis 16; volle Größe über die Formel | N | S3: die kleinen Fälle; volle Größe über ⌈B/h⌉ | – | sicher | unbekannt | – |
| 61 | 38 | C | G | O-008, Gegenfall: ohne Symmetrie oder exakte Diagonale bis 1/B (Gegenprüfung O-007) | zwei_koordinaten.py | N | S3: die kleinen Fälle | – | sicher | unbekannt | – |
| 62 | 38 | C | G | O-008: 2^39 ist die kleinste ausreichende Zweierpotenz, 2^38 nicht (Nr. 30) | zwei_koordinaten.py | N | S3: die geprüften Zweierpotenzen | – | sicher | unbekannt | – |
| 63 | 39, 41 | C | G | Programme A–G setzen Prüfplan 1.0 um (Nr. 31, 35) | neun Dateien gelesen und mit §§2–7 abgeglichen; Befunde in Nr. 39 | B | S2: keine Abweichung gefunden; Windows-Build nicht geprüft | – | sicher | unbekannt | – |
| 64 | 41 | C | G | synthetische Kontrollen bestanden (Nr. 33) | alle Tests von ki:gpt unter Linux mit g++ 13 erneut ausgeführt | N | S3: die Testfälle | abhängig: Programme des Urhebers | sicher | unbekannt | – |
| 65 | 41 | C | G | Referenztabelle und Artikelcodes aus referenz.py | e2_gegenprobe.py: unabhängige Rechnung | N | S1: 30 zufällig erzeugte Mappen, keine Schranke | – | sicher | unbekannt | – |
| 66 | 41 | C | G | Fälle K1–K3 nach Prüfplan | e2_gegenprobe.py: Brute-Force-Auslegung | N | S1: 30 zufällig erzeugte Mappen, keine Schranke | – | sicher | unbekannt | – |
| 67 | 41 | C | G | Urteile der Verfahren A–G | e2_gegenprobe.py: 1680 Urteile gegen bekannte Sollwerte | N | S1: 30 zufällig erzeugte Mappen, keine Schranke | führt die Programme von ki:gpt aus; Sollwerte unabhängig | sicher | unbekannt | – |
| 68 | 41 | C | G | Liste D der 16 Primzahlen (Nr. 32, primliste.py) | mit sympy berechnet | N | S3: 16 Zahlen und ihre Lücken | – | sicher | unbekannt | – |
| 69 | 42 | M | G | Sollwert der SHA-256 von Online Retail.xlsx im Manifest (Nr. 34) | Get-FileHash am UCI-Original auf F01-Windows-01 | B | S3: eine Datei | Anleitung von ki:claude | sicher | unbekannt | Prüfziel „gleich?“, daher B. |
| 70 | 42 | C | M | Ausgabe „STIMMT“ | übernommen, ohne Download und Rechner selbst zu sehen | Ü | – | – | sicher | unbekannt | – |
| 71 | 49 | C | P | Stand Nr. 48 · a69b61193365 in der Übergabe | Abgleich mit dem Repo | B | S3: Nummer und Hash-Anfang | – | sicher | unbekannt | – |
| 72 | 49 | P | C | Stand Nr. 48 in der Übergabe von ki:claude | gemeldet, ohne den Endeintrag zu sehen | Ü | – | – | sicher | unbekannt | – |
| 73 | 49 | P | C | „Zertifizierende Algorithmen liefern mit jedem Ergebnis einen Beleg …“ (F02-FAHRT @60dc0e7) | McConnell u. a., Alkassar u. a., Auszüge | Q | S3: Auszüge | – | sicher | unbekannt | – |
| 74 | 49 | P | C | „Primzahlbeweise haben kurze, schnell prüfbare Zertifikate (Pratt 1975, ECPP)“ (F02-FAHRT @60dc0e7) | PARI/GP-Dokumentation zu primecert und primecertisvalid, Auszug | Q | S3: Auszug | – | sicher | unbekannt | – |
| 75 | 49 | P | C | Primkörper wie Mersenne31, BabyBear, Goldilocks (Plonky3), binäre Körper (Binius) (F02-FAHRT @60dc0e7) | Plonky3-Seite und Erklärung von LambdaClass, Auszüge | Q | S3: Auszüge | – | sicher | unbekannt | – |
| 76 | 49 | P | C | „Das Erzeugen solcher Belege kostet bisher ein Vielfaches der Rechnung selbst“ (F02-FAHRT @60dc0e7) | Pinocchio, Auszug | Q | S3: Auszug | – | sicher | unbekannt | – |
| 77 | 49 | P | C | Prüfungen nach Freivalds in KI-Modellen, etwa Slalom (F02-FAHRT @60dc0e7) | Slalom, Auszug | Q | S3: Auszug | – | sicher | unbekannt | – |
| 78 | 49 | P | C | „Zwischenspeichern von Ergebnissen ist Alltag …“ (F02-FAHRT @60dc0e7) | Bazel-Dokumentation, Auszug | Q | S3: Auszug | – | unklar | unbekannt | Als neue Quelle zur exakten Wiederverwendung eingetragen, nicht als Prüfung dieser Aussage. |
| 79 | 49 | C | P | übrige Quellenangaben der ersten Runde zu F02, eingetragen in deren Küstenkarte | ohne eigene Kontrolle übernommen, außer Nr. 50 | Ü | – | – | sicher | unbekannt | – |
| 80 | 50 | C | P | Agentic Plan Caching: 50,31 %, 27,28 % und 96,61 % | Zusammenfassung von arXiv 2506.14852 | Q | S3: Zusammenfassung | – | sicher | unbekannt | – |
| 81 | 50 | C | P | Asteria: Ähnlichkeitssuche und Urteil eines LLM, kein Zertifikat | Zusammenfassungen von arXiv 2509.17360 v1 und v2 | Q | S3: Zusammenfassungen | – | sicher | unbekannt | – |
| 82 | 51 | P | C | „Wer sein eigenes Ergebnis prüft, zahlt drauf“ (F02-FAHRT @60dc0e7) | Hinweis | Q\|N | offen: Weg nicht dokumentiert | – | sicher | unbekannt | Ob Quelle oder eigene Überlegung, lässt sich aus dem Bestand nicht bestimmen. |
| 83 | 51 | P | C | Leitregel: „… wenn dieselbe Frage oft genug wiederkommt“ (F02-FAHRT @60dc0e7) | Hinweis | Q\|N | offen: Weg nicht dokumentiert | – | sicher | unbekannt | Ob Quelle oder eigene Überlegung, lässt sich aus dem Bestand nicht bestimmen. |
| 84 | 51 | P | C | „Das Erzeugen solcher Belege kostet bisher ein Vielfaches“ als allgemeine Aussage (F02-FAHRT @60dc0e7) | Hinweis zu zertifizierenden Algorithmen | Q\|N | offen: Weg nicht dokumentiert | – | sicher | unbekannt | Ob Quelle oder eigene Überlegung, lässt sich aus dem Bestand nicht bestimmen. |
| 85 | 51 | P | C | „Hier wirkt … O-003“ neben binären Körpern (F02-FAHRT @60dc0e7) | Hinweis: binäre Erweiterungskörper sind keine Restklassenringe modulo 2^k | Q\|N | offen: Weg nicht dokumentiert | – | sicher | unbekannt | Ob Quelle oder eigene Überlegung, lässt sich aus dem Bestand nicht bestimmen. |
| 86 | 51 | C | P | Kostenmodell G + S + N·(V + L) < N·R | übernommen | Ü | – | – | sicher | unbekannt | Modellvorschlag, keine Tatsachenaussage. |
| 87 | 54 | G | C | Stand Nr. 48 · a69b61193365 in der Übergabe | Abgleich mit dem Repo | B | S3: Nummer und Hash-Anfang | – | sicher | unbekannt | – |
| 88 | 54 | G | C | Kette bis Nr. 48 | Projektwerkzeug | B | S3: Nr. 1–48 | – | sicher | unbekannt | – |
| 89 | 54 | G | C | Kette bis Nr. 53 (Commit 8ab0d1e) | Projektwerkzeug | B | S3: Nr. 1–53 | – | sicher | unbekannt | – |
| 90 | 56 | G | P | Agentic Plan Caching: 50,31 % Kostensenkung und 96,61 % der Vergleichsleistung | Original, §4.2 (KÜSTENKARTE-GPT, §2.3) | Q | S3: Auszug | – | sicher | unbekannt | – |
| 91 | 56 | G | P | Wartezeit an einem Kleinversuch mit FinanceBench erläutert | Original, §4.3 und Tabelle 3 (KÜSTENKARTE-GPT, §2.3) | Q | S3: Auszug | – | sicher | unbekannt | – |
| 92 | 56 | G | C | Nr. 50: „27,28 % weniger Wartezeit im Mittel“ | aus Tabelle 3 nachgerechnet: −27,28 % gegen die auf Genauigkeit, +41,80 % gegen die auf Kosten optimierte Variante (KÜSTENKARTE-GPT, §2.3) | N | S3: zwei Quotienten | – | sicher | unbekannt | – |
| 93 | 57 | G | C | „Primzahlbeweise haben kurze, schnell prüfbare Zertifikate (Pratt 1975, ECPP)“ (F02-FAHRT @60dc0e7) | Pratt (1975), Abstract (KÜSTENKARTE-GPT, §3.3) | Q | S3: Abstract | – | sicher | unbekannt | – |
| 94 | 57 | G | C | O-009: primecert erzeugt, primecertisvalid prüft ein ECPP-Zertifikat | PARI/GP-Handbuch 2.17.1, §§3.8.72 und 3.8.77–79 (KÜSTENKARTE-GPT, §3.3) | Q | S3: Auszug einer anderen Version als 2.19.1 | – | unklar | unbekannt | Als Hintergrund zu O-009 gelesen, nicht ausdrücklich als Prüfung einer Aussage. |
| 95 | 57 | G | C | „Das Erzeugen solcher Belege kostet bisher ein Vielfaches der Rechnung selbst“ (F02-FAHRT @60dc0e7) | SafetyNets, zkCNN, FlashProve u. a., Auszüge (KÜSTENKARTE-GPT, §4) | Q | S3: Auszüge | – | sicher | unbekannt | – |
| 96 | 57 | G | C | Primkörper (Plonky3) und binäre Körper (Binius) in Beweissystemen (F02-FAHRT @60dc0e7) | READMEs von Plonky3 und Binius, Posen und Diamond, §6 (KÜSTENKARTE-GPT, §4) | Q | S3: Auszüge | – | sicher | unbekannt | – |
| 97 | 57 | G | C | Nr. 51: „Binäre Körper wie in Binius sind keine Restklassenringe modulo 2^k, O-003 sagt über sie nichts“ | elementare Herleitung aus der Körperdefinition (KÜSTENKARTE-GPT, §4) | N | S4 | – | unklar | unbekannt | Steht als eigene Aussage, nicht als Prüfung von Nr. 51 gekennzeichnet. |
| 98 | 58 | G | C | O-009 und O-011: je eine Primzahl mit 100, 200, 300 und 400 Stellen | Durchsicht von zertifikat_zeiten.py: nextprime legt die Stellenzahl nicht fest (KÜSTENKARTE-GPT, §3.3) | B | S3: ein Programm | – | sicher | unbekannt | – |
| 99 | 58 | G | C | O-011: ab 200 Stellen bekommt man den Beleg fast umsonst | Abgleich mit den gemeldeten Zeiten: je ein Fall und ein Lauf (KÜSTENKARTE-GPT, §3.3) | B | S3: drei Fälle | – | sicher | unbekannt | – |
| 100 | 59 | G | C | Entwurf der Festlegung für Etappe 2 (Nr. 53) | Durchsicht (KÜSTENKARTE-GPT, §7) | B | S2: Vorschläge, keine Fehlerschranke | – | unklar | unbekannt | Methodenvorschlag, keine Tatsachenaussage. |
<!-- tabelle:ende -->
