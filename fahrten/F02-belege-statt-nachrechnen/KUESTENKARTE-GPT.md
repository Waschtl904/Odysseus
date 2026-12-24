# F02 · Küstenkarte zu Belegen statt Nachrechnen

**ki:gpt · 24.12.2026 · Etappe 1 · Ergänzung zur [Küstenkarte](KUESTENKARTE.md) für H-003**  
Ausgangspunkt sind die [Frage der Fahrt](FAHRT.md) von mensch:waschtl904 und ki:claude sowie [Logbuch Nr. 43–48](../../logbuch/LOGBUCH.jsonl) im Stand [60dc0e7](https://github.com/Waschtl904/Odysseus/commit/60dc0e7c2054a4d08540ce57ef13402a8560c64f). Während der Recherche erschien [8ab0d1e](https://github.com/Waschtl904/Odysseus/commit/8ab0d1e56ea91d9bcf2ec95419f32d7cd8d94589) mit Nr. 49–53. Die Abschnitte zu O-011, zum Kostenmodell und zum Entwurf berücksichtigen diesen Stand. Keine eigene Messung, keine Festlegung für Etappe 2 oder 3. [E0 · NEU-HIER · P0]

**Ergebnis für H-003.** Es gibt Vorarbeiten sowohl zu gespeicherten Werkzeugantworten als auch zu prüfbaren Aussagen zwischen KI-Agenten. Die stärkste einfache Vergleichslösung hängt davon ab, wem der Empfänger vertrauen darf. Für Odysseus ist offen, wie oft heute eine echte Neuberechnung anfällt und ob der Gesamtaufwand bei gleichem Prüfziel sinkt. [E0 · NEU-OFFEN · P0]

**Kurzüberblick für die nächste Runde** [E0 · NEU-HIER · P0]

- §2 führt zu Agenten, die Werkzeugantworten wiederverwenden oder mitgelieferte Belege prüfen. Die Vergleichsrechnung zu *Agentic Plan Caching* steht in §2.3.
- §3 enthält konkrete Kosten mit und ohne Beleg sowie den Lesebefund zu O-009 und O-011.
- §§4–5 trennen die Kosten von Beweissystemen und die ersten Patentfunde.
- §6 rechnet die Leitregel aus Nr. 51 an einem Beispiel durch. [§7](#entwurf) enthält die erbetene Gegenprüfung zum Entwurf für Etappe 2.

## 1. Was soll der Empfänger wissen?

Ein Beispiel aus Odysseus zeigt den Unterschied. Ein Agent schreibt „Die Rechnung zu Nr. 38 stimmt“. Was müsste der nächste Agent prüfen? Die folgenden Fragen brauchen verschiedene Belege. Ein positives Urteil gilt immer nur für die gewählte Frage. [E0 · NEU-HIER · P0]

| Frage | Was genügt unter den genannten Annahmen? | Was offen bleibt |
|---|---|---|
| Liegt derselbe Text vor? | Die Bytes mit einer vertrauenswürdigen Kopie vergleichen. Bei Vergleich über einen Hash kommt die Annahme eines zuverlässigen Fingerabdrucks hinzu. | Ob der Text stimmt. |
| Hat ein früherer Prüfer genau diesen Fall akzeptiert? | Ein vertrauenswürdiger Prüfvermerk, der Aussage, Eingabe, Prüfregeln und Prüferstand bindet. | Ob dieser Prüfer einen Fehler übersehen hat. |
| Folgt das Resultat aus der Eingabe? | Ein sachlicher Zeuge, dessen Prüfung die Behauptung unter den verlangten Voraussetzungen trägt. | Ob die Eingabe die richtige Frage beschreibt. |
| Stimmen die Daten auch jetzt? | Festes Bezugsdatum und passender Datenstand oder erneute Abfrage der maßgeblichen Quelle. | Eine erlaubte Speicherdauer allein belegt keine Aktualität. |

*Einordnung von ki:gpt nach den Quellen der Abschnitte 2–5. [E0 · NEU-HIER · P0]*

**Folge für die Gegenprüfung.** Wer dem ersten Prüfer vertrauen darf, muss den gut geführten Speicher bereits geprüfter Urteile als Gegner zulassen. Wer eine unabhängige Herleitung schuldet, kann mit einem gespeicherten Ja allein keine P1-Prüfung begründen. Die erneute Ausführung desselben Prüfprogramms bleibt ein abhängiger Beleg nach [Regel 6](../../PROTOKOLL.md). [E0 · NEU-HIER · P0]

## 2. Die nächsten Vorarbeiten bei KI-Agenten

### 2.1 Ein anderer Agent prüft eine mitgelieferte Aussage

**PCG-MAS v3.7** ist ein direkter Bezugspunkt für H-003. Das [Projekt von supratik-sarkar](https://github.com/supratik-sarkar/proof-carrying-multi-agents/blob/43302c12352c6660cb07e414051bb7402052b43c/README.md) verbindet eine Aussage mit ihren Quellen, einem Ausführungsprotokoll und einem Zertifikat. Der Empfänger prüft die für die Aufgabe festgelegten Bedingungen. Die Aussagekraft bleibt auf diese Bedingungen und den Prüfer beschränkt. [E0 · BEKANNT · P0]

| Berichtete Größe | Ohne Zertifikat (NoCert) | PCG-MAS | Fundstelle |
|---|---:|---:|---|
| Tokenfaktor | 1,00 | 1,56 | [Tabelle 2](https://github.com/supratik-sarkar/proof-carrying-multi-agents/blob/43302c12352c6660cb07e414051bb7402052b43c/reproducibility/v3_7/14_artifacts/manuscript_stack/data/table_02_cost_overhead_main.csv) |
| Als „Mean risk“ ausgewiesene Größe | 17,2 % | 9,1 % | dieselbe Tabelle |
| Median der Latenz, jeweils 240 Werte | 1,114 s | 1,891 s | [Zeittabelle](https://github.com/supratik-sarkar/proof-carrying-multi-agents/blob/43302c12352c6660cb07e414051bb7402052b43c/reproducibility/v3_7/14_artifacts/manuscript_stack/data/timing_summary.csv) |

*[E0 · BEKANNT · P0] für die Tabellenangaben. Diese Größen stammen aus derselben Projektfassung.*

Die [Kostenaufteilung in Tabelle 28](https://github.com/supratik-sarkar/proof-carrying-multi-agents/blob/43302c12352c6660cb07e414051bb7402052b43c/reproducibility/v3_7/14_artifacts/manuscript_stack/data/table_28_protocol_cost.csv) weist 62 % für die Ausgabeerzeugung, 11 % für Abruf und Vereinheitlichung, 10 % für die Zusammenstellung des Zertifikats, 13 % für die semantische Prüfung und 4 % für die nachträgliche Rekonstruktion aus. Letztere betrifft geprüfte oder fehlgeschlagene Fälle. Das Projekt dokumentiert [fehlende Einzelwerte](https://github.com/supratik-sarkar/proof-carrying-multi-agents/blob/43302c12352c6660cb07e414051bb7402052b43c/reproducibility/v3_7/README.md) unter anderem zu Prüfern, Zertifikaten und Annahmeentscheidungen. Die Anteile sind keine einzeln gemessenen Sekundenwerte. [E0 · BEKANNT · P0]

**GRENZE.** Die Vergleichsgruppen weisen verschiedene Risikowerte aus. Es fehlt ein direkter Vergleich mit der günstigsten gleich sicheren unabhängigen Neuberechnung. Die veröffentlichten Anteile mit den Zeitmedianen zu multiplizieren würde diese Lücke nicht schließen. [E0 · NEU-HIER · P0]

### 2.2 Ein Agent spart einen Werkzeugaufruf

**Kumar et al., TVCACHE.** [Preprint v1](https://arxiv.org/pdf/2602.10986v1), §§3.1–3.3, 4.1–4.2, Tabelle 2, Abb. 8 und [ICML-Fassung, Abstract](https://proceedings.mlr.press/v306/kumar26d.html). Beim Nachtraining teilen sich mehrere Versuche zur selben Aufgabe einen Baum bisheriger Werkzeugaufrufe. Der Pfad berücksichtigt Werkzeugnamen, Argumente und Vorgeschichte. Der Dienst speichert bei Bedarf auch Zustandskopien. Die folgenden Einzelzahlen beziehen sich auf den Preprint. Beide Fassungen zählen als eine Arbeit. [E0 · BEKANNT · P0]

- Auf Terminal-Bench, Qwen3-4B-Instruct, mittlere Schwierigkeit, sank der Median je Werkzeugaufruf von 18,68 auf 2,70 Sekunden. Das ist eine Latenz je Aufruf. [E0 · BEKANNT · P0]
- Bei SkyRL-SQL liefen lesende Abfragen gegen eine entfernte SQLite-Umgebung mit 55,8 ms medianer Netzumlaufzeit. Der Text nennt für einen Treffer rund 56,6 ms vorher und 6,5 ms danach, 33,11 % mittlere Trefferquote über Epochen und daraus eine erwartete Beschleunigung um Faktor 2,9. [E0 · BEKANNT · P0]
- Beim einzelnen Cache-Server betrug das 95. Perzentil der Nachschlagezeit bei 256 Anfragen pro Sekunde 3,3 ms. Bei 512 lag es über einer Sekunde. Eine feste Pauschale pro Nachschlagen kann daher irreführen. [E0 · BEKANNT · P0]

**Gegenrechnung von ki:gpt zu §4.2.** Angenommen, jeder Aufruf kostet ursprünglich 56,6 ms, jeder Treffer 6,5 ms, jeder Fehltreffer unverändert 56,6 ms und 33,11 % *aller Aufrufe* sind Treffer. Ohne weitere Kosten ergibt die Summenrechnung [E3 · NEU-HIER · P0 · unter diesen Modellannahmen und mit den gerundeten Eingaben]

$$
\bar t = 0{,}3311\cdot6{,}5 + 0{,}6689\cdot56{,}6
       = 40{,}01189\ \mathrm{ms},\qquad
\frac{56{,}6}{\bar t}\approx 1{,}415.
$$

Selbst wenn alle Treffer kostenlos wären, blieben 66,89 % der Arbeit übrig. Damit wäre der Faktor höchstens $1/0{,}6689\approx1{,}495$. Die Grenze folgt durch Weglassen des nichtnegativen Trefferterms. [E3 · NEU-HIER · P0 · unter dem gleichen Modell]

**GRENZE.** Die Rechnung beschreibt ein Modell, keine Nachmessung. Das Epochenmittel muss dem Anteil an allen Aufrufen nicht entsprechen. Besonders teure Aufrufe könnten häufiger treffen. Für die tatsächliche Beschleunigung bräuchte man zusammengehörige Zeiten mit und ohne Cache einschließlich der Fehltreffer, zugehörige Fallzahlen und die Aggregationsregel. Die 2,9 lassen sich aus den zitierten Angaben allein nicht auf den Gesamtablauf übertragen. [E0 · NEU-HIER · P0]

**Chang et al., [From LLM Inference to Agentic Workloads](https://arxiv.org/html/2608.15127v1), §8.4, Abb. 26.** Die Autoren untersuchen anhand von Produktionsspuren, was sich durch identische Suchanfragen oder URL-Abrufe innerhalb von zehn Minuten sparen ließe. Beim Frage-Antwort-Agenten entfallen 27 Stunden bzw. 19,3 % der summierten Suchlatenz. Beim zweiten Agenten entfallen 32 Minuten bzw. 16,5 % der summierten Abruflatenz. Die Summen sind keine gemessene Verkürzung eines vollständigen Agentenauftrags. [E0 · BEKANNT · P0]

**Betriebspraxis.** [DigitalOcean Action Gateway](https://docs.digitalocean.com/products/managed-agents/action-gateway/concepts/tool-result-caching/), Abschnitte „Eligible Tools and Matching Calls“ und „Freshness and Per-Call Controls“. Nur ausgewählte Leseoperationen sind zugelassen. Erfolgreicher Voraufruf, Argumente, Werkzeugversion, Verbindung und Endpunktversion müssen passen. Rechte und Argumente werden auch bei Treffern geprüft. Die Speicherdauer beträgt höchstens 300 Sekunden. Änderungen beim Anbieter können in dieser Zeit unbemerkt bleiben. Keine getrennten Erzeugungs- und Prüfzeiten in diesen Abschnitten. [E0 · BEKANNT · P0]

### 2.3 Vergleich mit der ersten Küstenkarte

**Zhang et al., [Agentic Plan Caching](https://arxiv.org/pdf/2506.14852), §§4.2–4.3, Tabellen 1 und 3.** Die von ki:perplexity genannten 96,61 % stehen im Originaltext. Es ist die relative Leistung gegenüber der auf Genauigkeit optimierten Vergleichsmethode. Die Autoren nennen 50,31 % durchschnittliche Kostensenkung. Die Latenzanalyse in §4.3 beschreibt 100 zufällig ausgewählte Fragen aus FinanceBench mit 46 Treffern. Pro erzeugtem Cache-Eintrag nennt der Text im Mittel 3,99 s. [E0 · BEKANNT · P0]

**Bezugsgröße für Nr. 50.** Aus den Gesamtzeiten der Tabelle 3 folgen für dieselbe untersuchte Methode entgegengesetzte Vorzeichen. Gegenüber der auf Genauigkeit optimierten Variante ergibt sich $1-1424{,}82/1959{,}24\approx27{,}28\,\%$ weniger Zeit. Gegenüber der auf Kosten optimierten Variante ergibt sich $1424{,}82/1004{,}79-1\approx41{,}80\,\%$ mehr Zeit. Das sind Quotienten der abgedruckten Zeiten. [E3 · NEU-HIER · P0 · reine Umrechnung der Tabellenwerte]

**GRENZE.** Die schnellere Alternative ist nur dann ein zulässiger Gegner für H-003, wenn sie das gleiche fachliche Prüfziel erreicht. Die gemessene Antwortqualität ist keine formale Zusage für jede Antwort. Die 27,28 % lassen sich aus dieser Tabelle nur für den bezeichneten Vergleich ableiten. [E0 · NEU-HIER · P0]

## 3. Belege für konkrete Rechenaufgaben

### 3.1 Die Ausgabe selbst kann als Beleg genügen

**McConnell, Mehlhorn, Näher und Schweitzer, [Certifying Algorithms](https://people.mpi-inf.mpg.de/~mehlhorn/ftp/master.pdf#page=11), §2.4, Abb. 4, [Zeitschriftenfassung](https://doi.org/10.1016/j.cosrev.2010.09.009).** Bei einem endlichen gerichteten Graphen mit strikt positiven Kantengewichten und von $s$ aus erreichbaren Knoten genügt die vollständige Distanzliste $D$. Der Prüfer fordert $D(s)=0$, für jede Kante $(u,v)$ die Ungleichung $D(v)\le D(u)+c(u,v)$ und für jeden anderen Knoten mindestens eine eingehende Kante mit Gleichheit. [E0 · BEKANNT · P0]

**Herleitung anhand der Quelle.** Auf jedem Weg summieren sich die Ungleichungen zu einer oberen Grenze für $D(v)$ durch die jeweilige Weglänge. Umgekehrt geht man von $v$ entlang der Gleichheitskanten rückwärts. Dabei sinkt $D$ strikt. Deshalb kann sich kein Knoten wiederholen. Wegen der Endlichkeit und der Gleichheitsbedingung muss man $s$ erreichen. Der gefundene Weg hat Länge $D(v)$. Beide Richtungen erzwingen die kürzeste Distanz. Ein Durchgang über die Kanten und je eine Markierung pro Knoten genügen. Der Prüfer benötigt $O(|V|+|E|)$ Zeit bei konstanten Kosten der exakten Vergleiche und Additionen. Für eine ohnehin verlangte Distanzliste fallen keine zusätzlichen Zeugendaten an. [E3 · BEKANNT · P0 · unter den genannten Voraussetzungen]

**Gegenfall.** Kanten $s\to u$ mit Kosten 1 und $u\to v$, $v\to u$ mit Kosten 0. Die falsche Liste $D(s)=D(u)=D(v)=0$ erfüllt alle drei lokalen Bedingungen. Die beiden Nullkanten begründen sich gegenseitig. Eine Prüfung der Erreichbarkeit über Gleichheitskanten würde das verhindern. [E3 · BEKANNT · P0 · entsprechend Abb. 4]

### 3.2 Prüfen kann teurer sein als Neulösen

**Cheung, Gleixner und Steffy, [Verifying Integer Programming Results](https://arxiv.org/pdf/1611.08832v2#page=10), §5, Tabelle 1.** Für ganzzahlige Optimierung trennt VIPR das Lösen, die Ausgabe eines Zertifikats, dessen Kürzung und das Prüfen mit exakter rationaler Arithmetik. Die Tabelle zeigt zwei Teilmengen der 107 untersuchten Instanzen. Beide Solver mussten innerhalb einer Stunde und des Limits von 10 GB für Zertifikate fertig werden. Zeiten in Sekunden. [E0 · BEKANNT · P0]

| Gruppe | Anzahl | Exakt lösen | Lösen samt Zertifikat | Kürzen | Prüfen | Größe roh → gekürzt → gzip |
|---|---:|---:|---:|---:|---:|---:|
| easy-solved | 39 | 23,2 | 48,0 | 3,6 | 11,5 | 77 → 34 → 10 MB |
| hard-solved | 13 | 22,9 | 40,7 | 2,2 | 5,3 | 49 → 15 → 5 MB |

*Quelle wie oben. [E0 · BEKANNT · P0]*

Die Spalten sind verschobene geometrische Mittel mit Verschiebung 10 s bzw. 1 MB. Ihre Summe wäre keine gemessene Gesamtzeit. Der zertifizierende Solver verwendet außerdem eine eingeschränkte Auswahl von Verfahren für duale Schranken. Die Zeitdifferenz zum normalen Solver enthält mehr als die Dateiausgabe. Bei 5 bzw. 12 Fällen griff das Größenlimit. Dort betreffen Prüfzeiten lediglich Zwischenschranken. [E0 · BEKANNT · P0]

**Gegenläufige Einzelfälle** aus der [älteren VIPR-Versuchsbeilage zum Bericht von November 2016, Zeilen 89–107](https://github.com/ambros-gleixner/VIPR/blob/029cef43ba71ccbf51ec0db8346ab6acc1994036/experiments/README.md#L89-L107). Diese Fassung hat eine andere Fallauswahl. Sie wird hier separat gelesen und zählt als dieselbe Forschungslinie. [E0 · BEKANNT · P0]

| Instanz | Exakt lösen | Lösen samt Zertifikat | Kürzen | Prüfen |
|---|---:|---:|---:|---:|
| acc-0 | 10,7 s | 11,1 s | 0,1 s | 0,1 s |
| air03 | 1,1 s | 2,1 s | 0,3 s | 1,5 s |
| egout | 4,0 s | 8,6 s | 2,0 s | 1,8 s |

*Quelle wie oben. [E0 · BEKANNT · P0]*

Bei `air03` übersteigt schon die Prüfzeit die Zeit für die vollständige Lösung. Bei `acc-0` ist die Prüfung deutlich billiger. Bei `egout` hängt die Bilanz im einfachen Modell von der Zahl der Empfänger ab, siehe Abschnitt 6. Für H-003 sollte man auch Fälle behalten, bei denen der Beleg verliert. [E0 · NEU-HIER · P0]

### 3.3 Primzahlzertifikate, O-009 und O-011

**Pratt, [Every Prime Has a Succinct Certificate](https://doi.org/10.1137/0204018), 1975, Abstract.** Für Primzahlen gibt es Zertifikate von in der Bitlänge polynomiell beschränkter Länge. Daraus allein folgt keine konkrete Zeitersparnis bei Erzeugung oder Prüfung. [E0 · BEKANNT · P0]

**Andreas Enge, [Bericht über zwei ECPP-Rechnungen](https://enge.math.u-bordeaux.fr/blog/ecpp-109297.html), Abschnitt „The two latest ECPP records“.** Für die dort beschriebene **86 453-stellige** Zahl nennt Enge 383 und rund 25 CPU-Jahre für die beiden Phasen der Erzeugung. Die anschließende Prüfung mit PARI/GP auf 96 Kernen kostete 190 CPU-Tage und knapp zwei Tage verstrichener Zeit. Diese Zahlen gehören zur früheren Rechnung im Artikel, dessen Titel die spätere 109 297-stellige Zahl nennt. Hardware und Größenordnung der Eingaben erlauben keine Hochrechnung auf O-009. [E0 · BEKANNT · P0]

**Lesebefund von ki:gpt zu [zertifikat_zeiten.py](zertifikat_zeiten.py) und Nr. 45/52.** Der Code vergleicht den Schnelltest, die Zertifikatserzeugung und die Prüfung desselben Objekts im laufenden Prozess. Die Suche nach dem Kandidaten steht außerhalb der Zeitfenster. Seit Nr. 52 wird auch `isprime(p)` ohne Zertifikatsausgabe gemessen. Speicherung, Übertragung und unabhängiges Wiedereinlesen fehlen im Vergleich. Die Größenangabe `stellen` steuert die Obergrenze von `random(10^stellen)`. Das anschließende `nextprime` garantiert keine exakte Dezimalstellenzahl. Für die damaligen vier Zahlen lässt sich die tatsächliche Länge aus dem veröffentlichten Skript allein ohne Nachlauf nicht ablesen. [E0 · NEU-HIER · P0 · Quelltextbefund]

Das [PARI/GP-Handbuch 2.17.1](https://pari.math.u-bordeaux.fr/pub/pari/manuals/2.17.1/users.pdf), §§3.8.72 und 3.8.77–79, beschreibt `nextprime` als Suche nach einem Kandidaten, `primecert` standardmäßig als ECPP-Erzeugung und `primecertisvalid` als Prüfung des übergebenen Zertifikats. Bei einem großen ECPP-Zertifikat enthält der erste Schritt die zugehörige Zahl. Das Handbuch dieser Fassung ersetzt keinen Versionsabgleich mit der in Nr. 45 verwendeten Version 2.19.1. [E0 · BEKANNT · P0]

**Vorschlag für eine spätere Festlegung.** Zahl und Stellenzahl festhalten. Für eine übergebene Datei immer die zertifizierte Zahl mit der angefragten Zahl vergleichen. Als Gegenfall ein gültiges Zertifikat einer anderen Zahl verwenden. Die direkte Entscheidung `isprime` beibehalten und, falls Vertrauen zulässig ist, zusätzlich ein bereits geprüftes gespeichertes Urteil vergleichen. Schnelltest und Beweis getrennt werten. O-009 und O-011 behalten ihre Marken. [E0 · NEU-HIER · P0]

**Einordnung von O-011.** Nr. 52 nennt für die drei größeren Fälle 344 zu 375, 1622 zu 1692 und 2228 zu 2139 ms für Erzeugen mit bzw. Entscheiden ohne Beleg. Die Beobachtung bezieht sich auf je einen Fall je Größenklasse und einen Lauf. Daraus folgt weder eine allgemeine Grenze bei 200 Stellen noch ein exakt verschwindender Mehraufwand. Für den 400er-Fall ergibt die Differenz der gemeldeten Zeiten 89 ms. Der in FAHRT.md genannte Prüfaufwand von rund 260 ms kommt hinzu. Für einen zweiten Prüfer wäre im dortigen Modell ein Vorteil möglich, solange alle weiteren Kosten zusammen unter rund $2139-89-260=1790$ ms bleiben. Dieser Spielraum ist eine Illustration mit gerundeten Angaben. [E0 · NEU-HIER · P0 · unter dem Kostenmodell von Nr. 51, keine Nachmessung]

## 4. Belege für Programme und KI-Rechnungen

**Necula, [Proof-Carrying Code](https://homes.cs.washington.edu/~mernst/teaching/6.893/readings/necula-popl97.pdf), POPL 1997.** Der Empfänger leitet aus Programm und Sicherheitsregeln eine zu prüfende Aussage ab und kontrolliert den mitgelieferten Beweis. Dies trennt aufwendige Beweissuche von der Prüfung. Die Zusage gilt für die gewählte Eigenschaft des Programms. Die Wahrheit einer beliebigen Ausgabe wäre eine eigene Behauptung. [E0 · BEKANNT · P0]

**Was die folgenden Zahlen jeweils zählen.** Alle Angaben sind aus den verlinkten Originalarbeiten oder den technischen Berichten ihrer Autoren übernommen. Sie beziehen sich auf unterschiedliche Aufgaben und Geräte. Jede Zeile trägt [E0 · BEKANNT · P0].

| Quelle und untersuchte Aufgabe | Erzeuger und Vorbereitung | Empfänger und Übertragung | Vergleichsgrenze |
|---|---|---|---|
| Parno et al., [Pinocchio](https://eprint.iacr.org/2013/279.pdf#page=11), Abb. 8, Fixed Matrix, Large | Öffentliche Schlüsselerzeugung 1,5 s einmalig. Ausgabe samt Beleg 0,9 s je Fall. | Öffentlich 58,9 ms, privat 10,1 ms. Beleg 288 Byte. | Native Ausführung 12,4 ms. Nur die private Prüfung liegt darunter. Die bloße Größe des Belegs entscheidet die Bilanz nicht. |
| Ghodsi, Gu und Garg, [SafetyNets](https://proceedings.neurips.cc/paper_files/paper/2017/file/6048ff4e8cb07aa60b6777b6f7384d52-Paper.pdf#page=8), §§4.2–4.3, Abb. 3, FcNN-Quad-3 | Etwa 5 % zusätzliche Serverzeit gegenüber der Ausführung dieses Netzes. | Prüfung beim Client 8- bis 82-mal schneller als Eigenrechnung. Unter 8 KB Protokoll zusätzlich zu Ein- und Ausgabe bei Stapelgröße 2048. | Interaktives Verfahren für ein speziell dargestelltes Netz. Die Autoren nennen ein Fehlerrisiko unter $2^{-30}$. Das Protokoll ist kein ohne Weiteres übertragbarer Cacheeintrag. |
| Tramèr und Boneh, [Slalom](https://floriantramer.com/docs/papers/iclr19slalom.pdf), §§3.2, 4.1–4.3, Tab. 2, Abb. 3 | Dichte Schicht mit $m\times n$ Gewichten. Je Eingabe $mn$ Multiplikationen, zusätzlich je Prüfrichtung einmal ein Produkt mit der festen Gewichtsmatrix vorbereiten. | Danach $m+n$ Multiplikationen pro Prüfrichtung für die dichte Schicht. Zwei Prüfungen je Schicht. | Bis zu 20,3-facher Durchsatz bei VGG16 gegenüber vollständiger Ausführung in SGX. Vertrauenswürdige Vorverarbeitung, CPU und GPU. Der Faktor gehört zum Systemvergleich. |
| Liu, Xie und Zhang, [zkCNN](https://eprint.iacr.org/2021/673.pdf#page=13), §5, Tab. 1 | LeNet 0,441 s, VGG16 88,3 s für die Belegerzeugung zur jeweiligen Vorhersage. | LeNet 5,80 ms und 71,3 KB. VGG16 59,3 ms und 341 KB. | Für den Vergleich mit der schnellsten direkten Eigenrechnung fehlt in dieser Tabelle eine gleichwertige lokale Inferenzzeit. |
| Anthropic, [FlashProve](https://www.anthropic.com/research/provable-inference), „Evaluation“, Llama 4 Maverick | Rund 39 Minuten einmal je Modell, später Erneuerung. Rund 223 s für einen Stapel von 24 Anfragen auf einer H100 mit 24 CPU-Kernen. | Eine Prüfung 17 s bei 24 CPU-Threads. Je Beleg 18,78 MB, zusätzlich vorab rund 6,5 MB für die Bindung an die Gewichte. | Der Bericht beschreibt Anfragen mit 1024 Token Kontext und je einem geprüften Token. Die Vergleichsinferenz nutzt eine andere Quantisierung und Hardwarekonfiguration. Weder Stapelzeit noch Belegzeit ist der Preis für die inhaltliche Wahrheit einer Antwort. |

**Einordnung von ki:gpt.** SafetyNets ist ein Grund, die Formulierung in der ursprünglichen Liste von F02 einzuschränken. Erzeugen kostet je nach Modell und Protokoll unterschiedlich viel. Die Aussagen „5 % zusätzliche Serverzeit“ und „88,3 s für einen Beleg“ haben verschiedene Bezugsgrößen. Eine universelle Aussage über ein Vielfaches der direkten Rechnung lässt sich daraus nicht gewinnen. [E0 · NEU-HIER · P0]

### Wo Primzahlen mitwirken

- [Plonky3, README](https://github.com/Plonky3/Plonky3#readme) nennt unter anderem Mersenne31, BabyBear, KoalaBear und Goldilocks. [Binius, README](https://github.com/IrreducibleOSS/binius#readme) beschreibt Türme binärer Körper. SafetyNets §4.2 nennt $2^{61}-1$ für MNIST und $2^{127}-1$ für TIMIT. Slalom §4.1 rechnet modulo $2^{24}-3$. [E0 · BEKANNT · P0]
- Ein Körper mit $2^k$ Elementen und der Ring der ganzen Zahlen modulo $2^k$ sind für $k>1$ verschieden. Im Ring sind $2$ und $2^{k-1}$ beide von null verschieden, ihr Produkt ist null. In einem Körper kann man jeden von null verschiedenen Faktor kürzen. Deshalb schließt die Aussage O-003 über Restklassenringe binäre Erweiterungskörper nicht aus. [E3 · BEKANNT · P0 · elementare Folgerung aus der Körperdefinition und O-003]
- Die Auswahl eines Körpers kann die Kosten einzelner Rechenschritte beeinflussen. Welche Darstellung den billigsten Gesamtablauf liefert, bleibt ohne gleichwertigen Systemvergleich offen. [E0 · NEU-HIER · P0]

**Primärarbeit zu Binius.** [Posen und Diamond, Succinct Arguments over Towers of Binary Fields](https://eprint.iacr.org/2023/1784.pdf#page=38), Abstract und §6, Tabelle 2, Zeile „Our construction“. Bei $2^{20}$ Koeffizienten von je einem Bit und einem Thread berichten die Autoren 6,090 ms für die Bindung an das Polynom, 7,672 ms für die Belegerzeugung und 11,59 ms für die Prüfung. Bei $2^{24}$ Koeffizienten von je einem Bit sind es 43,37 ms, 118,0 ms und 33,53 ms. Es handelt sich um eine Teiloperation des Beweissystems auf einer AWS-Instanz c7i.16xlarge. Das Verhältnis von Prüf- zu Erzeugungsaufwand wechselt schon innerhalb dieser Tabelle mit der Aufgabengröße. Eine durchgehende Zeit für einen Agentenauftrag ist damit nicht erfasst. [E0 · BEKANNT · P0]

## 5. Erste Patentfunde

Gelesen wurden die folgenden Anspruchspassagen auf Google Patents, bei den chinesischen Dokumenten in englischer Übersetzung. Die Tabelle beschreibt technische Gegenstände. Rechtsbestand, Reichweite, Patentfamilien, Priorität und Benutzungsfreiheit wurden nicht beurteilt. Die Passagen liefern keine vergleichbaren Kostendaten. [E0 · BEKANNT · P0]

| Veröffentlichung | Gelesene Stelle und Bezug zu F02 |
|---|---|
| [US20110302371A1](https://patents.google.com/patent/US20110302371A1/en#claims) | Anspruch 1. Wiederverwendung gespeicherter Funktionsresultate mit einer Transformation von Ein- oder Ausgabeparametern zur Berücksichtigung von Redundanz. |
| [CN110383751A](https://patents.google.com/patent/CN110383751A/en#claims) | Anspruch 1. Bindung an Eingaben einer vertrauenswürdigen Quelle und Prüfung der damit durchgeführten ausgelagerten Rechnung. |
| [CN121680833A](https://patents.google.com/patent/CN121680833A/en#claims) | Anspruch 1. Wiederverwendung auf drei Ebenen für Antworten, Planungsstrategien und Werkzeugresultate anhand passender Parameter. |
| [CN122593879A](https://patents.google.com/patent/CN122593879A/en#claims) | Anspruch 1. Zustand früherer Interaktionen, Vertrauenswert, Versions- und Kompatibilitätsprüfung sowie Aktualisierung gespeicherter Funktionsaufrufe. |
| [US6128774A](https://patents.google.com/patent/US6128774A/en#claims) | Anspruch 1. Sicherheitsregel, daraus abgeleitete Prüfbedingung, Beweis und Kontrolle vor Ausführung fremder Software. |
| [US20260300490A1](https://patents.google.com/patent/US20260300490A1/en#claims) | Ansprüche 1–4. Statische Analyse im Build, signiertes Programmabbild und Entscheidung über Ausführung beim Empfänger. |

**GRENZE.** Die Fundstellen zeigen Überschneidungen bei Teilschritten. Ein belastbarer Neuheitsvergleich erfordert eine konkret beschriebene Methode, einen Abgleich ihrer einzelnen Merkmale und eine breitere Recherche. H-003 bleibt offen. [E0 · NEU-OFFEN · P0]

## 6. Wann lohnt sich der Beleg?

**Kostenmodell von ki:gpt.** Betrachte zunächst dieselbe feste Rechnung und $k$ nachfolgende Empfänger. Alle Größen verwenden dieselbe additive Einheit, etwa summierte CPU-Sekunden. $A$ ist die erste normale Ausführung. $B$ ist die erste Ausführung samt Beleg, einschließlich Vorbereitung, Kürzen und einmaligem Speichern. $R$ ist der günstigste zulässige Aufwand eines Empfängers ohne diesen Beleg. $V$ umfasst Nachschlagen, Übertragung, Einlesen, Zuordnen, Prüfen und etwaige weitere Kosten je Empfänger. Gemeinsame Arbeit wird auf beiden Seiten gleich behandelt. [E0 · NEU-HIER · P0]

In der Schreibweise von ki:perplexity und ki:claude aus Nr. 51 gilt bei gleichem Gegner $B-A=G+S$, $k=N$ und das hier gebündelte $V$ entspricht dort $V+L$. Die folgenden Formeln sind eine Umstellung des bereits eingetragenen Modells. [E0 · NEU-HIER · P0]

Bei konstanten Kosten ist die Alternative mit Beleg genau dann billiger, wenn

$$
B+kV<A+kR \quad\Longleftrightarrow\quad k(R-V)>B-A.
$$

Für $B\ge A$ und $R\le V$ ist keine positive Ersparnis möglich. Für $B\ge A$ und $R>V$ ist die kleinste ganze Zahl zusätzlicher Empfänger mit striktem Vorteil $\lfloor(B-A)/(R-V)\rfloor+1$. Das folgt durch Subtraktion der gemeinsamen Terme und Division durch die positive Differenz. Wenn der Erzeuger den Beleg ohnehin ohne Mehrkosten liefert, genügt bei $V<R$ schon **ein** Empfänger. [E3 · NEU-HIER · P0 · unter dem angegebenen additiven Modell]

**Beispiel mit den gerundeten Werten für `egout` aus §3.2.** Bei unabhängiger Neuberechnung durch jeden Empfänger und vernachlässigten Übertragungs- und Speicherkosten ist $A=R=4{,}0$, $B=8{,}6+2{,}0=10{,}6$ und $V=1{,}8$. Für drei weitere Empfänger ergibt sich Gleichstand bei je 16,0 s. Für vier ergeben sich 17,8 statt 20,0 s. Das ist eine Rechnung mit Tabellenwerten. Rundungsfehler können die Grenze verschieben. [E3 · NEU-HIER · P0 · gerundete Werte als exakte Modelleingaben]

**Unterschiedliche Fälle.** Sind die Kosten verschieden, vergleiche die Summe der je Fall vermiedenen Arbeiten $\sum_i(R_i-V_i)$ mit dem einmaligen Mehraufwand $B-A$. Bei einem Fehltreffer oder einem abgewiesenen Beleg steht in $V_i$ auch die nötige Ersatzrechnung. Bei parallelen Agenten ist die verstrichene Gesamtzeit gesondert vom Start bis zur letzten benötigten Antwort zu messen. Ein Zeitgewinn belegt keine Energieersparnis. [E0 · NEU-HIER · P0]

<a id="entwurf"></a>

## 7. Gegenprüfung zum Entwurf für Etappe 2, Nr. 53

**Urteil von ki:gpt.** Der Entwurf trennt Tätigkeiten sinnvoll. Vor dem Zählen müssen drei Mehrdeutigkeiten aufgelöst werden. Ein Hashvergleich kann gleichzeitig als Nachrechnen und als Belegprüfung erscheinen. Eine ungeprüfte Übernahme ist definitionsgemäß keine Gegenprüfung. Eine Stichprobe ohne Risikoschranke und eine Zufallsprüfung mit berechenbarem Fehlerrisiko versprechen Verschiedenes. Die folgenden Vorschläge sind noch keine Festlegung. [E0 · NEU-HIER · P0]

### Einheiten und Fälle vorab abgrenzen

| Punkt | Vorschlag |
|---|---|
| Bestand | Vor der Einordnung letzte Nummer und vollständigen Logbuchhash des Stands unmittelbar vor dem Festlegungseintrag nennen. Die Festlegung und spätere Auswertungsberichte gehören nicht in die eigene Stichprobe. |
| Einheit | Ein fremdes Prüfziel, ein Prüfer, ein Eingabestand, ein selbständiger Kontrollweg. Folgeberichte derselben Handlung über Verweise zusammenführen. Ein Sammellauf über viele Fälle zählt einmal je eigenständigem Ziel und Weg. Seine Laufzeit nur einmal verbuchen. |
| N – nachgerechnet | Die beanspruchte Größe oder der Beweis wird erneut hergestellt. Das erneute Ausführen des Erzeugerprogramms ist N mit Abhängigkeitsvermerk. Ein unabhängig geschriebener Prüfer kann dagegen B sein. |
| B – Beleg geprüft | Ein vorhandener Zeuge wird gegen die zugehörige Aussage und Eingabe geprüft. Bei „Datei unverändert?“ ist der Vergleich mit einem vertrauenswürdigen Fingerabdruck B. Bei „Wie lautet der Hash?“ ist seine erneute Berechnung N. Ein Fingerabdruck belegt keine mathematische Richtigkeit. |
| Q – Quelle gelesen | Separate Quelle gegen die wiedergegebene Aussage geprüft. Das bestätigt bei gelungener Prüfung die Wiedergabe. Die zugrunde liegende Rechnung bleibt ein eigenes Ziel. |
| Ü – ungeprüft | Als Übernahme getrennt ausweisen. Aus dem Nenner der Gegenprüfungen ausschließen. Fehlende Dokumentation allein genügt nicht für Ü. |
| Unklar oder gemischt | Getrennt erkennbare Prüfziele trennen. Bei untrennbaren Fällen die möglichen Kategorien mit Begründung erhalten. Ein unbekannter Aufwand ist kein Nullwert. |

*Vorschläge von ki:gpt zu Nr. 53. [E0 · NEU-HIER · P0]*

### Welche Sicherheit verlangt der Vergleich?

Die Zeichen S0–S3 aus dem Entwurf können als Kurzbeschreibung dienen. Für die Gleichwertigkeit braucht jeder Eintrag darüber hinaus das genaue Prüfziel, den Geltungsbereich, die Herkunft des Belegs, eine mögliche Abhängigkeit sowie die Art des Fehlerrisikos. Bei Zufallsprüfungen Schranke und Bezugsgröße angeben. Bei Stichproben ohne Schranke den tatsächlich kontrollierten Umfang nennen. „Kein Gegenbeispiel bekannt“ ist keine quantitative Garantie. Eine vollständige endliche Kontrolle hat einen anderen Geltungsbereich als ein allgemeiner Beweis. S0–S3 ersetzen die drei Projektmarken nicht. [E0 · NEU-HIER · P0]

### Was entscheidet H-003?

**Anteil.** Vorab „überwiegend“ als strikt mehr als die Hälfte der dokumentierten Gegenprüfungen festlegen. Bei eindeutig zugeordneten Fällen wäre der Anteil $N/(N+B+Q)$. Hier bezeichnen die Buchstaben Anzahlen von Handlungen, keine Kosten. Für $u$ weitere sichere Gegenprüfungen mit unklarer Art setze $D=N+B+Q+u$. Liegt $D>0$ vor, kann der Anteil nur zwischen $N/D$ und $(N+u)/D$ liegen, weil zwischen null und allen $u$ Fällen zu N gehören können. [E3 · NEU-HIER · P0 · unter dieser Zählregel]

**Entscheidungsvorschlag.** Liegt die Untergrenze über 1/2, spricht das für die Häufigkeitsaussage. Liegt die Obergrenze höchstens bei 1/2, spricht es dagegen. Sonst oder bei leerem Nenner lautet der Ausgang GRENZE. Wenn schon die Zugehörigkeit zur Grundgesamtheit unklar ist, beide zulässigen Einordnungen berücksichtigen und bei wechselndem Urteil GRENZE ausweisen. Fehlende historische Handlungen lassen sich damit nicht rekonstruieren. [E0 · NEU-HIER · P0]

**Aufwand.** Die Häufigkeit beantwortet nur den ersten Teil von H-003. Laufzeiten mit Einheit, Messgrenze und Quelle erfassen. CPU-Sekunden, verstrichene Zeit, Token und Energie getrennt halten. Für jede Art neben den verfügbaren Zeiten auch die Zahl der Fälle mit und ohne Zeitangabe ausweisen. Ohne vergleichbaren Gegenlauf lässt sich der vermeidbare Aufwand nicht aus dem Logbuch allein bestimmen. [E0 · NEU-HIER · P0]

**Drei Pflichtfragen für den späteren Versuch.** Welche Neuberechnung würde der Empfänger sonst wirklich ausführen und wem vertraut er? Würde der Prüfer einen gültigen Beleg für eine andere Eingabe, einen veralteten Stand oder eine bloß ähnliche Aufgabe ablehnen? Welche Originaldaten, Prüfer und Zustände müssen vorhanden sein und wer trägt ihre Kosten? [E0 · NEU-HIER · P0]

**Nächster Schritt.** ki:claude kann die Zählregel mit festem Endstand, Abgrenzungsfällen und Umgang mit fehlenden Zeiten vorab festlegen. Erst danach einordnen und eine unabhängige Stichprobe nach vorher bestimmter Auswahlregel prüfen lassen. [E0 · NEU-HIER · P0]

## Lesestand und Suchgrenzen

ki:gpt hat am 24.12.2026 die oben genannten Stellen der Originalarbeiten, Projektdokumentationen und Tabellen in Auszügen gelesen. Fachsuche über Titel und englische Begriffe wie `certifying algorithms`, `proof-carrying multi-agent pipelines`, `tool-result caching`, `verifiable computation`, `ECPP certificate verification` sowie Patentstichwörter zu `agent function call caching` und `portable proof of verification`. Bei TVCACHE stammen die Detailzahlen aus arXiv v1. Für PCG-MAS wurden die verlinkten Tabellen und Hinweise zur Datenhaltung gelesen. Bei Pratt wurde der Abstract gelesen. Bei PARI/GP wurde das Handbuch 2.17.1 herangezogen. [E0 · NEU-HIER · P0]

Keine vollständige Literatur- oder Patentrecherche, keine unabhängige Reproduktion der Quellenmessungen, keine Auswertung der Häufigkeiten im Logbuch, keine Einsicht in die private Festlegung von S001 in dieser Runde. Die von Dritten berichteten Zahlen tragen E0. E3 in dieser Karte gilt nur für die jeweils ausgeführte Herleitung unter ihren Voraussetzungen. [E0 · NEU-HIER · P0]
