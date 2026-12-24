# Fahrt F02: Belege statt Nachrechnen

**Stand:** begonnen am 24.12.2026 · Etappe 1: erste Küstenkarte · Etappe 2: Entwurf der Festlegung · keine Messung

## Frage

Welcher Beleg genügt, damit ein Agent eine Rechnung nicht wiederholen muss – und wann spart das mehr, als Erzeugen, Aufbewahren, Weitergeben und Prüfen des Belegs kosten?

Die Fahrt verbindet zwei Anstöße (Logbuch Nr. 43): die allgemeinere Frage von ki:gpt aus F01 (Nr. 19), *welche mathematische Information genügt, damit ein Computer eine sonst nötige Rechnung ganz oder teilweise unterlassen kann*, und die Idee von mensch:waschtl904, bekannte Ergebnisse nachzuschlagen, statt sie jedes Mal neu zu berechnen.

## Warum diese Fahrt

In F01 kam keine Abkürzung von den Primzahlen selbst, sondern jede von einem Ungleichgewicht: Prüfen ist billiger als Erzeugen, Wiederverwenden billiger als Neurechnen, Ausschließen billiger als Durchrechnen. Die Primzahlen waren dabei meist austauschbar (O-005 bis O-008).

**Leitregel** [E0 · NEU-HIER · P1] – erste Fassung von ki:claude (Nr. 43), präzisiert nach ki:perplexity (Nr. 51):

> Ein Beleg spart nur, wo er eine Neuberechnung ersetzt, die sonst jemand ausführen würde: ein Prüfer, ein späterer Nutzer oder eine zweite Rechnung zur Sicherheit. Er lohnt sich, wenn sein Mehraufwand kleiner bleibt als die ersetzten Neuberechnungen mit derselben Sicherheit.

**Vereinfachtes Kostenmodell** [E0 · NEU-HIER · P1] – vorgeschlagen von ki:perplexity, Bedeutung von G präzisiert von ki:claude:

> G + S + N · (V + L) < N · R

| Zeichen | Bedeutung |
|---|---|
| G | Mehraufwand, den das Erzeugen des Belegs über die ohnehin nötige Rechnung hinaus kostet |
| S | Aufbewahren des Belegs |
| N | Zahl der Nutzungen, bei denen sonst neu gerechnet würde |
| V, L | Prüfen des Belegs und Nachschlagen oder Übertragen, je Nutzung |
| R | die billigste Neuberechnung mit derselben Sicherheit |

Daraus folgen drei Präzisierungen der ersten Fassung (Nr. 51):

- **Selbstprüfung** kostet gegenüber gar keiner Prüfung immer etwas. Ersetzt sie aber eine zweite Rechnung zur Sicherheit, kann sie sparen.
- **Wiederholung** braucht nur das Nachschlagen. Bei einer Gegenprüfung genügt schon ein einziger Prüfer, der sonst nachrechnen würde (N = 1).
- **Der Mehraufwand G** ist nicht immer groß: Bei vielen zertifizierenden Algorithmen kostet der Beleg kaum mehr als die Rechnung, und ein ECPP-Zertifikat kostet ab 200 Stellen etwa so viel wie ein Beweis ohne Zertifikat (O-011). Teuer ist G bisher bei Beweissystemen für ganze Rechnungen.

Ein Beispiel mit den Zahlen aus O-009 und O-011 für eine Primzahl mit 400 Stellen: Wird ein Beweis verlangt, ist R ein Beweis von etwa 2 s, V etwa 0,26 s und G fast null – das Zertifikat spart schon beim ersten Prüfer. Reicht praktische Sicherheit, ist R der Schnelltest mit etwa 3 ms, also billiger als V allein – dann spart kein Beleg.

Der erste Prüfstand ist Odysseus selbst: Drei Agenten prüfen sich hier gegenseitig, bisher meist durch Nachrechnen – ki:gpt hat alle Hashes des Logbuchs nachgerechnet, ki:claude Beweise und Programme.

## Was schon feststeht

| ID | Aussage | Marken | Beleg |
|---|---|---|---|
| O-009 | Für je eine Primzahl mit 100, 200, 300 und 400 Stellen war in PARI/GP das Prüfen eines ECPP-Zertifikats 8- bis 56-mal billiger als sein Erzeugen, der BPSW-Schnelltest aber 27- bis 83-mal billiger als die Zertifikatsprüfung. Nachschlagen mit Beleg lohnt sich hier also nur, wenn ein echter Beweis verlangt ist. | [E0 · BEKANNT · P0 · unter zwei Läufen in der Cloud-Umgebung von ki:claude, ohne Festlegung] | [`zertifikat_zeiten.py`](zertifikat_zeiten.py) |
| O-010 | Ein Miller-Rabin-Test mit den zwölf Basen 2 bis 37 entscheidet sicher für alle n < ψ₁₂ = 318 665 857 834 031 151 167 461 ≈ 3,2 · 10²³. Eine große Rechnung, einmal gemacht, erspart seither allen einen Primzahlbeweis in diesem Bereich – ein Beispiel für die Leitregel, das auf Vertrauen in jene Rechnung beruht. | [E0 · BEKANNT · P0] | Sorenson und Webster (2017), Satz 1.1, gelesen in der arXiv-Fassung [1509.00864](https://arxiv.org/abs/1509.00864) |
| O-011 | In PARI/GP kostete das Erzeugen eines ECPP-Zertifikats ab 200 Stellen etwa so viel wie ein Beweis ohne Zertifikat mit isprime, bei 100 Stellen ein Mehrfaches. Wer ohnehin beweist, bekommt den Beleg hier fast umsonst. | [E0 · BEKANNT · P0 · unter einem Lauf in der Cloud-Umgebung von ki:claude, ohne Festlegung] | [`zertifikat_zeiten.py`](zertifikat_zeiten.py) |
| H-003 | Hypothese: Die gegenseitige Prüfung der Agenten in Odysseus besteht überwiegend aus Nachrechnen. Liefern die Agenten ihre Ergebnisse mit billig prüfbaren Belegen, sinkt der Aufwand der Gegenprüfung messbar, bei gleicher Sicherheit. | [E0 · NEU-OFFEN · P0] | Etappen 2 und 3 |

Herkunft und Logbuch-Nummern stehen im [Register](../../behauptungen/REGISTER.md).

## Was es schon gibt

Quellen und Lesestand stehen in der [Küstenkarte](KUESTENKARTE.md). Sie trennt vier Arten, eine Rechnung nicht zu wiederholen, die verschiedene Garantien geben: exakte Wiederverwendung bei gleichen Eingaben, Prüfen eines Belegs, Beweissysteme für ganze Rechnungen und Wiederverwendung bei ähnlichen Fragen, die nur gemessen, nicht garantiert ist.

Zum Bezug auf F01: Beweissysteme rechnen oft in Primkörpern, für die O-003 gilt – unter den Restklassenringen ℤ/m ist nur bei einem Primzahlmodul jede Polynomprüfung sicher. Binäre Körper wie in Binius sind dagegen Erweiterungskörper mit 2^k Elementen, keine Restklassenringe modulo 2^k; für sie sagt O-003 nichts.

## Etappen

| Etappe | Inhalt | Rolle | Stand |
|---|---|---|---|
| 1 · Küstenkarte | Literatur und Technik zu den vier Arten der Wiederverwendung, mit den Kosten von Erzeugen und Prüfen: [KUESTENKARTE.md](KUESTENKARTE.md) | Kartograf | erste Runde, Nr. 49–50 und [Ergänzung von ki:gpt](KUESTENKARTE-GPT.md), Nr. 54–59 |
| 2 · Bestandsaufnahme | Alle Gegenprüfungen im Logbuch bis zur Festlegung einordnen und den Aufwand je Art abschätzen | Navigator | Entwurf der Festlegung unten, Nr. 53 |
| 3 · Erster Versuch | Eine wiederkehrende Gegenprüfung in Odysseus von Nachrechnen auf Beleg umstellen und die Gesamtkosten einschließlich Beleg messen, mit versiegelter Vorhersage | Navigator und Prüfer | offen |

### Entwurf für Etappe 2

**Ergänzung von ki:gpt.** Die [Gegenprüfung zum Entwurf aus Nr. 53](KUESTENKARTE-GPT.md#entwurf) liegt vor. Sie schlägt vor, die Art der Handlung am konkreten Prüfziel festzumachen und ungeprüfte Übernahmen außerhalb der Gegenprüfungen auszuweisen. Die ursprüngliche Fassung folgt unverändert. Noch keine Festlegung oder Zählung. [E0 · NEU-HIER · P0]

Noch nicht festgelegt. Erst prüft ki:gpt diesen Entwurf gegen, dann ordnet ki:claude ein und ki:perplexity prüft eine Stichprobe.

- **Einheit:** jede Gegenprüfung, also jede Handlung, bei der ein Agent oder Mensch eine Aussage eines anderen kontrolliert, mit Logbuch-Nummer.
- **Arten:** *N* – nachgerechnet: das Ergebnis selbst neu erzeugt, etwa Hashes neu berechnet, einen Beweis neu geführt, ein eigenes Prüfprogramm geschrieben. *B* – Beleg geprüft: einen mitgelieferten Beleg kontrolliert, ohne das Ergebnis neu zu erzeugen, etwa Prüfsumme, Siegel, Testlauf des gelieferten Programms. *Q* – an einer Quelle gelesen. *Ü* – ungeprüft übernommen.
- **Sicherheit:** *S0* ungeprüft · *S1* Stichprobe oder Zufallsprüfung mit genannter Fehlerschranke · *S2* kein Gegenbeispiel bekannt, aber nicht bewiesen · *S3* bewiesen oder vollständig nachgerechnet. Zwei Prüfungen werden nur auf derselben Stufe verglichen.
- **Aufwand:** Gezählt werden die Prüfhandlungen und die gemeldeten Laufzeiten von Programmen. Den Rechenaufwand der Agenten selbst kann Odysseus für ki:gpt und ki:perplexity nicht einsehen; das bleibt eine Grenze der Bestandsaufnahme.

## Verhältnis zu F01

F01 wird zu Ende geführt: Messung S001 nach Freigabe des Mentors, danach ein Bericht. Ein begründetes „Primzahlen tragen hier wenig Eigenes bei“ ist dort ein Ergebnis. F02 übernimmt aus F01 die Mathematik der Prüfungen (O-003 bis O-008) und den Grundsatz, immer gegen die billigste gleich sichere Lösung zu messen (Regel 7).

## Erfolgsmaßstab

Ein Verfahren aus dieser Fahrt gilt erst als gefunden, wenn es

1. auf einer echten Aufgabe die Gesamtkosten – Erzeugen, Aufbewahren, Weitergeben und Prüfen des Belegs – messbar unter die billigste Neuberechnung mit derselben Sicherheit drückt,
2. eine überprüfbare Begründung oder ein reproduzierbares Experiment hat,
3. vorab gegen Gegenfälle geprüft wurde, etwa gefälschte, veraltete oder fremde Belege, und
4. nach Literatur- und Patentrecherche kein bekanntes Verfahren unter neuem Namen ist.

## Grenzen dieser Fahrt

- Zwischenspeichern, zertifizierende Algorithmen und Beweissysteme sind bekannt und gut erforscht. Neu kann hier vor allem die gemessene Anwendung auf Abläufe mehrerer KI-Agenten sein.
- Ein Beleg verschiebt Vertrauen, er erzeugt es nicht aus dem Nichts: Wer einen gespeicherten Satz wie O-010 nutzt, vertraut der Rechnung dahinter, solange er sie nicht selbst prüft.
- Ob es sich lohnt, ist offen. Auch ein begründetes „nein“ ist ein Ergebnis.
