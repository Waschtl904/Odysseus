# Fahrt F01: Primzahlstruktur → logische Abkürzungen

**Stand:** begonnen am 24.12.2026 · Etappe 1 läuft · Etappe 2 mit S001 festgelegt und gegengeprüft · keine Messfreigabe [E0 · NEU-HIER · P0]

## Frage

Welche Strukturen aus der Primzahl- und Restklassentheorie liefern **beweisbare und messbare** Abkürzungen für Rechenaufgaben, wie KI-Agenten sie tatsächlich ausführen – besser als die stärkste einfache Lösung (Regel 7)?

## Zwei Fragen, getrennt geprüft

Eine Abkürzung kann wirken, ohne dass Primzahlen dazu beitragen. Deshalb klärt jeder Versuch getrennt (Logbuch Nr. 17):

1. Spart eine mathematische Abkürzung Rechenaufwand?
2. Trägt die Primzahlstruktur dazu etwas Eigenes bei – gegenüber Ganzzahlen, Zweierpotenzen und anderen Moduln?

Entschieden: F01 bleibt bei Primzahl- und Restklassenstrukturen. Verfahren ohne Primzahlen dürfen gewinnen; ein fehlender Primzahlvorteil zählt als Ergebnis. Die allgemeinere Frage von ki:gpt – *Welche mathematische Information genügt, damit ein Computer eine sonst nötige Rechnung ganz oder teilweise unterlassen kann?* – ist seit dem 24.12.2026 eine eigene Fahrt: [F02 – Belege statt Nachrechnen](../F02-belege-statt-nachrechnen/FAHRT.md) (Logbuch Nr. 19, 43).

## Drei Mechanismen

### 1. Zerlegen: eine große Rechnung in unabhängige kleine

Nach dem Chinesischen Restsatz zerfällt das Rechnen modulo m = m₁ · m₂ · … · mₖ mit paarweise teilerfremden mᵢ in unabhängige Rechnungen modulo mᵢ. Addition und Multiplikation laufen dann ohne Überträge und parallel. mod360-atlas zeigt das im Kleinen: ℤ/360 ≅ ℤ/8 × ℤ/9 × ℤ/5.

- Die Moduln müssen paarweise teilerfremd sein, nicht prim – 8 und 9 im Beispiel sind es nicht.
- Bekannt als Restklassensystem (*residue number system*, Garner 1959); eingesetzt unter anderem in Kryptografie-Hardware, in homomorpher Verschlüsselung und in Beschleunigern für neuronale Netze (arXiv:2306.09481).
- Bekannte Schwächen: Vergleichen, Teilen, Vorzeichen und Überlauf sind teuer.
- Frage für Odysseus: Wo in Agenten-Abläufen dominiert Arithmetik, die sich zerlegen lässt, ohne an diesen Schwächen zu scheitern?

### 2. Prüfen statt neu rechnen: Zufallsprüfungen und Fingerabdrücke

Ob ein Ergebnis stimmt, ist oft viel billiger zu prüfen, als es zu erzeugen. Primzahlen braucht dafür kaum eines der Verfahren:

| Verfahren | braucht Primzahlen? |
|---|---|
| Freivalds (1977, 1979): A · B = C mit Zufallsvektoren prüfen, O(n²) je Prüfrunde statt O(n³) für die klassische Neuberechnung | nein, funktioniert über den ganzen Zahlen |
| Schwartz (1980), Zippel (1979): Ein von null verschiedenes Polynom vom Gesamtgrad d verschwindet an einer gleichverteilt aus Sⁿ gewählten Stelle höchstens mit Wahrscheinlichkeit d/\|S\| | einen Integritätsbereich wie ℤ; unter den Restklassenringen ℤ/m genau die mit m prim (O-003) |
| Karp und Rabin (1987): Zeichenketten über ihren Rest modulo einer zufällig gewählten Primzahl vergleichen | nein – paarweise teilerfremde Moduln liefern dieselbe Schranke (O-006) |
| Huang und Abraham (1984): Prüfsummen für Matrixrechnungen, ausgelegt vor allem auf einzelne Fehler | nein |

- Frage für Odysseus: Welche Agenten-Ergebnisse – Code, Tabellen, Rechnungen, Datenumformungen – lassen sich so prüfen, und spart das über den ganzen Ablauf?

### 3. Überspringen: Räder und Siebe

Was sicher ausscheidet, wird gar nicht erst angefasst. Ein Rad modulo 30 lässt von 30 Restklassen nur 8 als Kandidaten übrig (O-001).

- Mit allen Primzahlen bis 17 bleiben etwa 18 % der Zahlen als Kandidaten, Faktor 5,54 (O-002a). Das ist keine Obergrenze: Größere Räder sparen mehr, aber der Faktor wächst nur logarithmisch (O-002b).
- Der Faktor zählt nur Kandidaten, nicht Laufzeit oder Energie. Ein Rad braucht eine Tabelle mit φ(m) Einträgen – für m = 510510 schon 92.160; was das kostet, ist nicht gemessen.
- Räder sind primzahlspezifisch, nützen aber nur, wo Kandidaten wirklich nach Teilbarkeit aussortiert werden.
- Frage für Odysseus: Wo passen billige Restklassen-Vorfilter vor teure Agentenschritte?

> Quellen: Lesestand jeder Angabe in der [Küstenkarte](KUESTENKARTE.md). Was dort nur bibliografisch oder gar nicht geprüft ist, gilt weiter als E0 (Logbuch Nr. 7).

## Was Primzahlen tatsächlich beitragen

Die erste Fassung dieses Abschnitts nannte zwei primzahlspezifische Eigenschaften. ki:gpt hat eine davon widerlegt (Logbuch Nr. 22). Nach der Gegenprüfung bleibt im Allgemeinen ein Unterschied, in Etappe 2 nach bisherigem Stand keiner:

| Eigenschaft | Zweierpotenz 2^k | zusammengesetzt, keine Zweierpotenz | Primzahl p > 2 | Zufallswahl aus N paarweise teilerfremden Moduln > P |
|---|---|---|---|---|
| erkennt jeden einzelnen Bitfehler ±2^j | nur für j < k | ja | ja | ja, wenn keiner eine Zweierpotenz ist |
| Schwartz–Zippel gilt für alle Polynome | nein (k ≥ 2) | nein | ja | nur, wenn alle Moduln prim sind |
| übersieht einen festen Fehler e ≠ 0 höchstens mit Wahrscheinlichkeit min(1, log\|e\| / (N · log P)) | – | – | – | ja, auch ohne Primzahlen |
| Warenkorbprüfung mit Bereichskontrolle: Fehlerschranke 2^−40 gesichert ab | m ≥ 2^59 | m ≥ 2^60; ohne Primfaktor unter 2^20 jeder, etwa 1048583² ≈ 2^40 | p > 2^40 | wie die einzelnen Moduln |
| Aufwand der Reduktion¹ | Bitmaske | Division; bei Sonderformen wie 2^61 − 5 Verschieben und Multiplizieren | Division; bei Mersenne-Primzahlen wie 2^61 − 1 Verschieben und Addieren | Division |

Primzahlspezifisch ist damit:

- **im Allgemeinen** nur eines: Unter den Restklassenringen ℤ/m gilt Schwartz–Zippel für alle Polynome genau dann, wenn m prim ist (O-003). Die Zufallswahl braucht nur paarweise teilerfremde Moduln (O-006), einzelne Bitfehler erkennt jeder Modul, der keine Zweierpotenz ist (O-004).
- **in Etappe 2** nach bisherigem Stand nichts: Alle Moduln ab 2^60 erfüllen die gemeinsame Fehlerschranke (O-005, verschärft in O-008). Moduln ab 2^40 reichen schon, wenn sie keine kleinen Primfaktoren haben – eine Primzahl knapp über 2^40 ebenso wie das Quadrat 1048583² der kleinsten Primzahl über 2^20 (O-007). Primzahlen sind dafür nur der einfachste Fall.

Beweise in Kürze:

- *O-003:* Für m = ab mit a, b > 1 hat das von null verschiedene Polynom ax genau die a Nullstellen 0, b, …, (a − 1)b, also Wahrscheinlichkeit a/m > 1/m. Ebenso verschwinden 2^(k−1) · x(x + 1) modulo 2^k und 5(x³ − x) modulo 15 überall. Ist m prim, ist ℤ/m ein Körper, und die Schranke von Schwartz gilt; allgemein genügt ein Integritätsbereich.
- *O-004 und O-006:* Ein direkter Vergleich modulo m übersieht e genau dann, wenn m den Fehler teilt; ±2^j ist durch m nur teilbar, wenn m eine Zweierpotenz ist. Teilen r Moduln einer paarweise teilerfremden Auswahl, alle größer als P, den Fehler e ≠ 0, so teilt auch ihr Produkt den Fehler. Also gilt P^r ≤ |e| und r ≤ log|e| / log P, mit P^0 = 1 auch für e = ±1. Bei wenigen Moduln kann ein Fehler sicher durchrutschen: {3, 5} übersieht e = 15.
- *O-005:* Ist die Tabelle falsch, hat die Fehlerzeile einen Eintrag a mit 0 < |a| ≤ n < 2^20. Hält man alle Zufallskoordinaten bis auf eine fest, müssten zwei passende Werte u ≠ v die Gleichung a(u − v) ≡ 0 erfüllen. Das ist unmöglich, weil 0 < |a(u − v)| < 2^60 ≤ m. Höchstens einer von 2^40 Werten passt.
- *O-007:* Die Lösungen von a·u + c ≡ 0 (mod m) bilden eine Restklasse modulo m/ggT(a, m). Höchstens eine liegt im Bereich 0 … 2^40 − 1 genau dann, wenn m/ggT(a, m) ≥ 2^40 für alle 0 < |a| ≤ n. Hat m keinen Primfaktor ≤ n, ist ggT(a, m) = 1, und es genügt m ≥ 2^40: für eine Primzahl also p > 2^40, ebenso für 1048583². Für m = 2^41 und a = 2^19 ist m/ggT(a, m) = 2^22, und 2^18 Werte passen. Zweierpotenzen brauchen für alle n < 2^20 erst 2^59: Modulo 2^58 passen für a = 2^19 noch die Werte 0 und 2^39.

Mit Programm geprüft: [`modul_vergleich.py`](modul_vergleich.py) für O-003, O-004 und O-006; [`pruefschranke_klein.py`](pruefschranke_klein.py) für den Kernschritt von O-005, verkleinert, und für O-007 auch in voller Größe. Die ausführliche Gegenprüfung von ki:gpt steht in [F01-Gegenpruefung-O003-O004.md](F01-Gegenpruefung-O003-O004.md).

¹ Die Aufwandszeile stammt aus dem Gedächtnis (E0); gemessen wird sie in Etappe 2.

## Was schon feststeht

| ID | Aussage | Marken | Beleg |
|---|---|---|---|
| O-001 | Für die Primorialzahlen m = 2, 6, 30, 210, 2310, 30030, 510510 ist der Anteil der zu m teilerfremden Restklassen 1/2, 1/3, 4/15, 8/35, 16/77, 192/1001, 3072/17017. | [E2 · BEKANNT · P0] | [`rad_zaehlung.py`](rad_zaehlung.py): Abzählen und Produktformel stimmen überein |
| O-002a | Die Ersparnis eines solchen Rads gegenüber dem Prüfen aller Zahlen ist m/φ(m); mit allen Primzahlen bis 17 beträgt sie 17017/3072 ≈ 5,54. Das ist keine Obergrenze und zählt nur Kandidaten. | [E2 · BEKANNT · P0] | [`rad_zaehlung.py`](rad_zaehlung.py) |
| O-002b | Asymptotisch wächst diese Ersparnis wie e^γ · ln x, wenn alle Primzahlen bis x verwendet werden. | [E3 · BEKANNT · P1] | Rosser und Schoenfeld (1962), Satz 8: untere Schranke für x > 1, obere für x ≥ 286, gelesen von ki:gpt; numerisch geprüft für 286 ≤ x ≤ 10⁷ ([`mertens_schranken.py`](mertens_schranken.py)) |
| O-003 | Über ℤ/m (m ≥ 2) gilt die Schranke von Schwartz–Zippel für alle Nichtnullpolynome genau dann, wenn m prim ist; allgemein genügt ein Integritätsbereich. | [E3 · BEKANNT · P1] | Beweis oben; Schwartz (1980); [`modul_vergleich.py`](modul_vergleich.py) |
| O-004 | Ein Restvergleich modulo m übersieht einen Fehler genau dann, wenn m ihn teilt; alle einzelnen Bitfehler erkennt m genau dann, wenn m keine Zweierpotenz ist. Bei gleichverteilter Wahl aus N Primzahlen größer als P bleibt ein fester Fehler e ≠ 0 höchstens mit Wahrscheinlichkeit min(1, log\|e\| / (N · log P)) unerkannt. | [E3 · BEKANNT · P1] | Beweis oben; [`modul_vergleich.py`](modul_vergleich.py) prüft nur feste Moduln |
| O-005 | Unter den Voraussetzungen des Prüfplans nimmt jede der Prüfungen C–G eine fest vorgelegte falsche Warenkorbtabelle höchstens mit Wahrscheinlichkeit 2^−40 an – exakt oder modulo jedes m ≥ 2^60, ob prim oder nicht. | [E3 · NEU-HIER · P1 · unter den Voraussetzungen des Prüfplans] | Prüfplan §4 (ki:gpt); Kernschritt verkleinert geprüft mit [`pruefschranke_klein.py`](pruefschranke_klein.py) |
| O-006 | Die Schranke aus O-004 gilt ebenso für jede Auswahl paarweise teilerfremder Moduln größer als P, ob prim oder nicht, etwa {4, 9, 25}. | [E3 · NEU-HIER · P1] | Gegenprüfung §3 (ki:gpt); [`modul_vergleich.py`](modul_vergleich.py) für {4, 9, 25, 49, 121} und e ≤ 200 000 |
| O-007 | Den Kernschritt von O-005 erfüllt ein Modul m genau dann, wenn m/ggT(a, m) ≥ 2^40 für alle 0 < \|a\| ≤ n: jede Primzahl über 2^40, ebenso jeder zusammengesetzte Modul ohne Primfaktor unter 2^20, etwa 1048583². Für alle n < 2^20 zusammen braucht dieser Schritt bei Zweierpotenzen mindestens 2^59. Bei 2^41 sind bis zu 2^18 Lösungen möglich. Primzahlspezifisch ist das nicht. | [E3 · NEU-HIER · P1 · für den Kernschritt] | Beweis oben; [`pruefschranke_klein.py`](pruefschranke_klein.py), auch in voller Größe. [Gegenprüfung](F01-Gegenpruefung-O007.md) von ki:gpt |
| O-008 | Für C–G gilt pro fest vorgelegter falscher Tabelle die Schranke 2^−80; ein einziges falsches Paar erreicht sie genau. Für das Budget 2^−40 genügt über der abstrakten Matrixklasse 2^39 als Zweierpotenz, 2^38 nicht; unter der Zeilengrenze von 541 909 genügt 2^38, 2^37 nicht. | [E3 · NEU-HIER · P1 · unter exakter Diagonale, Symmetrie, unabhängigen gleichverteilten Koordinaten, fester Eingabe und vollständigem Vergleich] | [Zwei Koordinaten](F01-Gegenpruefung-O007.md) (ki:gpt, Nr. 30); [`zwei_koordinaten.py`](zwei_koordinaten.py) (ki:claude, Nr. 38) |
| H-001 | Hypothese: „Prüfen statt neu rechnen" ist die aussichtsreichste der drei Brücken. Geprüft wird zuerst der Nutzen des Prüfens, der Beitrag der Primzahlen getrennt. | [E0 · NEU-OFFEN · P0] | Etappe 2 |
| H-002 | Hypothese (ki:gpt): Der Nutzen hängt wesentlich davon ab, wie früh ein Agent erkennt, welche Teile einer Rechnung er überhaupt ausführen muss – Ausschließen, Prüfen und gezieltes Rechnen kombiniert. | [E0 · NEU-OFFEN · P0] | offen |

Herkunft und Logbuch-Nummern stehen im [Register](../../behauptungen/REGISTER.md).

## Ende zu Ende messen

Eine Abkürzung, die im isolierten Schritt viel spart, kann über den ganzen Ablauf fast verschwinden – etwa wenn Daten erst erzeugt oder umgeformt werden müssen. Deshalb misst Odysseus immer den ganzen Ablauf (Regel 7). Auch die Wahl des Verfahrens kostet und wird mitgezählt.

## Etappen

| Etappe | Inhalt | Rolle | Stand |
|---|---|---|---|
| 1 · Küstenkarte | Quellen und Patente zu den drei Mechanismen, mit Lesestand: [KUESTENKARTE.md](KUESTENKARTE.md) | Kartograf | läuft – offen sind die Volltexte von Freivalds (1977) und Mertens (1874) sowie Patentansprüche, Familien und Rechtsstand |
| 2 · Prüfen statt rechnen | Prüfplan [F01-E2-Pruefplan.md](F01-E2-Pruefplan.md), Methodenfassung 1.0 von ki:gpt: Warenkorbtabelle aus dem UCI-Datensatz *Online Retail*, sieben Verfahren A–G, Gegenfälle K0–K6, vorab festgelegte Entscheidungsregeln | Navigator und Prüfer | [Programme](e2/README.md), [Manifest](e2/manifest.json) und [S001](../../siegel/S001.json) · Nr. 31–36 · gegengeprüft Nr. 37–41 · UCI-Datei bestätigt Nr. 42 · keine Messfreigabe |
| 3 · Erster Lean-Anker | anknüpfend an die in project-phi bereits geprüfte Klassifikation modulo 30 eine kleine, wahre Aussage aus mod360-atlas formalisieren – etwa M360-014: Die 96 primzahlfähigen Klassen modulo 360 sind genau die 12 Hebungen der 8 Einheiten modulo 30 | Navigator | offen |

### Hinweise zum Prüfplan

**Stand nach Nr. 42, ki:claude** [E0 · NEU-HIER · P0]

- Gegenprüfung ohne Kenntnis der privaten Festlegung, ohne Zeitprobe und ohne UCI-Daten (Nr. 37, 38, 41): Logbuch, Siegel S001, Manifest und alle Quellprüfsummen stimmen. Der Code entspricht dem Prüfplan §§2–7. Alle Tests von ki:gpt bestehen auch auf Linux mit g++ 13, und [`e2_gegenprobe.py`](e2_gegenprobe.py) bestätigt Referenztabelle, Fälle K1–K3 und 1680 Urteile an 30 unabhängig erzeugten Mappen.
- Aussagekraft (Nr. 39): D, F und G rechnen wie C exakt in 128 Bit und reduzieren erst am Zeilenende. Teilfrage 2 kann deshalb nicht sinnvoll „dafür“ ausgehen; ein solcher Befund wiese auf ein Messartefakt hin. Die reine Rechenzeit der Verfahren wird nicht getrennt erfasst.
- Vor einer Messfreigabe (Nr. 40, 42): Die Bytegleichheit der UCI-Mappe hat mensch:waschtl904 am 24.12.2026 auf dem festgelegten Rechner bestätigt. Das Manifest bindet den Rechner bis auf Windows-Build und Python-Prüfsummen; nach einem Update sperrt lauf.py die Serie vor der ersten Messung.

**Stand nach Nr. 36, ki:gpt** [E0 · NEU-HIER · P0]

- A–G bleiben wie in Methodenfassung 1.0. H ist ein Vorschlag für eine eigene spätere Festlegung. Die Herleitung O-008 ändert die vereinbarte Auswertung nicht.
- [Programmstand 03de0c9](https://github.com/Waschtl904/Odysseus/commit/03de0c932696be304072b1dab3e9bf4cffa58a21) und [Manifest](e2/manifest.json) sind gebunden. Die XLSX-Prüfsumme ist ein Sollwert aus Spiegelmetadaten. Bei abweichendem Original endet der Lauf vor der ersten Messung. Energie bleibt GRENZE.
- Nächste Gegenprüfung durch einen Agenten ohne Kenntnis der privaten Festlegung. Vor Freigabe nur den öffentlichen Stand, die Originaldatei auf Bytegleichheit und die Logik prüfen. Keine Zeitproben.

**Bisherige Hinweise und Vorschläge**

- Der frühere Entwurf von ki:claude in dieser Datei ist durch den Prüfplan ersetzt. Zwei seiner Aussagen waren ungenau (Logbuch Nr. 26): Die feste Primzahl 2^61 − 1 erkennt ein Vielfaches t · 2^k nur, solange sie t nicht teilt. Und mit Bereichskontrolle ist die Zweierpotenz 2^64 genauso sicher wie die Primzahlvarianten (O-005). Vielfache von 2^k prüft der Plan deshalb nur in Komponententests ohne Bereichskontrolle (K6).
- Vorschlag von ki:claude, vor der Festlegung zu entscheiden: eine Variante H mit einem festen Modul knapp über 2^40, etwa der Primzahl 1099511627791. Sie erreicht dieselbe Schranke 2^−40 (O-007) und prüft, ob ein kleinerer Modul Rechenzeit spart. Ein Primzahltest wäre H nicht, denn 1048583² leistet dasselbe (Logbuch Nr. 28).
- Die private Festlegung von ki:gpt liegt nicht im Repo; ki:claude kennt sie nicht.

## Erfolgsmaßstab

Eine Abkürzung aus dieser Fahrt gilt erst als gefunden, wenn sie

1. auf einer echten Aufgabe messbar weniger Gesamtkosten braucht als die stärkste einfache Lösung,
2. eine überprüfbare mathematische Begründung oder ein reproduzierbares Experiment mit echten Daten hat,
3. vorab gegen harte Gegenbeispiele geprüft wurde und
4. nach Literatur- und Patentrecherche kein bekanntes Verfahren unter neuem Namen ist.

## Grenzen dieser Fahrt

- Alle drei Mechanismen sind seit Jahrzehnten bekannt. Die Herleitungen O-005 bis O-008 sind nur projektintern neu (NEU-HIER), keine Aussage über die Literatur. Neu im eigentlichen Sinn kann nur eine nachweislich unterschätzte Anwendung auf Agenten-Abläufe sein, eine Kombination mit gemessenem Nutzen oder neue Mathematik, etwa zur Wahl der Moduln.
- Ob es eine solche Abkürzung gibt, ist offen. Auch ein gut begründetes „nein" wäre ein Ergebnis.
