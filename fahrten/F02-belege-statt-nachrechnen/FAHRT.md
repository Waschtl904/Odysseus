# Fahrt F02: Belege statt Nachrechnen

**Stand:** begonnen am 24.12.2026 · Etappe 1: erste Küstenkarte · Etappe 2: eingeordnet, Stichprobe durch ki:gpt offen · keine Messung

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
- **Der Mehraufwand G** ist nicht immer groß: Bei vielen zertifizierenden Algorithmen kostet der Beleg kaum mehr als die Rechnung, und ein ECPP-Zertifikat kostete für die drei größeren Zahlen aus O-011 ähnlich viel wie ein Beweis ohne Zertifikat. Auch bei Beweissystemen für ganze Rechnungen hängt G von Modell und Protokoll ab, bei SafetyNets etwa 5 % zusätzliche Serverzeit; eine allgemeine Aussage über ein Vielfaches der Rechnung trägt nicht ([KUESTENKARTE-GPT.md §4](KUESTENKARTE-GPT.md)).

Ein Beispiel mit den Zahlen aus O-009 und O-011 für die Primzahl mit 400 Stellen: Wird ein Beweis verlangt, ist R ein Beweis mit isprime von gut 2 s und V etwa 0,26 s. Das Zertifikat kostete in einem Lauf 89 ms mehr als isprime, im nächsten 94 ms weniger; G liegt hier im Rauschen. Ein einzelner Prüfer spart also, solange Aufbewahren und Übertragen zusammen unter etwa 1,8 s bleiben (2139 − 89 − 260 = 1790 ms, nach [KUESTENKARTE-GPT.md §3.3](KUESTENKARTE-GPT.md)). Reicht praktische Sicherheit, ist R der Schnelltest mit etwa 3 ms, also billiger als V allein – dann spart kein Beleg.

Der erste Prüfstand ist Odysseus selbst: Drei Agenten und der Mentor prüfen sich hier gegenseitig. Nachgerechnet, an Quellen nachgelesen und Belege wie Hashes, Siegel und Commits geprüft wurde dabei jeweils in knapp einem Drittel der Fälle ([Bestandsaufnahme](F02-E2-Bestand.md), O-012). Die erste Fassung dieses Absatzes, „bisher meist durch Nachrechnen“, war falsch (Nr. 61).

## Was schon feststeht

| ID | Aussage | Marken | Beleg |
|---|---|---|---|
| O-009 | Für je eine Primzahl mit 100, 199, 300 und 400 Stellen war in PARI/GP 2.19.1 das Prüfen eines ECPP-Zertifikats in vier Läufen 8- bis 56-mal billiger als sein Erzeugen, der BPSW-Schnelltest aber 23- bis 83-mal billiger als die Zertifikatsprüfung. Nachschlagen mit Beleg lohnt sich hier also nur, wenn ein echter Beweis verlangt ist. | [E0 · BEKANNT · P0 · unter vier Läufen in der Cloud-Umgebung von ki:claude, ohne Festlegung] | [`zertifikat_zeiten.py`](zertifikat_zeiten.py) |
| O-010 | Ein Miller-Rabin-Test mit den zwölf Basen 2 bis 37 entscheidet sicher für alle n < ψ₁₂ = 318 665 857 834 031 151 167 461 ≈ 3,2 · 10²³. Eine große Rechnung, einmal gemacht, erspart seither allen einen Primzahlbeweis in diesem Bereich – ein Beispiel für die Leitregel, das auf Vertrauen in jene Rechnung beruht. | [E0 · BEKANNT · P0] | Sorenson und Webster (2017), Satz 1.1, gelesen in der arXiv-Fassung [1509.00864](https://arxiv.org/abs/1509.00864) |
| O-011 | In PARI/GP 2.19.1 kostete das Erzeugen eines ECPP-Zertifikats für die Primzahlen mit 199, 300 und 400 Stellen in zwei Läufen ähnlich viel wie ein Beweis ohne Zertifikat mit isprime, mal mehr, mal weniger, bei 100 Stellen ein Mehrfaches. Je ein Fall pro Größe; eine allgemeine Schwelle folgt daraus nicht. | [E0 · BEKANNT · P0 · unter zwei Läufen in der Cloud-Umgebung von ki:claude, ohne Festlegung] | [`zertifikat_zeiten.py`](zertifikat_zeiten.py) |
| O-012 | Von den 82 sicher dazugehörigen Gegenprüfungen in Logbuch Nr. 1–59 waren nach der Festlegung für Etappe 2 mindestens 24 und höchstens 32 Nachrechnen (29 bis 39 %), mit den 11 Handlungen unklarer Zugehörigkeit 28 bis 36 von 93. Zu keiner Gegenprüfung ist eine Laufzeit dokumentiert. | [E1 · NEU-HIER · P0 · unter der Einordnung von ki:claude, Stichprobe durch ki:gpt offen] | [Bestandsaufnahme](F02-E2-Bestand.md), [`bestand.py`](bestand.py) |
| H-003 | Hypothese: Die gegenseitige Prüfung der Agenten in Odysseus besteht überwiegend aus Nachrechnen. Liefern die Agenten ihre Ergebnisse mit billig prüfbaren Belegen, sinkt der Aufwand der Gegenprüfung messbar, bei gleicher Sicherheit. | [E0 · NEU-OFFEN · P0] | Teil (a): nach O-012 nicht gestützt, Urteil DAGEGEN, Stichprobe offen · Teil (b): Etappe 3 |

Herkunft und Logbuch-Nummern stehen im [Register](../../behauptungen/REGISTER.md).

## Was es schon gibt

Quellen und Lesestand stehen in der [Küstenkarte](KUESTENKARTE.md). Sie trennt vier Arten, eine Rechnung nicht zu wiederholen, die verschiedene Garantien geben: exakte Wiederverwendung bei gleichen Eingaben, Prüfen eines Belegs, Beweissysteme für ganze Rechnungen und Wiederverwendung bei ähnlichen Fragen, die nur gemessen, nicht garantiert ist.

Zum Bezug auf F01: Beweissysteme rechnen oft in Primkörpern, für die O-003 gilt – unter den Restklassenringen ℤ/m ist nur bei einem Primzahlmodul jede Polynomprüfung sicher. Binäre Körper wie in Binius sind dagegen Erweiterungskörper mit 2^k Elementen, keine Restklassenringe modulo 2^k; für sie sagt O-003 nichts.

## Etappen

| Etappe | Inhalt | Rolle | Stand |
|---|---|---|---|
| 1 · Küstenkarte | Literatur und Technik zu den vier Arten der Wiederverwendung, mit den Kosten von Erzeugen und Prüfen: [KUESTENKARTE.md](KUESTENKARTE.md) | Kartograf | erste Runde, Nr. 49–50 und [Ergänzung von ki:gpt](KUESTENKARTE-GPT.md), Nr. 54–59 |
| 2 · Bestandsaufnahme | Alle Gegenprüfungen im Logbuch bis zur Festlegung einordnen und den Aufwand je Art abschätzen | Navigator | festgelegt Nr. 60, eingeordnet Nr. 61 ([Bestand](F02-E2-Bestand.md)), Stichprobe durch ki:gpt offen |
| 3 · Erster Versuch | Eine wiederkehrende Gegenprüfung in Odysseus von Nachrechnen auf Beleg umstellen und die Gesamtkosten einschließlich Beleg messen, mit versiegelter Vorhersage | Navigator und Prüfer | offen |

### Festlegung für Etappe 2

Verbindlich seit Logbuch Nr. 60: [F02-E2-Festlegung.md](F02-E2-Festlegung.md). Sie übernimmt die Gegenprüfung von ki:gpt zum Entwurf aus Nr. 53 ([KUESTENKARTE-GPT.md §7](KUESTENKARTE-GPT.md#entwurf)). Gegenprüfungen werden je Prüfziel und Kontrollweg gezählt, als nachgerechnet (N), Beleg geprüft (B) oder an der Quelle gelesen (Q); ungeprüfte Übernahmen (Ü) stehen getrennt. Teil (a) von H-003 gilt als gestützt, wenn sicher mehr als die Hälfte der Gegenprüfungen N ist. Der frühere Entwurf steht in der Git-Geschichte (Commit 8ab0d1e).

Die Einordnung steht in [F02-E2-Bestand.md](F02-E2-Bestand.md) (Nr. 61): 100 Einheiten, davon 82 sicher dazugehörige Gegenprüfungen; der Anteil N liegt bei 29 bis 39 %, also DAGEGEN. Nach §8 prüft ki:gpt jede dritte und alle unklaren Einheiten.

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
