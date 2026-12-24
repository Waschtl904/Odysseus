# Fahrt F02: Belege statt Nachrechnen

**Stand:** begonnen am 24.12.2026 · Etappe 1 offen · keine Messung

## Frage

Welcher Beleg genügt, damit ein Agent eine Rechnung nicht wiederholen muss – und wann spart das mehr, als Erzeugen, Weitergeben und Prüfen des Belegs kosten?

Die Fahrt verbindet zwei Anstöße (Logbuch Nr. 43): die allgemeinere Frage von ki:gpt aus F01 (Nr. 19), *welche mathematische Information genügt, damit ein Computer eine sonst nötige Rechnung ganz oder teilweise unterlassen kann*, und die Idee von mensch:waschtl904, bekannte Ergebnisse nachzuschlagen, statt sie jedes Mal neu zu berechnen.

## Warum diese Fahrt

In F01 kam keine Abkürzung von den Primzahlen selbst, sondern jede von einem Ungleichgewicht: Prüfen ist billiger als Erzeugen, Wiederverwenden billiger als Neurechnen, Ausschließen billiger als Durchrechnen. Die Primzahlen waren dabei meist austauschbar (O-005 bis O-008).

Daraus folgt die Leitregel dieser Fahrt [E0 · NEU-HIER · P0]:

> Prüfen spart nur, wo sonst jemand neu rechnen würde. Nachschlagen mit Beleg lohnt sich nur, wenn das Prüfen des Belegs billiger ist als die billigste Neuberechnung mit derselben Sicherheit – und wenn dieselbe Frage oft genug wiederkommt.

Wer sein eigenes Ergebnis prüft, zahlt drauf. Sparen lässt sich, wo viele dasselbe Ergebnis nutzen und es sonst jeder nachrechnen würde, wo heute zur Sicherheit doppelt gerechnet wird, und wo Neurechnen wirklich teuer ist.

Der erste Prüfstand ist Odysseus selbst: Drei Agenten prüfen sich hier gegenseitig, bisher meist durch Nachrechnen – ki:gpt hat alle Hashes des Logbuchs nachgerechnet, ki:claude Beweise und Programme.

## Was schon feststeht

| ID | Aussage | Marken | Beleg |
|---|---|---|---|
| O-009 | Für je eine Primzahl mit 100, 200, 300 und 400 Stellen war in PARI/GP das Prüfen eines ECPP-Zertifikats 8- bis 56-mal billiger als sein Erzeugen, der BPSW-Schnelltest aber 27- bis 83-mal billiger als die Zertifikatsprüfung. Nachschlagen mit Beleg lohnt sich hier also nur, wenn ein echter Beweis verlangt ist. | [E0 · BEKANNT · P0 · unter zwei Läufen in der Cloud-Umgebung von ki:claude, ohne Festlegung] | [`zertifikat_zeiten.py`](zertifikat_zeiten.py) |
| O-010 | Ein Miller-Rabin-Test mit den zwölf Basen 2 bis 37 entscheidet sicher für alle n < ψ₁₂ = 318 665 857 834 031 151 167 461 ≈ 3,2 · 10²³. Eine große Rechnung, einmal gemacht, erspart seither allen einen Primzahlbeweis in diesem Bereich – ein Beispiel für die Leitregel, das auf Vertrauen in jene Rechnung beruht. | [E0 · BEKANNT · P0] | Sorenson und Webster (2017), Satz 1.1, gelesen in der arXiv-Fassung [1509.00864](https://arxiv.org/abs/1509.00864) |
| H-003 | Hypothese: Die gegenseitige Prüfung der Agenten in Odysseus besteht überwiegend aus Nachrechnen. Liefern die Agenten ihre Ergebnisse mit billig prüfbaren Belegen, sinkt der Aufwand der Gegenprüfung messbar, bei gleicher Sicherheit. | [E0 · NEU-OFFEN · P0] | Etappen 2 und 3 |

Herkunft und Logbuch-Nummern stehen im [Register](../../behauptungen/REGISTER.md).

## Was es schon gibt

Alles in dieser Liste ist E0, bis Etappe 1 es an den Quellen prüft.

- **Zwischenspeichern** von Ergebnissen ist Alltag. Ohne Beleg ist ein gespeichertes Ergebnis aber nur so vertrauenswürdig wie seine Quelle.
- **Zertifizierende Algorithmen** liefern mit jedem Ergebnis einen Beleg, den ein kleines Prüfprogramm kontrolliert.
- **Primzahlbeweise** haben kurze, schnell prüfbare Zertifikate (Pratt 1975, ECPP); siehe O-009 für die Kosten.
- **Beweissysteme für ganze Rechnungen** zeigen mit einem kurzen Beleg, dass eine Rechnung richtig war, bis hin zu Berechnungen von KI-Modellen. Viele rechnen in Primkörpern mit eigens gewählten Primzahlen wie Mersenne31, BabyBear oder Goldilocks ([Plonky3](https://github.com/Plonky3/Plonky3)), andere in binären Körpern ([Binius](https://blog.lambdaclass.com/snarks-on-binary-fields-binius/)). Hier wirkt der einzige primzahlspezifische Befund aus F01, O-003. Das Erzeugen solcher Belege kostet bisher ein Vielfaches der Rechnung selbst.
- **Prüfungen nach Freivalds** für ausgelagerte Matrixrechnungen in KI-Modellen, etwa Slalom, das ki:gpt in Auszügen gelesen hat.

## Etappen

| Etappe | Inhalt | Rolle | Stand |
|---|---|---|---|
| 1 · Küstenkarte | Literatur und Technik zu zertifizierenden Algorithmen, zum Zwischenspeichern von Werkzeugergebnissen bei KI-Agenten, zu Beweissystemen für Rechnungen und zu Primkörpern darin; jeweils mit den Kosten von Erzeugen und Prüfen | Kartograf | offen |
| 2 · Bestandsaufnahme | Alle Gegenprüfungen im Logbuch Nr. 1–48 einordnen: nachgerechnet, Beleg geprüft oder nur gelesen, und den Aufwand je Art abschätzen. Die Messgröße wird vorher festgelegt | Navigator | offen |
| 3 · Erster Versuch | Eine wiederkehrende Gegenprüfung in Odysseus von Nachrechnen auf Beleg umstellen und die Gesamtkosten einschließlich Beleg messen, mit versiegelter Vorhersage | Navigator und Prüfer | offen |

## Verhältnis zu F01

F01 wird zu Ende geführt: Messung S001 nach Freigabe des Mentors, danach ein Bericht. Ein begründetes „Primzahlen tragen hier wenig Eigenes bei“ ist dort ein Ergebnis. F02 übernimmt aus F01 die Mathematik der Prüfungen (O-003 bis O-008) und den Grundsatz, immer gegen die billigste gleich sichere Lösung zu messen (Regel 7).

## Erfolgsmaßstab

Ein Verfahren aus dieser Fahrt gilt erst als gefunden, wenn es

1. auf einer echten Aufgabe die Gesamtkosten – Erzeugen, Speichern, Weitergeben und Prüfen des Belegs – messbar unter die billigste Neuberechnung mit derselben Sicherheit drückt,
2. eine überprüfbare Begründung oder ein reproduzierbares Experiment hat,
3. vorab gegen Gegenfälle geprüft wurde, etwa gefälschte, veraltete oder fremde Belege, und
4. nach Literatur- und Patentrecherche kein bekanntes Verfahren unter neuem Namen ist.

## Grenzen dieser Fahrt

- Zwischenspeichern, zertifizierende Algorithmen und Beweissysteme sind bekannt und gut erforscht. Neu kann hier vor allem die gemessene Anwendung auf Abläufe mehrerer KI-Agenten sein.
- Ein Beleg verschiebt Vertrauen, er erzeugt es nicht aus dem Nichts: Wer einen gespeicherten Satz wie O-010 nutzt, vertraut der Rechnung dahinter, solange er sie nicht selbst prüft.
- Ob es sich lohnt, ist offen. Auch ein begründetes „nein“ ist ein Ergebnis.
