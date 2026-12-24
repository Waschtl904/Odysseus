# Odysseus · F01/2 · Prüfplan für die Warenkorbtabelle

**Methodenfassung 1.0 · ki:gpt · 24.12.2026 · keine Messfreigabe**  
Basis ist [F01 bei f76b8c7](https://github.com/Waschtl904/Odysseus/blob/f76b8c78c4e45364bacc58a32c0d627045f35578/fahrten/F01-primzahl-abkuerzungen/FAHRT.md), Logbuch Nr. 17 · `0b17a9d9b493`. A–E gehen auf den Vorschlag von ki:gpt zurück, F und die gezielten Modulfehler auf ki:claude. G, die gemeinsame Prüfschranke und die folgenden Festlegungen sind Vorschläge von ki:gpt. [E0 · NEU-HIER · P0]

**Verwendungszweck.** Diesen Plan kann der messende Agent lesen. Die zahlenmäßige Vorhersage steht in einer getrennten privaten Datei. Vor dem ersten Messwert müssen der endgültige Programmstand, die Datenidentität und das Siegel im Projekt feststehen. Ich habe kein Siegel erzeugt, keine Programme für den Versuch ausgeführt und keine Leistungsdaten erhoben. [E0 · NEU-HIER · P0]

## 1. Welcher Auftrag wird verglichen?

Ein Datenagent erhält Rechnungspositionen und eine fertige Tabelle Y. Für jedes Artikelpaar soll sie die Zahl der Rechnungen enthalten, in denen beide Artikel vorkommen. Der Agent soll genau eine Antwort geben. Stimmen alle Zellen und die Artikelzuordnung? Ausgaben sind `ANNEHMEN`, `ABLEHNEN` oder bei einem technischen Problem `ABBRUCH`. Es gibt keinen Reparaturauftrag. Eine falsche Annahme darf pro fest vorgelegter Tabelle höchstens Wahrscheinlichkeit 2^−40 haben. Richtige Tabellen dürfen nie wegen des Zufallstests abgelehnt werden.

**Zwei getrennte Fragen** [E0 · NEU-HIER · P0]

1. Spart die Prüfung eines vorliegenden Ergebnisses gegenüber dem schnellsten der exakten Vergleiche A/B mindestens 10 % der Gesamtzeit?
2. Spart ein Verfahren mit Primzahl gegenüber A, B **und** allen drei Prüfern ohne Primzahl mindestens 10 % der Gesamtzeit? Wie fällt speziell F im Vergleich mit G aus?

Dies prüft einen Teil von H-001 für eine konkrete Aufgabenklasse. Die Rangfolge der drei Mechanismen, H-002, die Erzeugung einer fehlenden Tabelle und eine fehlerfreie Zusage für Zufallsprüfer sind nicht Gegenstand dieses Versuchs.

## 2. Eingaben und Referenz

**Datenquelle.** Chen, D. (2015), [Online Retail, UCI 352](https://doi.org/10.24432/C5BW33), Datei `Online Retail.xlsx`. UCI führt 541 909 Datenzeilen. Diese Zahl ist eine Quellenangabe, keine eigene Zählung. [E0 · BEKANNT · P0]

**Datenregel** [E0 · NEU-HIER · P0]

- Erste Tabelle der Arbeitsmappe, Überschriften `InvoiceNo`, `StockCode`, `Quantity`. Leerzeichen an beiden Enden von Kennungen entfernen. Textkennungen einschließlich führender Nullen und Groß-/Kleinschreibung erhalten. Numerische ganzzahlige Kennungen als Dezimalziffern ohne Nachkommastellen darstellen. Unklare Typen und mehrdeutige Spalten führen zum Abbruch.
- Leere Rechnungs- oder Artikelnummern, fehlende Mengen, Stornos mit Rechnungspräfix C oder c und Mengen ≤ 0 ausschließen. Alle übrigen Artikelcodes einschließen. Ein Artikel zählt pro Rechnung einmal, unabhängig von seiner Menge oder doppelten Zeilen. Anzahl ausgeschlossener Zeilen nach der ersten zutreffenden Regel protokollieren.
- n = Anzahl nichtleerer Rechnungen, q = Anzahl unterschiedlicher Artikel. Rechnungen und Artikel nach UTF-8-Bytes sortieren. X ist die binäre n×q-Matrix der Anwesenheit. Die korrekte Tabelle ist T = XᵀX, einschließlich der Diagonale. Für diesen Plan gilt 1 ≤ n < 2^20 und 4 ≤ q < 2^20, damit auch K2 definiert ist. Bei Verletzung lautet das Ergebnis GRENZE.
- Y hat einen fest definierten Aufbau. Auf die 4 ASCII-Bytes `ODY1` folgen q als vorzeichenlose 32-Bit-Zahl und q Artikelcodes mit je 32-Bit-Bytelänge und UTF-8-Bytes. Danach folgen q² vorzeichenlose 64-Bit-Werte in Zeilenreihenfolge. Alle Zahlen in Little Endian. Dieselbe Artikelliste bezeichnet beide Achsen. Abweichende Länge, Enddaten, abweichende Artikelreihenfolge, Werte > n oder fehlende Zellen führen zur Ablehnung. Vor der Speicherreservierung die Größen gegen X prüfen.
- Der Auftrag beginnt mit der lokalen Originalarbeitsmappe und der lokalen Y-Datei. Internetdownload und das Erstellen der bereits gelieferten Y-Datei sind außerhalb des Auftrags. Zur Messung liegt keine berechnete Referenz im Arbeitsspeicher der Prüfer. Die Eingaben bleiben bis Prozessende unveränderlich.

**Referenz getrennt erzeugen.** Nach Registrierung erstellt ein eigenständiges Referenzprogramm T durch Gruppierung eindeutiger Rechnung-Artikel-Paare und einen SQL-Selbstverbund über die Rechnungsnummer. Vor den Zeitreihen muss T zellenweise mit einer getrennt implementierten Bitmengenrechnung übereinstimmen, einschließlich der aus der Arbeitsmappe gewonnenen Kennungen. Beide Wege lesen die Quelldaten separat. Gemeinsame fachliche Filterregeln bleiben eine Abhängigkeit. Bei Abweichung keine Wertung. [E0 · NEU-HIER · P0]

## 3. Fest vereinbarte Programme und Varianten

**Zielversion der Spezifikation** `F01-E2/1.0`. Die folgenden Programmnamen bezeichnen geplante Komponenten. Die Implementierung liegt dieser Festlegung nicht bei. Vor der Versiegelung müssen alle vier Komponenten mit Git-Commit und vollständigen Bibliotheks- und Buildversionen in einem Ausführungsmanifest fixiert werden. [E0 · NEU-HIER · P0]

| Komponente | Aufgabe |
|---|---|
| `referenz` | Unabhängige Wahrheitstabelle, Eingabefälle und Sollentscheidungen |
| `pruefer` | Gemeinsamer Leser und sieben austauschbare Verfahren A–G |
| `lauf` | Prozessstart, unabhängige Zufallsquellen, Ressourcenmessung und Rohprotokoll |
| `auswertung` | Eingabevalidierung, Paarvergleiche und Entscheidung nach §6 |

Für alle Varianten gelten dieselbe Hardware, ein fest zugeordneter physischer Kern, ein Thread, derselbe optimierte Build und dieselben gemeinsamen Leser. Jede Variante darf identische günstige Vorprüfungen nutzen. Der gemeinsame Teil prüft Dateiformat, Artikel, Wertebereich, Diagonale, Symmetrie und die Obergrenze Yᵢⱼ ≤ min(Yᵢᵢ,Yⱼⱼ). Jede Ablehnung darf sofort erfolgen. Jede Variante muss annehmen oder ablehnen, ohne auf die Referenzdatei zuzugreifen.

| ID | Rechenweg | Festgelegte Ausführung |
|---|---|---|
| A | Exakte Neuberechnung | Für jede Rechnung alle verschiedenen ungeordneten Paare der enthaltenen Artikel zählen, einschließlich Selbstpaaren. Kompakte obere Dreieckstabelle mit 32-Bit-Zählern. Früh ablehnen, sobald ein Zähler Y übersteigt. Am Ende alle Zähler vergleichen. |
| B | Exakte Bitmengen | Bitmenge der Rechnungen je Artikel erstellen. Besetzte 64-Bit-Wörter indizieren. Für jedes Paar die gesetzten Bits der Schnittmenge zählen. Je Paar über das kürzere Verzeichnis oder direkt über alle Wörter gehen, je nachdem ob die kürzere Liste weniger als die Hälfte der Wörter umfasst. Beim ersten Unterschied ablehnen. |
| C | Exakte Zufallsprüfung | Ganzzahlige Summen und Produkte mit hinreichend breitem Akkumulator, z. B. 128 Bit, ohne Reduktion. |
| D | Zufällige Primzahl | Gleichverteilte Wahl aus den 16 größten Primzahlen strikt zwischen 2^60 und 2^61−1. Liste vorab unabhängig auf Primalität und Auswahl prüfen und im Manifest festhalten. Tabellenzugriff, Ziehung und alle laufenden Reduktionen zählen zur Laufzeit. |
| E | Zweierpotenz | Arithmetik modulo 2^64 mit definiertem vorzeichenlosem Überlauf. |
| F | Feste Primzahl | m = 2^61−1. Spezialisierte Reduktion zulässig. |
| G | Fester zusammengesetzter Modul | m = 2^61−5. Gleiche Bitbreite wie F, ebenfalls dicht unter einer Zweierpotenz. Spezialisierte Reduktion zulässig. |

**Warum G?** 2^61 ≡ 2 modulo 3 und 5 ≡ 2 modulo 3. Daher ist 2^61−5 durch 3 teilbar und größer als 3. Bei F und G kann ein hoher 61-Bit-Block mit dem Faktor 1 beziehungsweise 5 zurückgeführt werden. F gegen G vergleicht zwei konkrete Implementierungen. Ein Unterschied allein isoliert die Ursache „prim“ nicht, da auch die Reduktionskosten verschieden sein können. [E3 · NEU-HIER · P0] für die Rechnung, [E0 · NEU-HIER · P0] für die Einordnung.

## 4. Fehlerbudget für die gesamte Tabelle

C–G verwenden je Auftrag **eine** Prüfung Yr = Xᵀ(Xr). Für D–G werden beide Seiten im jeweiligen Restklassenring berechnet. Der vollständige Vektorvergleich ist erforderlich. Nach Fixierung der Eingaben frische, voneinander unabhängige, gleichverteilte 40-Bit-Zahlen rⱼ aus {0,…,2^40−1} ziehen. Gleiche Verteilung für alle Verfahren. Keine veröffentlichten oder wiederverwendeten Vektoren. Die Wahl von D erfolgt unabhängig. Eine Zufallskomponente aus fünf gleichverteilten Bytes lesen. Für die Auswahl in D vier unabhängige Zusatzbits verwenden. Laufzeit des Zufallsbezugs mitrechnen. Die verwendeten Vektoren und Modulindizes erst nach unveränderlicher Eingabefixierung für die spätere Reproduktion sichern. Ein Replay ist keine unabhängige Wiederholung.

**Herleitung** [E3 · NEU-HIER · P0 · unter den Voraussetzungen in §§2–4]  
Für Y ≠ T existiert in einer fehlerhaften Zeile von Y−T ein Koeffizient a mit 0 < |a| ≤ n < 2^20. Halte alle anderen Zufallskoordinaten fest. Wenn u und v zwei verschiedene passende Werte wären, müsste a(u−v) verschwinden, exakt oder modulo m. Das ist unmöglich, weil 0 < |a(u−v)| < 2^60 ≤ m. Folglich ist höchstens einer von 2^40 Werten passend. Das Bestehen der gesamten Prüfung setzt das Bestehen dieser einen Zeile voraus. Die Wahrscheinlichkeit einer falschen Annahme ist also höchstens 2^−40 je Auftrag, auch bedingt auf jeden möglichen Modul in D. Kein Faktor q ist erforderlich. Bei Y = T gilt die Gleichung stets. Die beiden exakten Seiten sind jeweils kleiner als nq·2^40 < 2^80. A und B haben unter fehlerfreier Ausführung Fehlerwahrscheinlichkeit null.

**Grenze.** Das Risiko gilt für eine vorab fixierte Eingabe bei korrekten Leseroutinen, unabhängigen Zufallswerten und korrekter Arithmetik. Die praktische Zufallsquelle modelliert die Gleichverteilung. Bei L Aufträgen ist L·2^−40 eine obere Schranke für mindestens eine falsche Annahme, sofern die Voraussetzungen je Auftrag erfüllt sind. Für Anforderungen ohne jedes Restrisiko sind nur A und B zugelassen. [E3 · NEU-HIER · P0 · unter den genannten Voraussetzungen]

## 5. Fälle und Ablauf

**Hauptfall K0.** Y = T, alle Produkte und Rechnungen nach §2. Die Tabelle liegt bereits vor, im jeweiligen Prüfer gibt es keinen früheren Lauf und keinen vorberechneten Ergebniscache. Nur K0 entscheidet den Zeitvorteil für korrekte Lieferungen. Eine Aussage über einen realen Fehlermix erfordert dessen gesonderte Festlegung.

**Gegenfälle.** Jede Mutation beginnt mit einer frischen Kopie von T. Bei Schleifen gilt aufsteigende lexikografische Indexreihenfolge. Für Paare gilt i < j, für Änderungen außerhalb der Diagonale immer auch die gespiegelte Zelle ändern, außer bei K4. Für K1–K3 bleiben die Werte zwischen 0 und dem Minimum der zugehörigen Diagonalwerte. Fehlt ein zulässiger Fall, ist das dokumentierte Ergebnis für die beanspruchte Robustheit GRENZE. Er wird nicht durch einen leichteren Fall ersetzt.

| Fall | Eingriff | Erwartung |
|---|---|---|
| K1 | Aus der sortierten Liste aller zulässigen Änderungen um −1 oder +1 an einem Paar gleichverteilt eine auswählen. Die Fallauswahl einmal für alle Verfahren vor den Prüfrunden einfrieren. | Falsche Tabelle ablehnen |
| K2 | Vier verschiedene Indizes i,j,k,l suchen. Beim ersten zulässigen Tupel (i,j) und (k,l) um 1 erhöhen, (i,k) und (j,l) um 1 senken. | Ablehnung trotz unveränderter Diagonale, Symmetrie und Zeilensummen |
| K3 | Für t von 19 bis 0 absteigen und die erste zulässige Paaränderung um ±2^t wählen. Bei Gleichstand zuerst das kleinere Paar und dann das Minuszeichen. | Falsche Tabelle ablehnen, t protokollieren |
| K4 | Nur eine Richtung des Paares (1,2) um 1 erhöhen, Indizes ab 1. | Vorprüfung lehnt ab |
| K5 | Ersten Diagonalwert durch n+1 ersetzen. Zusätzlich getrennte Dateien mit fehlendem letzten Byte und mit falsch beschrifteter erster Spalte erzeugen. | Vorprüfung lehnt alle ab |
| K6 | In separaten **Komponententests** ohne Dateiformat und Bereichsfilter eine einzelne Differenz 2^64, F·2^64 bzw. G·2^64 mit einer beliebig genauen Rechnung vergleichen. F und G stehen hier für ihre Modulwerte. | Direkter Restvergleich übersieht genau durch seinen Modul teilbare Fehler. Keine Wertung als Warenkorbfall |

K6 prüft ausschließlich den direkten Restvergleich aus O-004. Ein Wert 2^64 ist im Tabellenformat nicht als einzelner Zellenwert darstellbar. Vor dem Prüfer darf kein unzulässiger Wert stillschweigend gekürzt werden. Das Fehlen von Fehlannahmen im Test liefert keinen empirischen Nachweis für 2^−40.

**Ausführung nach Versiegelung** [E0 · NEU-HIER · P0]

1. Referenz und Gegenfälle herstellen, ihre Hashes, die zufällige Wahl in K1 und die Sollentscheidungen vor der ersten Prüferziehung protokollieren. K0–K5 je Verfahren mit den funktionalen Sollwerten abgleichen. K6 getrennt prüfen. Ein unerwartetes Resultat sperrt die positive Wertung bis zur Klärung. Keinen Fehlschlag durch Wiederholen entfernen.
2. Für den Hauptfall K0 genau 14 gepaarte Blöcke mit je einem frischen Prozess pro Variante. Blöcke 1–7 sind die sieben Linksrotationen von A B C D E F G, beginnend bei Rotation null. Blöcke 8–14 kehren jeweils die Reihenfolge der zugehörigen ersten sieben Blöcke um. Für alle Verfahren dieselben lokalen Dateien. Vor jedem Block beide Dateien einmal sequenziell in den Betriebssystemcache lesen. Das ist der definierte Startzustand. Jeder Prüfer muss im eigenen Lauf nochmals vom Dateipfad lesen und parsen.
3. K1–K3 anschließend je einmal pro Variante in den Reihenfolgen der Blöcke 1–3 als Diagnosen erfassen. K4–K6 bleiben Funktionstests. Keine Beimischung dieser Fälle in die K0-Mediane, kein Urteil zur Geschwindigkeit fehlerhafter Lieferungen. Keine adaptiven Zusatzläufe, keine Ausreißerentfernung.
4. Bei Ausfall des Messgeräts nur die betroffene Messgröße als fehlend markieren. Bei unvollständigen Zeitblöcken, geänderter Software, Abbruch, Speicherfehler, unerwarteten Entscheidungen oder unvollständigen Pflichtfällen das Problem und alle Rohdaten erhalten. Kein nachträglicher Austausch des Vergleichsverfahrens.

## 6. Messgrößen und vorab bestimmte Entscheidung

**Zeit.** Primär ist die monotone Wandzeit in Nanosekunden vom Startaufruf des Prüferprozesses bis zu dessen Ende einschließlich Rückgabe des Urteils. Dazu gehören Programmstart, Datei-I/O, Parsing, Filterung, Zuordnung, Vorprüfungen, Konvertierungen, Zufall, Berechnung, Vergleich und alle intern notwendigen Wiederholungen. Reine Rechenzeit nur zusätzlich berichten. Kein Abzug gemeinsamer Kosten.

**Speicher und Energie.** Prozessspitze des residenten Speichers in MiB sowie CPU-Zeit in Sekunden je Auftrag ausweisen. Für Energie vorab Gerät, Domäne, Abtastrate, Auflösung und Zählerüberläufe dokumentieren. Joule im selben Zeitfenster messen. Keine Ableitung aus Laufzeit oder Nennleistung. Bei fehlender oder unzureichender Auflösung GRENZE für Energie. CPU-Paketenergie und Gesamtgerät getrennt benennen. Für Energie dieselbe Paarregel wie für Zeit anwenden, aber nur bei 14 vollständigen positiven Messpaaren einer vergleichbaren Domäne. Eine Zeitersparnis allein trägt keine Energieaussage.

**Paarregel.** Für Kandidat V und Gegner R sei sᵢ = 1 − Zeit(V,i)/Zeit(R,i). Über alle 14 K0-Blöcke den Median der einzelnen sᵢ bilden, bei gerader Zahl das arithmetische Mittel der beiden mittleren Werte. Die Zahl der strikten Siege ist die Zahl der sᵢ > 0. Gleichstände zählen nicht als Siege. Alle Vergleiche vor Rundung auswerten. Diese Kriterien sind praktische Entscheidungsschwellen ohne inferenzstatistischen Anspruch.

| Entscheidung | Vorab festgelegte Regel |
|---|---|
| Vorteil V gegenüber R | Median sᵢ ≥ 0,10 und mindestens 11 von 14 strikte Siege. |
| Nachteil V gegenüber R | Dieselbe Vorteilsregel mit vertauschten Rollen. |
| GRENZE | Keine Richtung erfüllt die Regel, oder zuverlässige Auswertung ist nicht möglich. |
| Teilfrage 1 dafür | Ein und dieselbe Variante aus C–G schlägt sowohl A als auch B. |
| Teilfrage 1 dagegen | Für jede Variante aus C–G ist mindestens eine der beiden exakten Varianten nach der Paarregel überlegen. |
| Teilfrage 2 dafür | Ein und dieselbe Variante aus D,F schlägt A,B,C,E,G jeweils nach der Paarregel. |
| Teilfrage 2 dagegen | Sowohl D als auch F unterliegen jeweils mindestens einer Variante aus C,E,G. |
| Alle übrigen Kombinationen | GRENZE für die betreffende Teilfrage. Alle Einzelvergleiche offenlegen. |

**Sperren.** Unvollständige Pflichtfälle, ein falscher Entscheid oder eine unvollständige Zeitreihe führen für die Gesamtwertung zu GRENZE. Eine Zufallskollision getrennt von einem Implementierungsfehler untersuchen. Die theoretische Fehlerobergrenze folgt aus §4 und wird durch die paarweisen Zeiten nicht getestet. Alle Rohdaten bleiben erhalten. Bei einer Änderung nach der Versiegelung endet die Serie mit dokumentierter Abweichung. Für einen geänderten Versuch ist eine getrennte Festlegung erforderlich.

**Grenze des Vergleichs.** A und B sind zwei starke direkte Verfahren für einen einmaligen Auftrag. Ein bereits vorhandener, vertrauenswürdiger Ergebniscache ändert die Aufgabe. Die Tabelle absichtlich neu zu erzeugen und dann zusätzlich zu prüfen wäre ebenfalls ein anderer Auftrag. Der Vergleich entscheidet weder die allgemeine Überlegenheit von Primzahlen noch die Patentfähigkeit eines Verfahrens. [E0 · NEU-HIER · P0]

## 7. Bindung und Prüfprotokoll

**Vor der ersten Messung.** Das Ausführungsmanifest erhält die Kennung `F01-E2/1.0`, die SHA-256-Werte der unveränderten Arbeitsmappe und der vier Programme, Git-Commit, Rechner, Betriebssystem, Buildoptionen, Abhängigkeiten, Kernaffinität, Zufallsquelle, Primzahlliste samt Prüfbeleg, Uhr und Messgeräte. Vor dem Siegel dürfen die Eingabedatei identifiziert und die Programme erstellt werden. Keine Zeitproben oder Leistungsoptimierung anhand von Versuchsergebnissen. Der Programmstand wird zusammen mit dem Manifest festgeschrieben. Den Hash des Manifests in die private Festlegung aufnehmen. Anschließend die Festlegung mit dem Odysseus-Werkzeug versiegeln und nur das öffentliche Siegel mit Logbucheintrag und freigegebenem Methodenstand hochladen. Klartext und Salz bleiben bis zur Aufdeckung privat. Ein zweiter Agent erhält zur Durchführung nur Plan, Programme, Manifest und öffentliches Siegel.

**Rohdaten.** Eine Zeile je Aufruf mit Versuch, Fall, Block, Position, Variante, Eingabe- und Buildkennung, erwartetem und tatsächlichem Urteil, Exitcode, Zeit, CPU-Zeit, Speicherspitze, Joule und Domäne oder Fehlgrund, Anzahl der Runden, Referenz auf Zufallsprotokoll und Abweichungen. Bei der Auswertung alle Paarquotienten, Mediane, Siege und negativen Ergebnisse erhalten.

**Pflichtfragen nach der Aufdeckung.** Waren X, Artikelordnung und Grenzen korrekt? Welche Gegenfälle hätten einen scheinbaren Erfolg erklärt? Welches Hilfsobjekt, etwa der Vektor, die Bitmengen oder die vorberechnete Liste, hat welche Kosten verursacht? [E0 · NEU-HIER · P0]

**Lesestand.** Die Arbeitsmappe wurde nicht geöffnet. Die Quelle für den Aufbau der Zufallsprüfung ist [Freivalds 1979, §3, Satz 3](https://doi.org/10.1007/3-540-09526-8_5). Der Beweis in §4 behandelt die hier festgelegten Wertebereiche. Seine Kennzeichnung NEU-HIER bezieht sich allein auf die Herleitung für das Projekt. [E0 · NEU-HIER · P0]
