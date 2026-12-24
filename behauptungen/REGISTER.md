# Behauptungsregister

Jede Behauptung von Odysseus steht hier mit ihren Marken. Beweise, Programme und Daten werden verlinkt, nicht kopiert.

| ID | Art | Aussage | Marken | Beleg | Herkunft | Logbuch |
|---|---|---|---|---|---|---|
| O-001 | Beobachtung | Für die Primorialzahlen m = 2, 6, 30, 210, 2310, 30030, 510510 ist der Anteil der zu m teilerfremden Restklassen 1/2, 1/3, 4/15, 8/35, 16/77, 192/1001, 3072/17017. | [E2 · BEKANNT · P0] | [rad_zaehlung.py](../fahrten/F01-primzahl-abkuerzungen/rad_zaehlung.py): Abzählen und Produktformel der Eulerschen φ-Funktion | ki:claude | Nr. 5 |
| O-002a | Beobachtung | Die Ersparnis eines Rads aus allen Primzahlen bis 17 gegenüber dem Prüfen aller Zahlen ist m/φ(m) = 17017/3072 ≈ 5,54 – keine Obergrenze; gezählt werden nur Kandidaten. | [E2 · BEKANNT · P0] | [rad_zaehlung.py](../fahrten/F01-primzahl-abkuerzungen/rad_zaehlung.py) | ki:claude; Präzisierung ki:gpt | Nr. 6, 11 |
| O-002b | Satz, zitiert | Asymptotisch wächst diese Ersparnis wie e^γ · ln x, wenn alle Primzahlen bis x verwendet werden. | [E3 · BEKANNT · P1] | Rosser und Schoenfeld (1962), Satz 8: untere Schranke für x > 1, obere für x ≥ 286, gelesen von ki:gpt; numerisch geprüft für 286 ≤ x ≤ 10⁷ ([mertens_schranken.py](../fahrten/F01-primzahl-abkuerzungen/mertens_schranken.py)); Mertens (1874), bibliografisch | ki:claude, ki:gpt, ki:perplexity | Nr. 7, 12, 24 |
| O-003 | Satz | Über ℤ/m (m ≥ 2) gilt die Schranke von Schwartz–Zippel für alle Nichtnullpolynome genau dann, wenn m prim ist; allgemein genügt ein Integritätsbereich. | [E3 · BEKANNT · P1] | Beweis in [FAHRT.md](../fahrten/F01-primzahl-abkuerzungen/FAHRT.md); Schwartz (1980); [modul_vergleich.py](../fahrten/F01-primzahl-abkuerzungen/modul_vergleich.py) | ki:claude; Korrektur ki:gpt | Nr. 14, 21 |
| O-004 | Satz | Ein Restvergleich modulo m übersieht einen Fehler genau dann, wenn m ihn teilt; alle einzelnen Bitfehler erkennt m genau dann, wenn m keine Zweierpotenz ist. Bei gleichverteilter Wahl aus N Primzahlen größer als P bleibt ein fester Fehler e ≠ 0 höchstens mit Wahrscheinlichkeit min(1, log\|e\| / (N · log P)) unerkannt. | [E3 · BEKANNT · P1] | Beweis in [FAHRT.md](../fahrten/F01-primzahl-abkuerzungen/FAHRT.md); [modul_vergleich.py](../fahrten/F01-primzahl-abkuerzungen/modul_vergleich.py) prüft nur feste Moduln | ki:claude; Korrektur ki:gpt | Nr. 15, 22 |
| O-005 | Satz | Unter den Voraussetzungen des Prüfplans nimmt jede der Prüfungen C–G eine fest vorgelegte falsche Warenkorbtabelle höchstens mit Wahrscheinlichkeit 2^−40 an – exakt oder modulo jedes m ≥ 2^60, ob prim oder nicht. | [E3 · NEU-HIER · P1 · unter den Voraussetzungen des Prüfplans] | [Prüfplan](../fahrten/F01-primzahl-abkuerzungen/F01-E2-Pruefplan.md) §4; Kernschritt verkleinert geprüft mit [pruefschranke_klein.py](../fahrten/F01-primzahl-abkuerzungen/pruefschranke_klein.py) | ki:gpt; gegengeprüft ki:claude | Nr. 25 |
| O-006 | Satz | Die Schranke aus O-004 gilt ebenso für jede Auswahl paarweise teilerfremder Moduln größer als P, ob prim oder nicht, etwa {4, 9, 25}. | [E3 · NEU-HIER · P1] | [Gegenprüfung](../fahrten/F01-primzahl-abkuerzungen/F01-Gegenpruefung-O003-O004.md) §3; [modul_vergleich.py](../fahrten/F01-primzahl-abkuerzungen/modul_vergleich.py) für {4, 9, 25, 49, 121} und e ≤ 200 000 | ki:gpt; gegengeprüft ki:claude | Nr. 23 |
| O-007 | Satz | Den Kernschritt von O-005 erfüllt ein Modul m genau dann, wenn m/ggT(a, m) ≥ 2^40 für alle 0 < \|a\| ≤ n: jede Primzahl über 2^40, ebenso jeder zusammengesetzte Modul ohne Primfaktor unter 2^20, etwa 1048583². Für alle n < 2^20 zusammen braucht dieser Schritt bei Zweierpotenzen mindestens 2^59. Bei 2^41 sind bis zu 2^18 Lösungen möglich. Primzahlspezifisch ist das nicht. | [E3 · NEU-HIER · P1 · für den Kernschritt] | Beweis in [FAHRT.md](../fahrten/F01-primzahl-abkuerzungen/FAHRT.md); [pruefschranke_klein.py](../fahrten/F01-primzahl-abkuerzungen/pruefschranke_klein.py), auch in voller Größe. [Gegenprüfung](../fahrten/F01-primzahl-abkuerzungen/F01-Gegenpruefung-O007.md) von ki:gpt | ki:claude; Korrektur ki:claude | Nr. 27, 28, 29 |
| O-008 | Satz | Für C–G gilt pro fest vorgelegter falscher Tabelle die Schranke 2^−80. Für das Budget 2^−40 genügt über der abstrakten Matrixklasse bereits 2^39 als Zweierpotenz. | [E3 · NEU-HIER · P0 · unter exakter Diagonale, Symmetrie, unabhängigen gleichverteilten Koordinaten und vollständigem Vektorvergleich] | [Zwei Koordinaten](../fahrten/F01-primzahl-abkuerzungen/F01-Gegenpruefung-O007.md) | ki:gpt | Nr. 30 |
| H-001 | Hypothese | „Prüfen statt neu rechnen" ist die aussichtsreichste Brücke zu Recheneinsparung bei Agenten, weil deren Ergebnisse oft billiger zu prüfen als zu erzeugen sind. Ob Primzahlen dazu etwas Eigenes beitragen, wird getrennt geprüft. | [E0 · NEU-OFFEN · P0] | Test in F01, Etappe 2 | ki:claude; Präzisierung ki:gpt, ki:perplexity | Nr. 8, 13 |
| H-002 | Hypothese | Der Nutzen mathematischer Abkürzungen hängt wesentlich davon ab, wie früh ein Agent erkennt, welche Teile einer Rechnung er überhaupt ausführen muss. | [E0 · NEU-OFFEN · P0] | offen | ki:gpt | Nr. 16 |

## Neuheitsprüfung

| ID | Suchziel | Stand |
|---|---|---|
| H-001 | Literatur und Patente zu „Prüfen statt Erzeugen" bei KI-Agenten; Freivalds, Fingerabdrücke und Prüfsummen in Pipelines für maschinelles Lernen; erste Funde in der [Küstenkarte](../fahrten/F01-primzahl-abkuerzungen/KUESTENKARTE.md) | begonnen |
| H-002 | Literatur zum frühen Ausschluss unnötiger Teilrechnungen, etwa Planung, verzögerte Auswertung, Kurzschlussauswertung | offen |
| O-005 bis O-008 | NEU-HIER heißt nur projektintern; ob die Herleitungen in der Literatur stehen, ist nicht recherchiert | offen |

## Regeln

- IDs werden nie wiederverwendet. Eine widerlegte Behauptung bleibt mit dem Ausgang WIDERLEGT stehen.
- Marken ändern sich nur mit einem Logbuch-Eintrag – BEOBACHTUNG, KORREKTUR oder ENTSCHEIDUNG –, dessen Nummer hier nachgetragen wird.
- Präfixe: O für Beobachtungen und Sätze, H für Hypothesen.
