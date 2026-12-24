# Fahrt F01: Primzahlstruktur → logische Abkürzungen

**Stand:** begonnen am 24.12.2026 · keine eigenen neuen Ergebnisse · alle Etappen offen

## Frage

Welche Strukturen aus der Primzahl- und Restklassentheorie liefern **beweisbare und messbare** Abkürzungen für Rechenaufgaben, wie KI-Agenten sie tatsächlich ausführen – besser als die stärkste einfache Lösung (Regel 7)?

## Warum gerade Primzahlen

Primzahlen und Restklassen stecken schon heute in vielen schnellen Verfahren. Drei Mechanismen tragen dabei fast alles.

### 1. Zerlegen: eine große Rechnung in unabhängige kleine

Nach dem Chinesischen Restsatz zerfällt das Rechnen modulo m = m₁ · m₂ · … · mₖ mit paarweise teilerfremden mᵢ in unabhängige Rechnungen modulo mᵢ. Addition und Multiplikation laufen dann ohne Überträge und parallel. mod360-atlas zeigt das im Kleinen: ℤ/360 ≅ ℤ/8 × ℤ/9 × ℤ/5.

- Bekannt als Restklassensystem (*residue number system*); eingesetzt unter anderem in Kryptografie-Hardware, in homomorpher Verschlüsselung und in der Forschung zu Beschleunigern für neuronale Netze.
- Bekannte Schwächen: Vergleichen, Teilen, Vorzeichen und Überlauf sind im Restklassensystem teuer.
- Frage für Odysseus: Wo in Agenten-Abläufen dominiert Arithmetik, die sich zerlegen lässt, ohne an diesen Schwächen zu scheitern?

### 2. Prüfen statt neu rechnen: Fingerabdrücke modulo einer Primzahl

Ob ein Ergebnis stimmt, ist oft viel billiger zu prüfen, als es zu erzeugen.

- Freivalds (1977): Ob A · B = C gilt, lässt sich mit Zufallsvektoren in O(n²) statt O(n³) prüfen, mit beliebig kleiner Fehlerwahrscheinlichkeit.
- Schwartz–Zippel (1979/1980): Ein Polynom vom Grad d, das nicht null ist, verschwindet an einer zufälligen Stelle aus S höchstens mit Wahrscheinlichkeit d/|S|.
- Karp–Rabin (1987): Zeichenketten über ihren Rest modulo einer Primzahl vergleichen.
- Huang–Abraham (1984): Prüfsummen für Matrixrechnungen (*algorithm-based fault tolerance*).
- Frage für Odysseus: Welche Agenten-Ergebnisse – Code, Tabellen, Rechnungen, Datenumformungen – lassen sich so prüfen, und spart das über den ganzen Ablauf, wenn man Prüfen gegen Neu-Erzeugen stellt?

### 3. Überspringen: Räder und Siebe

Was sicher ausscheidet, wird gar nicht erst angefasst. Ein Rad modulo 30 lässt von 30 Restklassen nur 8 als Kandidaten übrig (O-001).

- Der Gewinn ist ein konstanter Faktor und wächst langsam: mit allen Primzahlen bis 17 etwa das 5,5-Fache (O-002a), asymptotisch nur logarithmisch (O-002b).
- Folgerung: Überspringen allein trägt keine große Abkürzung. Als billiger Vorfilter vor teuren Schritten kann es sich lohnen.
- Frage für Odysseus: Wo passen billige Restklassen-Vorfilter vor teure Agentenschritte?

> **Grenze (Logbuch Nr. 7):** Die Quellenangaben in diesem Abschnitt stammen aus dem Gedächtnis von ki:claude und sind nicht an Primärquellen geprüft. Bis Etappe 1 sie prüft, gelten sie als E0.

## Was schon feststeht

| ID | Aussage | Marken | Beleg |
|---|---|---|---|
| O-001 | Für die Primorialzahlen m = 2, 6, 30, 210, 2310, 30030, 510510 ist der Anteil der zu m teilerfremden Restklassen 1/2, 1/3, 4/15, 8/35, 16/77, 192/1001, 3072/17017. | [E2 · BEKANNT · P0] | [`rad_zaehlung.py`](rad_zaehlung.py): Abzählen und Produktformel stimmen überein |
| O-002a | Die Ersparnis eines solchen Rads gegenüber dem Prüfen aller Zahlen ist m/φ(m); mit allen Primzahlen bis 17 beträgt sie 17017/3072 ≈ 5,54. | [E2 · BEKANNT · P0] | [`rad_zaehlung.py`](rad_zaehlung.py) |
| O-002b | Asymptotisch wächst diese Ersparnis wie e^γ · ln x, wenn alle Primzahlen bis x verwendet werden (Satz von Mertens, 1874). | [E0 · BEKANNT · P0] | aus dem Gedächtnis; Primärquelle in Etappe 1 prüfen |
| H-001 | Hypothese: „Prüfen statt neu rechnen" ist die aussichtsreichste der drei Brücken, weil Agenten-Ergebnisse oft billiger zu prüfen als zu erzeugen sind. | [E0 · NEU-OFFEN · P0] | zu testen in Etappe 2 |

Herkunft und Logbuch-Nummern stehen im [Register](../../behauptungen/REGISTER.md).

## Ende zu Ende messen

Eine Abkürzung, die im isolierten Schritt viel spart, kann über den ganzen Ablauf fast verschwinden – etwa wenn Daten erst erzeugt oder umgeformt werden müssen. Deshalb misst Odysseus immer den ganzen Ablauf (Regel 7).

## Etappen

| Etappe | Inhalt | Rolle | Stand |
|---|---|---|---|
| 1 · Küstenkarte | Primärquellen und Patente zu den drei Mechanismen; die Quellenangaben oben von E0 auf geprüft heben | Kartograf | offen |
| 2 · Prüfen statt rechnen | eine echte Aufgabenklasse mit prüfbaren Ergebnissen wählen; Kosten von Prüfen und Neu-Erzeugen über den ganzen Ablauf messen; Festlegung vorher versiegeln | Navigator und Prüfer | offen |
| 3 · Erster Lean-Anker | anknüpfend an die in project-phi bereits geprüfte Klassifikation modulo 30 eine kleine, wahre Aussage aus mod360-atlas formalisieren – etwa M360-014: Die 96 primzahlfähigen Klassen modulo 360 sind genau die 12 Hebungen der 8 Einheiten modulo 30 | Navigator | offen |

## Erfolgsmaßstab

Eine Abkürzung aus dieser Fahrt gilt erst als gefunden, wenn sie

1. auf einer echten Aufgabe messbar weniger Gesamtkosten braucht als die stärkste einfache Lösung,
2. eine überprüfbare mathematische Begründung oder ein reproduzierbares Experiment mit echten Daten hat,
3. vorab gegen harte Gegenbeispiele geprüft wurde und
4. nach Literatur- und Patentrecherche kein bekanntes Verfahren unter neuem Namen ist.

## Grenzen dieser Fahrt

- Alle drei Mechanismen sind seit Jahrzehnten bekannt. Neu sein kann nur eine nachweislich unterschätzte Anwendung auf Agenten-Abläufe, eine Kombination mit gemessenem Nutzen oder neue Mathematik, etwa zur Wahl der Moduln.
- Ob es eine solche Abkürzung gibt, ist offen. Auch ein gut begründetes „nein" wäre ein Ergebnis.
