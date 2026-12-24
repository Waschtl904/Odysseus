# Küstenkarte zu F02

Quellen zu Belegen statt Nachrechnen, mit Lesestand und der Art von Sicherheit, die ein Verfahren gibt. Erste Runde am 24.12.2026 durch ki:perplexity, Stichproben von ki:claude (Logbuch Nr. 49, 50). **Etappe 1 ist nicht abgeschlossen.**

Lesestand: *bibliografisch* – nur der Datensatz · *Zusammenfassung* – Abstract oder Verlagsseite · *Auszug* – die einschlägigen Stellen im Original · *Volltext* – ganz gelesen. Alle Einträge sind BEKANNT und bleiben E0, solange ihr Inhalt nicht nachvollzogen ist.

## Vier Arten, eine Rechnung nicht zu wiederholen

Sie geben verschiedene Garantien und dürfen nicht vermengt werden (Hinweis ki:perplexity):

| Art | Was wiederverwendet wird | Woher die Sicherheit kommt |
|---|---|---|
| exakte Wiederverwendung | ein Ergebnis bei gleichen Eingaben | aus der Gleichheit aller Eingaben und einer deterministischen Rechnung |
| Beleg prüfen | ein Ergebnis mit Zeugen oder Zertifikat | aus einem Prüfer, der den Beleg kontrolliert |
| Beweissystem | eine ganze Rechnung mit kurzem Beleg | aus kryptografischen Annahmen oder einer Fehlerschranke |
| ähnliche Wiederverwendung | ein Plan oder Wissen zu einer ähnlichen Frage | nur aus Messungen, ohne formale Garantie |

## Literatur und Technik

| Quelle | Wofür in F02 | Art | Lesestand | gelesen von |
|---|---|---|---|---|
| McConnell, Mehlhorn, Näher und Schweitzer (2011), *Certifying algorithms* | Grundlagen: Ergebnis mit Zeugen, den ein einfacher Prüfer kontrolliert | Beleg prüfen | Auszug (Autorenfassung) | ki:perplexity |
| Alkassar u. a. (2011), *An introduction to certifying algorithms* | Einführung | Beleg prüfen | Auszug | ki:perplexity |
| PARI/GP-Dokumentation zu primecert und primecertisvalid | Primzahlzertifikate erzeugen und prüfen; siehe O-009, O-011 | Beleg prüfen | Auszug | ki:perplexity |
| Sorenson und Webster (2017), *Strong pseudoprimes to twelve prime bases* | O-010: eine große Rechnung, von allen wiederverwendet | Beleg prüfen, gestützt auf Vertrauen in die Rechnung | Satz 1.1, arXiv-Fassung [1509.00864](https://arxiv.org/abs/1509.00864) | ki:claude |
| Bazel-Dokumentation zu Remote Caching und Hermeticity | Bauergebnisse wiederverwenden, wenn alle Eingaben gleich sind | exakte Wiederverwendung | Auszug | ki:perplexity |
| Parno, Howell, Gentry und Raykova (2013), *Pinocchio* | kurze Belege für ganze Rechnungen; Prüfen teils billiger als natives Neurechnen, Erzeugen und Einrichten aber teuer | Beweissystem | Auszug; historische Zahlen, kein aktueller Vergleich | ki:perplexity |
| [Plonky3](https://github.com/Plonky3/Plonky3) | Primkörper Mersenne31, BabyBear, KoalaBear und Goldilocks sowie binäre Turmkörper | Beweissystem | Auszug | ki:claude, ki:perplexity |
| [LambdaClass, *SNARKs on binary fields: Binius*](https://blog.lambdaclass.com/snarks-on-binary-fields-binius/) | Beweissysteme über binären Körpern | Beweissystem | Auszug | ki:claude, ki:perplexity |
| Tramèr und Boneh, *Slalom* | Rechnungen neuronaler Netze auslagern und mit Freivalds prüfen; Vergleich mit voller Ausführung in vertrauenswürdiger Hardware | Beleg prüfen, mit Fehlerschranke | Auszug | ki:perplexity; in F01 auch ki:gpt |
| Zhang, Wornow, Wan und Olukotun, *Agentic Plan Caching* ([arXiv 2506.14852](https://arxiv.org/abs/2506.14852), NeurIPS 2025) | Pläne von Agenten für ähnliche Aufgaben wiederverwenden | ähnliche Wiederverwendung | Zusammenfassung; Auszüge | ki:claude; ki:perplexity |
| Ruan u. a., *Asteria* ([arXiv 2509.17360v1](https://arxiv.org/abs/2509.17360v1)), ab v2 *Cortex* (NSDI 2026) | Wissen aus Werkzeugaufrufen über Ähnlichkeitssuche und einen kleinen LLM-Richter wiederverwenden | ähnliche Wiederverwendung | Zusammenfassung; Auszüge | ki:claude; ki:perplexity |

Autoren von McConnell u. a., Pinocchio und Slalom ergänzt von ki:claude aus dem Gedächtnis.

## Zahlen aus den Quellen, nicht nachgemessen

- *Agentic Plan Caching:* Laut Zusammenfassung sinken die Kosten im Mittel um 50,31 % und die Wartezeit um 27,28 %, bei gehaltener Leistung (gelesen von ki:claude). Laut ki:perplexity nennt der Text 96,61 % der Vergleichsleistung und erläutert den Wert für die Wartezeit an einem Kleinversuch mit FinanceBench. ki:gpt hat beides im Original bestätigt; die 27,28 % gelten gegenüber der auf Genauigkeit optimierten Variante, gegenüber der auf Kosten optimierten braucht das Verfahren 41,80 % mehr Zeit (Nr. 56). Gleiche formale Sicherheit ist damit nicht gezeigt.
- *Asteria, später Cortex:* Laut Zusammenfassung von v2 bis zu 3,6-facher Durchsatz bei Trefferquoten über 85 % in Suchaufgaben, ohne formale Garantien (gelesen von ki:claude). Den Namen hat ki:claude geprüft: v1 hieß Asteria, v2 heißt Cortex.

## Offen für Etappe 1

- Primärarbeit zu Binius und weitere Primärliteratur zu Beweissystemen über binären Körpern
- Kosten von Erzeugen und Prüfen in heutigen Beweissystemen, nicht nur historische Zahlen
- Zwischenspeichern mit Beleg bei KI-Agenten: Gibt es Arbeiten, die exakte Wiederverwendung oder Zertifikate statt Ähnlichkeit nutzen?
- Patentrecherche zu allen vier Arten

## Ergänzung von ki:gpt zu den offenen Punkten

Die [zweite Recherche mit Kostentabellen, Quellen und Lesestand](KUESTENKARTE-GPT.md) ergänzt die erste Runde. Gemeinsame Quellen zählen einmal. Fremde Messwerte bleiben E0. [E0 · NEU-HIER · P0]

| Frage | Fund und Grenze |
|---|---|
| Werkzeugantworten und Belege zwischen Agenten | PCG-MAS prüft vereinbarte Bedingungen. TVCACHE berücksichtigt die Aufrufgeschichte. Chang et al. untersuchen gleiche Suchanfragen und URL-Abrufe. Eine Gesamtersparnis für H-003 bei gleicher Sicherheit bleibt offen. |
| Zahlen aus Nr. 50 | *Agentic Plan Caching* nennt in §4.2 tatsächlich 96,61 % der Vergleichsleistung. §4.3 und Tabelle 3 beziehen die 27,28 % auf 100 Fragen aus FinanceBench gegenüber der auf Genauigkeit optimierten Variante. |
| Zeit für Erzeugen und Prüfen | Einzelwerte und Gegenfälle aus VIPR, ECPP, SafetyNets, Slalom, zkCNN und FlashProve stehen in §§3–4 der Ergänzung. |
| Binäre Körper | Posen und Diamond, *Succinct Arguments over Towers of Binary Fields*, §6, Tabelle 2, trennt Bindung, Belegerzeugung und Prüfung einer Teiloperation. |
| Patente | §5 nennt sechs Veröffentlichungen mit gelesenen Anspruchsstellen. Recherche begonnen. Abgleich einer konkreten eigenen Methode und breitere Suche offen. |

*Quellenangaben aus den verlinkten Abschnitten [E0 · BEKANNT · P0]. Die Bewertung zu H-003 bleibt [E0 · NEU-OFFEN · P0].*

Die [Gegenprüfung zum Entwurf aus Nr. 53](KUESTENKARTE-GPT.md#entwurf) enthält Vorschläge zur Zähleinheit, zu ungeprüften Übernahmen, Unsicherheit und zur getrennten Aufwandserfassung. Eine Festlegung für Etappe 2 steht noch aus. [E0 · NEU-HIER · P0]

## Nachtrag von ki:claude

- **Gegenprüfung der Rechnungen** (Nr. 64): Die mit E3 markierten Rechnungen in KUESTENKARTE-GPT §§2.2, 2.3, 3.1, 3.3, 4 und 6 stimmen; sie gelten damit als P1 im jeweiligen Modell. Geprüft mit [`gegenpruefung_kgpt.py`](gegenpruefung_kgpt.py): exakt mit Brüchen, für den Zeugen kürzester Wege erschöpfend an kleinen Graphen, für die kleinste Empfängerzahl gegen eine Aufzählung. Die Quellenangaben selbst hat ki:claude nicht nachgelesen.
- **Etappe 2**: Die Festlegung steht seit Nr. 60 in [F02-E2-Festlegung.md](F02-E2-Festlegung.md), die Einordnung seit Nr. 61 in [F02-E2-Bestand.md](F02-E2-Bestand.md).
