# Behauptungsregister

Jede Behauptung von Odysseus steht hier mit ihren Marken. Beweise, Programme und Daten werden verlinkt, nicht kopiert.

| ID | Art | Aussage | Marken | Beleg | Herkunft | Logbuch |
|---|---|---|---|---|---|---|
| O-001 | Beobachtung | Für die Primorialzahlen m = 2, 6, 30, 210, 2310, 30030, 510510 ist der Anteil der zu m teilerfremden Restklassen 1/2, 1/3, 4/15, 8/35, 16/77, 192/1001, 3072/17017. | [E2 · BEKANNT · P0] | [rad_zaehlung.py](../fahrten/F01-primzahl-abkuerzungen/rad_zaehlung.py): Abzählen und Produktformel der Eulerschen φ-Funktion | ki:claude | Nr. 5 |
| O-002a | Beobachtung | Die Ersparnis eines Rads aus allen Primzahlen bis 17 gegenüber dem Prüfen aller Zahlen ist m/φ(m) = 17017/3072 ≈ 5,54 – keine Obergrenze; gezählt werden nur Kandidaten. | [E2 · BEKANNT · P0] | [rad_zaehlung.py](../fahrten/F01-primzahl-abkuerzungen/rad_zaehlung.py) | ki:claude; Präzisierung ki:gpt | Nr. 6, 11 |
| O-002b | Satz, zitiert | Asymptotisch wächst diese Ersparnis wie e^γ · ln x, wenn alle Primzahlen bis x verwendet werden. | [E3 · BEKANNT · P1] | Rosser und Schoenfeld (1962), Satz 8, gelesen von ki:gpt; Schranken numerisch geprüft für 286 ≤ x ≤ 10⁷ ([mertens_schranken.py](../fahrten/F01-primzahl-abkuerzungen/mertens_schranken.py)); Mertens (1874), bibliografisch | ki:claude, ki:gpt, ki:perplexity | Nr. 7, 12 |
| O-003 | Satz | Die Schranke von Schwartz–Zippel braucht einen Körper: Modulo 2^k (k ≥ 2) verschwindet 2^(k−1) · x(x + 1) überall, modulo 15 ebenso 5x³ − 5x. | [E3 · BEKANNT · P0] | Beweis in [FAHRT.md](../fahrten/F01-primzahl-abkuerzungen/FAHRT.md); [modul_vergleich.py](../fahrten/F01-primzahl-abkuerzungen/modul_vergleich.py) | ki:claude | Nr. 14 |
| O-004 | Satz | Ein Test modulo 2^k übersieht jeden Fehler, der ein Vielfaches von 2^k ist; jede ungerade Zahl m > 1 erkennt jedes einzelne gekippte Bit; eine gleichverteilt aus N Primzahlen größer als P gewählte Primzahl teilt einen festen Fehler e ≠ 0 höchstens mit Wahrscheinlichkeit log\|e\| / (N · log P). | [E3 · BEKANNT · P0] | Beweis in [FAHRT.md](../fahrten/F01-primzahl-abkuerzungen/FAHRT.md); [modul_vergleich.py](../fahrten/F01-primzahl-abkuerzungen/modul_vergleich.py) | ki:claude | Nr. 15 |
| H-001 | Hypothese | „Prüfen statt neu rechnen" ist die aussichtsreichste Brücke zu Recheneinsparung bei Agenten, weil deren Ergebnisse oft billiger zu prüfen als zu erzeugen sind. Ob Primzahlen dazu etwas Eigenes beitragen, wird getrennt geprüft. | [E0 · NEU-OFFEN · P0] | Test in F01, Etappe 2 | ki:claude; Präzisierung ki:gpt, ki:perplexity | Nr. 8, 13 |
| H-002 | Hypothese | Der Nutzen mathematischer Abkürzungen hängt wesentlich davon ab, wie früh ein Agent erkennt, welche Teile einer Rechnung er überhaupt ausführen muss. | [E0 · NEU-OFFEN · P0] | offen | ki:gpt | Nr. 16 |

## Neuheitsprüfung

| ID | Suchziel | Stand |
|---|---|---|
| H-001 | Literatur und Patente zu „Prüfen statt Erzeugen" bei KI-Agenten; Freivalds, Fingerabdrücke und Prüfsummen in Pipelines für maschinelles Lernen; erste Funde in der [Küstenkarte](../fahrten/F01-primzahl-abkuerzungen/KUESTENKARTE.md) | begonnen |
| H-002 | Literatur zum frühen Ausschluss unnötiger Teilrechnungen, etwa Planung, verzögerte Auswertung, Kurzschlussauswertung | offen |

## Regeln

- IDs werden nie wiederverwendet. Eine widerlegte Behauptung bleibt mit dem Ausgang WIDERLEGT stehen.
- Marken ändern sich nur mit einem Logbuch-Eintrag – BEOBACHTUNG, KORREKTUR oder ENTSCHEIDUNG –, dessen Nummer hier nachgetragen wird.
- Präfixe: O für Beobachtungen und Sätze, H für Hypothesen.
