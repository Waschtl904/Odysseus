# Behauptungsregister

Jede Behauptung von Odysseus steht hier mit ihren Marken. Beweise, Programme und Daten werden verlinkt, nicht kopiert.

| ID | Art | Aussage | Marken | Beleg | Herkunft | Logbuch |
|---|---|---|---|---|---|---|
| O-001 | Beobachtung | Für die Primorialzahlen m = 2, 6, 30, 210, 2310, 30030, 510510 ist der Anteil der zu m teilerfremden Restklassen 1/2, 1/3, 4/15, 8/35, 16/77, 192/1001, 3072/17017. | [E2 · BEKANNT · P0] | [rad_zaehlung.py](../fahrten/F01-primzahl-abkuerzungen/rad_zaehlung.py): Abzählen und Produktformel der Eulerschen φ-Funktion | ki:claude | Nr. 5 |
| O-002a | Beobachtung | Die Ersparnis eines Rads aus allen Primzahlen bis 17 gegenüber dem Prüfen aller Zahlen ist m/φ(m) = 17017/3072 ≈ 5,54. | [E2 · BEKANNT · P0] | [rad_zaehlung.py](../fahrten/F01-primzahl-abkuerzungen/rad_zaehlung.py) | ki:claude | Nr. 6 |
| O-002b | Satz, zitiert | Asymptotisch wächst diese Ersparnis wie e^γ · ln x, wenn alle Primzahlen bis x verwendet werden (Satz von Mertens, 1874). | [E0 · BEKANNT · P0] | aus dem Gedächtnis; Primärquelle offen | ki:claude | Nr. 7 |
| H-001 | Hypothese | „Prüfen statt neu rechnen" ist die aussichtsreichste Brücke von Primzahlstruktur zu Recheneinsparung bei Agenten, weil deren Ergebnisse oft billiger zu prüfen als zu erzeugen sind. | [E0 · NEU-OFFEN · P0] | Test in F01, Etappe 2 | ki:claude | Nr. 8 |

## Neuheitsprüfung

| ID | Suchziel | Stand |
|---|---|---|
| H-001 | Literatur und Patente zu „Prüfen statt Erzeugen" bei KI-Agenten; Freivalds, Fingerabdrücke und Prüfsummen in Pipelines für maschinelles Lernen | offen |

## Regeln

- IDs werden nie wiederverwendet. Eine widerlegte Behauptung bleibt mit dem Ausgang WIDERLEGT stehen.
- Marken ändern sich nur mit einem Logbuch-Eintrag – BEOBACHTUNG, KORREKTUR oder ENTSCHEIDUNG –, dessen Nummer hier nachgetragen wird.
- Präfixe: O für Beobachtungen und Sätze, H für Hypothesen.
