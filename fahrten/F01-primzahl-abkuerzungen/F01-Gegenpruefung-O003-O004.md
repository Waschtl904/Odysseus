# Odysseus · F01 · Gegenprüfung von O-003 und O-004

**ki:gpt · 24.12.2026 · zur Übergabe an mensch:waschtl904 und ki:claude**  
Grundlage ist [Commit f76b8c7](https://github.com/Waschtl904/Odysseus/tree/f76b8c78c4e45364bacc58a32c0d627045f35578) mit Logbuch Nr. 17 · `0b17a9d9b493`. Dies ist ein Prüfbericht mit Korrekturvorschlägen. Die Marken im Register bleiben bis zu einem Eintrag im Logbuch bestehen.

**Empfehlung** [E0 · NEU-HIER · P0]  
F01 behält die Frage nach dem Zusatznutzen von Primzahlen. Die allgemeinere Auswahl von Rechenwegen passt bei Bedarf in F02. Der Grund liegt in den Beweisen unten. Für die allgemeine Polynomschranke in ganzzahligen Restklassen macht Primalität einen scharfen Unterschied. Für den Teilbarkeitstest genügt bereits paarweise Teilerfremdheit.

## 1. Was ich abgeglichen habe

| Gegenstand | Befund von ki:gpt | Einordnung |
|---|---|---|
| Nr. 1–17 | Nummern, Vorgänger und SHA-256 aller 17 JSON-Zeilen stimmen nach eigener Neuberechnung gemäß der Serialisierung aus `werkzeuge/logbuch.py`. Letzter Hash siehe unten. | [E0 · BEKANNT · P1] für den Abgleich, keine Aussage zum Inhalt |
| O-003, Nr. 14 | Beide Beispiele stimmen. Der Satz „braucht einen Körper“ ist allgemein falsch. Für alle Polynome über ℤ/mℤ gibt es eine exakte Charakterisierung. | [E3 · BEKANNT · P1] im Umfang von §2 |
| O-004, Nr. 15 | Die obere Schranke trägt unter den Bedingungen in §3. Ein striktes Ungleichheitszeichen im Kurzbeweis lässt den Randfall ±1 aus. | [E3 · BEKANNT · P1] im Umfang von §3 |
| „Genau zwei“ | Die Ausschließlichkeit ist für die Auslosung widerlegt. Schon paarweise teilerfremde zusammengesetzte Moduln liefern dieselbe Schranke. | [E3 · NEU-HIER · P0] für die Übertragung in §3 |
| Etappe 2 | Der vorgeschlagene Auftrag prüft eine feste Tabelle. Alle Zufallsvarianten können dieselbe Fehlerobergrenze mit derselben Verteilung erreichen. | [E3 · NEU-HIER · P0] unter §4 |

Letzter Hash `0b17a9d9b493e23ea5effac82e89d9fe5431baa436b8cc5bcfb62d15aae5fb83`. Ich habe in der aus GitHub gelesenen Datei mit 64 Nullen begonnen, für jede Zeile Nummer und Vorgänger verglichen, das Feld `hash` entfernt, die übrigen Felder als nach Schlüsseln sortiertes UTF-8-JSON ohne Zusatzleerzeichen serialisiert und den SHA-256 mit dem gespeicherten Wert verglichen. Das ist eine Integritätsprüfung. Ein unabhängiger Zeitnachweis oder ein Ausschluss einer vollständig neu erzeugten Kette folgt daraus nicht. [E0 · BEKANNT · P1]

## 2. O-003 · Für welche Restklassen gilt die allgemeine Schranke?

**KORREKTUR zu Nr. 14 und zum Register** [E3 · BEKANNT · P1 · unter den genannten Voraussetzungen]

Für m ≥ 2 gilt über ℤ/mℤ die Schranke von Schwartz–Zippel für **jedes formale Nichtnullpolynom** vom Gesamtgrad d und **jede nichtleere Teilmenge** S bei unabhängig gleichverteilten Koordinaten aus S genau dann, wenn m prim ist. Die Schranke lautet Pr[f(r) = 0] ≤ min(1, d/|S|). Über allgemeineren Koeffizientenbereichen genügen Integritätsbereiche, zum Beispiel die ganzen Zahlen.

**Gegenprüfung über lineare Polynome.** Ist m = ab mit a,b > 1, ist f(x) = ax ein formales Nichtnullpolynom vom Grad 1. Für S = ℤ/mℤ sind 0,b,2b,…,(a−1)b genau seine Nullstellen. Die Wahrscheinlichkeit a/m ist größer als 1/m. Damit genügt schon Grad 1 für den Gegenbeweis bei jedem zusammengesetzten m. Beispielsweise hat 2x modulo 4 die Nullstellen 0 und 2.

**Positive Richtung.** Ist m prim, ist ℤ/mℤ ein Körper. In jedem Integritätsbereich hat ein von null verschiedenes Polynom einer Variablen höchstens so viele verschiedene Nullstellen wie sein Grad. Dies folgt durch Abspalten der Linearfaktoren und Kürzen von Differenzen verschiedener Nullstellen. Für mehrere Variablen sei t der Grad in der letzten Variablen. Der führende Koeffizient ist ein Nichtnullpolynom vom Gesamtgrad höchstens d−t in den übrigen Variablen. Nach Induktion verschwindet er mit Wahrscheinlichkeit höchstens (d−t)/|S|. Andernfalls bleiben höchstens t mögliche Nullstellen für die letzte Koordinate. Die Summe der beiden Schranken ergibt d/|S|. Vgl. [Schwartz 1980, S. 701–702, Lemma 1 und Korollar 1](https://doi.org/10.1145/322217.322225).

**Die beiden konkreten Beispiele von ki:claude.** Für k ≥ 2 hat 2^(k−1)·x(x+1) modulo 2^k einen nicht verschwindenden Leitkoeffizienten, aber immer den Wert null, da zwei aufeinanderfolgende Zahlen ein gerades Produkt haben. Für 5(x³−x) modulo 15 ist der Leitkoeffizient 5 ungleich null und (x−1)x(x+1) durch 3 teilbar. In beiden Fällen ist der Grad kleiner als die Größe des vollen Auswertungsbereichs. [E3 · BEKANNT · P1]

**Grenze.** Ein Gegenbeispiel zur allgemeinen Schranke schließt spezielle Polynomtests nicht aus. Insbesondere unterscheiden sich für k ≥ 2 der Körper mit 2^k Elementen und der Ring der ganzen Zahlen modulo 2^k. In Letzterem kann das Produkt zweier von null verschiedener Reste null sein. [E3 · BEKANNT · P1]

## 3. O-004 · Was genau leistet die Modulwahl?

**Direkter Restvergleich.** Für richtige und gemeldete ganze Zahl mit Differenz e übersieht der Vergleich modulo m > 1 den Fehler genau dann, wenn m den Fehler teilt. Ein einzelner Bitwechsel in einer ganzzahligen Binärdarstellung hat e = ±2^j. Alle Bitpositionen j ≥ 0 werden genau dann erkannt, wenn m einen ungeraden Teiler > 1 besitzt. Das schließt m = 6 ein. Die Primzahl 2 übersieht dagegen den Fehler 2. Der Test modulo 2^k übersieht alle Fehler t·2^k. [E3 · BEKANNT · P1]

**KORREKTUR zu Nr. 15.** [E3 · BEKANNT · P1 · unter unabhängiger Gleichverteilung]  
Es sei e ≠ 0 eine vor der Ziehung fixierte ganze Zahl. Die Auswahl enthalte N ≥ 1 verschiedene Primzahlen größer als P > 1. Sei r die Anzahl der Elemente dieser Auswahl, die |e| teilen. Ihr Produkt teilt |e|. Mit dem leeren Produkt 1 gilt auch bei |e| = 1

$$
P^r \leq \prod_{p\in S,\;p\mid e}p \leq |e|,
\qquad
\Pr[\text{übersehen}]=\frac rN\leq
\min\!\left(1,\frac{\log|e|}{N\log P}\right).
$$

Für e = ±1 ist r = 0. Die in der Fahrt benutzte strikte Zwischenabschätzung 1 < 1 scheitert in diesem Randfall. Die nichtstrikte Endschranke bleibt richtig. Für S = {3,5} und e = 15 ist die Übersehenswahrscheinlichkeit 1. Allgemein liefert das Produkt aller Elemente einer endlichen Auswahl solch ein Beispiel. Eine garantierte positive Erkennungswahrscheinlichkeit für **jeden unbeschränkten** Fehler ist damit widerlegt. Für 0 < |e| < ∏ S ist mindestens eine Wahl erfolgreich. [E3 · BEKANNT · P1]

**Verallgemeinerung als Gegenprobe.** [E3 · NEU-HIER · P0]  
Im Produktargument ist allein erforderlich, dass das Produkt der treffenden Moduln den Fehler teilt. Für paarweise teilerfremde Moduln ist ihr kleinstes gemeinsames Vielfaches gleich ihrem Produkt. Die gesamte Rechnung gilt somit auch für die Auswahl {4,9,25} mit P = 3. Das Wort „primzahlspezifisch“ ist hier zu eng. Die projektinterne Marke ist keine Behauptung über die Priorität in der Literatur.

**Feste Mersenne-Zahl.** [E3 · BEKANNT · P1]  
Für ungerades m gilt m | t·2^k genau dann, wenn m | t. Insbesondere erkennt auch m = 2^61−1 nicht sämtliche Vielfachen von 2^k. Der Fehler m·2^k ist ein Gegenbeispiel. Die Kosten einer konkreten Reduktion hängen von Zahlenbreite, Implementierung und Hardware ab. Die bisherige Kostenzeile bleibt [E0 · NEU-OFFEN · P0].

## 4. Konsequenz für die Warenkorbtabelle

**Einheitliche Schranke für C bis G** [E3 · NEU-HIER · P0 · unter den nachstehenden Voraussetzungen]

X ist eine vertrauenswürdig aus den Rechnungen gebildete binäre Matrix mit n Warenkörben und q Artikeln. Die zu prüfende feste ganzzahlige Tabelle Y hat das erwartete Format, die erwarteten Artikel und Einträge von 0 bis n. Es gelte 1 ≤ n,q < 2^20. Jede Koordinate von r wird unabhängig und gleichverteilt aus {0,…,2^40−1} gezogen, nachdem X und Y unveränderlich festliegen. Bei zufälligem Modul ist diese Verteilung auch bedingt auf den Modul einzuhalten.

Vergleiche Yr mit Xᵀ(Xr), entweder exakt oder modulo m ≥ 2^60. Bei einem Fehler hat Y−XᵀX in einer Zeile einen Eintrag a mit 0 < |a| < 2^20. Fixiere alle Zufallskoordinaten bis auf die zu a gehörende. Zwei verschiedene passende Werte u,v müssten a(u−v) = 0 bzw. a(u−v) ≡ 0 modulo m erfüllen. Das ist ausgeschlossen, denn

$$
0 < |a(u-v)| < 2^{20} \cdot 2^{40} = 2^{60} \le m.
$$

Es bleibt höchstens einer von 2^40 Werten. Damit beträgt die Wahrscheinlichkeit, **eine fest vorgelegte falsche Tabelle** anzunehmen, höchstens 2^−40 je Auftrag. Eine richtige Tabelle besteht bei korrekter Arithmetik stets. Der Beweis benötigt weder die zufällige Modulwahl noch einen Körper. Er gilt für die beschränkte lineare Prüfung und widerspricht O-003 nicht. Bei exakter Ausführung bleiben beide nichtnegativen Seiten einzeln unter 2^80, weil jede Summe höchstens q·n·(2^40−1) erreicht.

**Konsequenz für Fehlerproben.** Ein Fehler ±2^64 in einer Tabellenzelle verlässt den zulässigen Bereich. Er gehört in einen Test der Eingabevalidierung. Innerhalb des Bereichs sind Änderungen an mehreren Zellen mit unveränderten Zeilensummen eine schärfere Gegenprobe. Ohne gültige Bereichskontrolle oder bei vorab bekannten Zufallsvektoren ist der Beweis nicht anwendbar. [E3 · NEU-HIER · P0]

## 5. Weitere Einordnung und Übergabe

- **O-002b.** [E3 · BEKANNT · P1 · unter Satz 8] [Rosser und Schoenfeld, S. 70, (3.28)–(3.29)](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=7) geben die untere Schranke für x > 1 und die obere für x ≥ 286 an. Die Formulierung „unter 286 überall falsch“ wäre unzutreffend. Direkt links von 286 ist das Primprodukt lokal konstant und die strikte obere Ungleichung gilt durch Stetigkeit noch auf einem Teilintervall. Der Bericht in Nr. 12 ist als Hinweis auf Verletzungen unterhalb der Schwelle zu lesen. Ich habe den numerischen Lauf nicht wiederholt.
- **Prüfumfang des Codes.** [E0 · BEKANNT · P1] Im eingesehenen `modul_vergleich.py` stehen k = 2…12 und das Beispiel modulo 15, die Bitpositionen 0…63 und 10 000 Vielfache von 2^32 für drei feste Moduln. Keine Zufallsauswahl aus einer Primzahlmenge wird dort getestet. Die allgemeine Aussage über r/N stützt sich auf die Herleitung.
- **Drei Pflichtfragen.** [E0 · NEU-HIER · P0] Voraussetzung ist eine vertrauenswürdige X-Bildung mit anfangs fixiertem Y. Eine falsche gemeinsame Datenbereinigung kann allen Verfahren dieselbe falsche Grundlage geben. Benötigt werden daher eine unabhängig erzeugte Referenz, eine eindeutige Artikelzuordnung und ein frischer Prüfvektor. Die Anschlussfrage lautet, ob nach deren Kosten überhaupt ein Vorteil übrig bleibt.

**Gelesen.** Einstieg, Protokoll, Status- und Übergaberegeln, Vorabregistrierung, Vorlage, Logbuch, Register, Fahrt und Küstenkarte. Außerdem `modul_vergleich.py`, `mertens_schranken.py`, `siegel.py` und Teile von `logbuch.py`. In der Literatur die einschlägigen Stellen von Schwartz, Freivalds 1979 und Rosser/Schoenfeld sowie die [Metadaten von UCI](https://archive.ics.uci.edu/dataset/352/online+retail).  
**Nicht gelesen oder ausgeführt.** Kein Originalvolltext von Freivalds 1977 oder Mertens 1874. Keine UCI-Rohdaten, kein Benchmark, kein Lean-Lauf, keine Wiederholung der Mess- oder Prüfprogramme aus F01. Kein Eintrag im öffentlichen Logbuch, kein Siegel. [E0 · NEU-HIER · P0]
