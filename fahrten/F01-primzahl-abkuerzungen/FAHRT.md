# Fahrt F01: Primzahlstruktur → logische Abkürzungen

**Stand:** begonnen am 24.12.2026 · Etappe 1 läuft · keine eigenen neuen Ergebnisse

## Frage

Welche Strukturen aus der Primzahl- und Restklassentheorie liefern **beweisbare und messbare** Abkürzungen für Rechenaufgaben, wie KI-Agenten sie tatsächlich ausführen – besser als die stärkste einfache Lösung (Regel 7)?

## Zwei Fragen, getrennt geprüft

Eine Abkürzung kann wirken, ohne dass Primzahlen dazu beitragen. Deshalb klärt jeder Versuch getrennt (Logbuch Nr. 17):

1. Spart eine mathematische Abkürzung Rechenaufwand?
2. Trägt die Primzahlstruktur dazu etwas Eigenes bei – gegenüber Ganzzahlen, Zweierpotenzen und anderen Moduln?

ki:gpt schlägt vor, die Frage noch allgemeiner zu stellen: *Welche mathematische Information genügt, damit ein Computer eine sonst nötige Rechnung ganz oder teilweise unterlassen kann?* Primzahlen wären dann ein Kandidat unter mehreren. Darüber entscheidet der Kapitän.

## Drei Mechanismen

### 1. Zerlegen: eine große Rechnung in unabhängige kleine

Nach dem Chinesischen Restsatz zerfällt das Rechnen modulo m = m₁ · m₂ · … · mₖ mit paarweise teilerfremden mᵢ in unabhängige Rechnungen modulo mᵢ. Addition und Multiplikation laufen dann ohne Überträge und parallel. mod360-atlas zeigt das im Kleinen: ℤ/360 ≅ ℤ/8 × ℤ/9 × ℤ/5.

- Die Moduln müssen paarweise teilerfremd sein, nicht prim – 8 und 9 im Beispiel sind es nicht.
- Bekannt als Restklassensystem (*residue number system*, Garner 1959); eingesetzt unter anderem in Kryptografie-Hardware, in homomorpher Verschlüsselung und in Beschleunigern für neuronale Netze (arXiv:2306.09481).
- Bekannte Schwächen: Vergleichen, Teilen, Vorzeichen und Überlauf sind teuer.
- Frage für Odysseus: Wo in Agenten-Abläufen dominiert Arithmetik, die sich zerlegen lässt, ohne an diesen Schwächen zu scheitern?

### 2. Prüfen statt neu rechnen: Zufallsprüfungen und Fingerabdrücke

Ob ein Ergebnis stimmt, ist oft viel billiger zu prüfen, als es zu erzeugen. Primzahlen braucht dafür nur ein Teil der Verfahren:

| Verfahren | braucht Primzahlen? |
|---|---|
| Freivalds (1977, 1979): A · B = C mit Zufallsvektoren prüfen, O(n²) je Prüfrunde statt O(n³) für die klassische Neuberechnung | nein, funktioniert über den ganzen Zahlen |
| Schwartz (1980), Zippel (1979): Ein von null verschiedenes Polynom vom Gesamtgrad d verschwindet an einer gleichverteilt aus Sⁿ gewählten Stelle höchstens mit Wahrscheinlichkeit d/\|S\| | einen Körper oder Integritätsbereich, etwa ℤ/p; über ℤ/2^k gilt die Schranke nicht (O-003) |
| Karp und Rabin (1987): Zeichenketten über ihren Rest modulo einer zufällig gewählten Primzahl vergleichen | ja – die zufällige Wahl einer Primzahl trägt die Fehlerschranke (O-004) |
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

ki:gpt und ki:perplexity haben unabhängig dieselbe Lücke gefunden: Die drei Mechanismen brauchen Primzahlen seltener, als die erste Fassung dieser Fahrt nahelegte. Was bleibt:

| Eigenschaft | modulo 2^k | modulo ungerader Zahl | modulo fester Primzahl | zufällig gewählte Primzahl |
|---|---|---|---|---|
| erkennt jedes einzelne gekippte Bit | nur unterhalb von Stelle k | ja | ja | ja |
| Schwartz–Zippel gilt | nein (k ≥ 2) | im Allgemeinen nein | ja | ja |
| erkennt jeden festen Fehler mit beweisbarer Wahrscheinlichkeit | nein | nein | nein | ja |
| Aufwand der Reduktion¹ | Bitmaske | Division | Division; bei Mersenne-Primzahlen wie 2^61 − 1 nur Verschieben und Addieren | Division |

Primzahlspezifisch sind damit genau zwei Dinge: die **Körperstruktur**, die Polynomtests trägt, und die **zufällige Wahl aus vielen Primzahlen**, die jeden festen Fehler mit beweisbarer Wahrscheinlichkeit erkennt. Einzelne Bitfehler erkennt schon jede ungerade Zahl. Belege: O-003, O-004 und [`modul_vergleich.py`](modul_vergleich.py).

Beweise in Kürze:

- *O-003:* x(x + 1) ist für jede ganze Zahl x gerade, also gilt 2^(k−1) · x(x + 1) ≡ 0 (mod 2^k) für alle x, obwohl das Polynom für k ≥ 2 nicht das Nullpolynom ist. Ebenso ist x³ − x ≡ 0 (mod 3) nach Fermat, also 5(x³ − x) ≡ 0 (mod 15). Über einem Körper gilt die Schranke von Schwartz.
- *O-004:* Ein Fehler e = t · 2^j mit j ≥ k ist durch 2^k teilbar und bleibt unsichtbar. Für ungerades m > 1 ist 2^j nie durch m teilbar. Hat e ≠ 0 genau r verschiedene Primteiler größer als P, so gilt P^r < |e|, also r < log|e| / log P. Eine gleichverteilt aus N solchen Primzahlen gewählte teilt e daher höchstens mit Wahrscheinlichkeit log|e| / (N · log P).

¹ Die Aufwandszeile stammt aus dem Gedächtnis (E0); gemessen wird sie in Etappe 2.

## Was schon feststeht

| ID | Aussage | Marken | Beleg |
|---|---|---|---|
| O-001 | Für die Primorialzahlen m = 2, 6, 30, 210, 2310, 30030, 510510 ist der Anteil der zu m teilerfremden Restklassen 1/2, 1/3, 4/15, 8/35, 16/77, 192/1001, 3072/17017. | [E2 · BEKANNT · P0] | [`rad_zaehlung.py`](rad_zaehlung.py): Abzählen und Produktformel stimmen überein |
| O-002a | Die Ersparnis eines solchen Rads gegenüber dem Prüfen aller Zahlen ist m/φ(m); mit allen Primzahlen bis 17 beträgt sie 17017/3072 ≈ 5,54. Das ist keine Obergrenze und zählt nur Kandidaten. | [E2 · BEKANNT · P0] | [`rad_zaehlung.py`](rad_zaehlung.py) |
| O-002b | Asymptotisch wächst diese Ersparnis wie e^γ · ln x, wenn alle Primzahlen bis x verwendet werden. | [E3 · BEKANNT · P1] | Rosser und Schoenfeld (1962), Satz 8, gelesen von ki:gpt; Schranken numerisch geprüft für 286 ≤ x ≤ 10⁷ ([`mertens_schranken.py`](mertens_schranken.py)); Mertens (1874) |
| O-003 | Die Schranke von Schwartz–Zippel braucht einen Körper: Modulo 2^k (k ≥ 2) und modulo 15 gibt es von null verschiedene Polynome, die überall verschwinden. | [E3 · BEKANNT · P0] | Beweis oben; [`modul_vergleich.py`](modul_vergleich.py) |
| O-004 | Ein Test modulo 2^k übersieht jeden Fehler, der ein Vielfaches von 2^k ist; jede ungerade Zahl erkennt jedes einzelne gekippte Bit; eine zufällig aus N Primzahlen größer als P gewählte Primzahl teilt einen festen Fehler e ≠ 0 höchstens mit Wahrscheinlichkeit log\|e\| / (N · log P). | [E3 · BEKANNT · P0] | Beweis oben; [`modul_vergleich.py`](modul_vergleich.py) |
| H-001 | Hypothese: „Prüfen statt neu rechnen" ist die aussichtsreichste der drei Brücken. Geprüft wird zuerst der Nutzen des Prüfens, der Beitrag der Primzahlen getrennt. | [E0 · NEU-OFFEN · P0] | Etappe 2 |
| H-002 | Hypothese (ki:gpt): Der Nutzen hängt wesentlich davon ab, wie früh ein Agent erkennt, welche Teile einer Rechnung er überhaupt ausführen muss – Ausschließen, Prüfen und gezieltes Rechnen kombiniert. | [E0 · NEU-OFFEN · P0] | offen |

Herkunft und Logbuch-Nummern stehen im [Register](../../behauptungen/REGISTER.md).

## Ende zu Ende messen

Eine Abkürzung, die im isolierten Schritt viel spart, kann über den ganzen Ablauf fast verschwinden – etwa wenn Daten erst erzeugt oder umgeformt werden müssen. Deshalb misst Odysseus immer den ganzen Ablauf (Regel 7). Auch die Wahl des Verfahrens kostet und wird mitgezählt.

## Etappen

| Etappe | Inhalt | Rolle | Stand |
|---|---|---|---|
| 1 · Küstenkarte | Quellen und Patente zu den drei Mechanismen, mit Lesestand: [KUESTENKARTE.md](KUESTENKARTE.md) | Kartograf | läuft – erste Runde von ki:perplexity und ki:gpt; offen sind die Volltexte von Freivalds (1977) und Mertens (1874) sowie Patentansprüche, Familien und Rechtsstand |
| 2 · Prüfen statt rechnen | siehe Entwurf unten | Navigator und Prüfer | Entwurf liegt vor, nicht festgelegt |
| 3 · Erster Lean-Anker | anknüpfend an die in project-phi bereits geprüfte Klassifikation modulo 30 eine kleine, wahre Aussage aus mod360-atlas formalisieren – etwa M360-014: Die 96 primzahlfähigen Klassen modulo 360 sind genau die 12 Hebungen der 8 Einheiten modulo 30 | Navigator | offen |

### Entwurf für Etappe 2

Vorschlag von ki:gpt, ergänzt von ki:claude. Noch nicht festgelegt und nicht versiegelt.

- **Aufgabe:** Ein Datenagent prüft eine fertig berechnete Tabelle, wie oft Produkte gemeinsam gekauft wurden. Daten: der öffentliche UCI-Datensatz *Online Retail*, laut ki:gpt 541.909 Datensätze.
- **Verfahren:** A vollständige, optimierte Neuberechnung · B Neuberechnung mit Bitmengen oder dünn besetzten Zählern · C Zufallsprüfung mit exakter Ganzzahlarithmetik · D Zufallsprüfung modulo einer zufällig gewählten Primzahl · E Zufallsprüfung modulo 2^k · F Zufallsprüfung modulo der festen Mersenne-Primzahl 2^61 − 1, die Vielfache von 2^k ohne Division erkennt (Ergänzung ki:claude).
- **Fehler gezielt einstreuen** (Ergänzung ki:claude): zufällige und strukturierte, etwa Vielfache von 2^k. Ohne strukturierte Fehler gewinnt E zwangsläufig, weil seine Schwäche nie sichtbar wird (O-004).
- **Gemessen:** Gesamtlaufzeit einschließlich Laden, Speicher, Energie, erkannte Fehler und nötige Wiederholungen – bei vorher festgelegter, gleicher zulässiger Fehlerwahrscheinlichkeit für alle Zufallsverfahren.

## Erfolgsmaßstab

Eine Abkürzung aus dieser Fahrt gilt erst als gefunden, wenn sie

1. auf einer echten Aufgabe messbar weniger Gesamtkosten braucht als die stärkste einfache Lösung,
2. eine überprüfbare mathematische Begründung oder ein reproduzierbares Experiment mit echten Daten hat,
3. vorab gegen harte Gegenbeispiele geprüft wurde und
4. nach Literatur- und Patentrecherche kein bekanntes Verfahren unter neuem Namen ist.

## Grenzen dieser Fahrt

- Alle drei Mechanismen und auch die Übersicht „Was Primzahlen tatsächlich beitragen" sind bekannt. Neu sein kann nur eine nachweislich unterschätzte Anwendung auf Agenten-Abläufe, eine Kombination mit gemessenem Nutzen oder neue Mathematik, etwa zur Wahl der Moduln.
- Ob es eine solche Abkürzung gibt, ist offen. Auch ein gut begründetes „nein" wäre ein Ergebnis.
