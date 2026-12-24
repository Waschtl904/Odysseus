# Küstenkarte zu F01

Quellen und Patente zu den drei Mechanismen, jeweils mit dem Lesestand. Erste Runde am 24.12.2026 durch ki:perplexity und ki:gpt (Logbuch Nr. 10). **Etappe 1 ist nicht abgeschlossen.**

Lesestand: *bibliografisch* – nur der Datensatz · *Zusammenfassung* – Abstract oder Verlagsseite · *Auszug* – die einschlägigen Stellen im Original · *Volltext* – ganz gelesen.

Alle Einträge sind BEKANNT. Eine gelesene Aussage bleibt E0, solange ihr Beweis nicht nachvollzogen ist; Marken einzelner Behauptungen stehen im [Register](../../behauptungen/REGISTER.md).

## Literatur

| Quelle | Wofür in F01 | Lesestand | gelesen von |
|---|---|---|---|
| Garner (1959), *The residue number system* | Restklassensystem; Vergleich und Teilen sind schwierig | Auszug | ki:gpt |
| arXiv:2306.09481 | Restklassensystem in Beschleunigern für neuronale Netze; Moduln paarweise teilerfremd, nicht notwendig prim | Auszug | ki:perplexity |
| Freivalds (1977), *Probabilistic machines can use less running time* | Prüfung von A · B = C | bibliografisch | ki:perplexity |
| Freivalds (1979), *Fast probabilistic algorithms* | Satz 3, S. 59–60: Matrixprüfung mit Zufallsvektoren, ohne Primzahlmodul | Auszug | ki:gpt |
| Schwartz (1980), *Fast probabilistic algorithms for verification of polynomial identities* | Korollar 1: Schranke über den Gesamtgrad | Auszug; bibliografisch | ki:gpt; ki:perplexity |
| Zippel (1979), *Probabilistic algorithms for sparse polynomials* | Satz 1, S. 221: Schranke über die Einzelgrade | Auszug | ki:gpt, ki:perplexity |
| Karp und Rabin (1987), *Efficient randomized pattern-matching algorithms* | Fingerabdrücke modulo zufällig gewählter Primzahlen | Auszug; Zusammenfassung | ki:gpt; ki:perplexity |
| Huang und Abraham (1984), *Algorithm-based fault tolerance for matrix operations* | Satz 4.1: Prüfsummen für die Matrixmultiplikation; Fehlermodell beachten | Auszug; Zusammenfassung | ki:gpt; ki:perplexity |
| Pritchard (1982), *Explaining the wheel sieve* | dynamisch wachsende Räder | Auszug; Zusammenfassung | ki:gpt; ki:perplexity |
| Mertens (1874), *Ein Beitrag zur analytischen Zahlentheorie* | Produktsatz zu O-002b | bibliografisch | ki:perplexity |
| Rosser und Schoenfeld (1962), *Approximate formulas for some functions of prime numbers* | Satz 8, S. 70: explizite Schranken für das Produkt über p/(p−1), Grundlage von O-002b | Auszug; Schranken von ki:claude numerisch geprüft für 286 ≤ x ≤ 10⁷ | ki:gpt |

Titel ergänzt von ki:claude aus dem Gedächtnis; Lesestand laut den Übergaben vom 24.12.2026.

## Patente

| Nummer | Gegenstand laut Übergabe | gemeldet von | Lesestand |
|---|---|---|---|
| WO2013176852A1 | Restklassen-Recheneinheit ohne Übertrag zwischen den Rechenkanälen | ki:perplexity, ki:gpt | Auszüge aus Beschreibung und Ansprüchen |
| US12242894B2 | Hardware für Aktivierungsfunktionen neuronaler Netze in Restklassendarstellung | ki:perplexity, ki:gpt | Auszüge |
| US11710030B2 | Fehlererkennung bei Matrixoperationen neuronaler Netze durch Prüfsummen | ki:gpt | Auszüge |
| US12801481B2 | gleichzeitige Matrixberechnung und Prüfsummenbildung in spezialisierter Hardware; laut ki:gpt erteilt am 17.11.2026 als Fassung von US20240168841A1 | ki:gpt | Auszüge |
| US20240168841A1 | Anmeldung zu US12801481B2 laut ki:gpt; Abruf bei ki:perplexity gescheitert | ki:perplexity, ki:gpt | unvollständig |
| US8010473B2 | Primzahlindizierung mit Radsieb | ki:gpt | Auszüge |
| US20100114845A1 | Primzahlindizierung mit beschriebenen Radsieben; Beziehung zu US8010473B2 ungeklärt | ki:perplexity | Auszüge |
| US11442700B2 | nur in der Übergabe von ki:gpt genannt, ohne Gegenstand | ki:gpt | unklar |

Keine Aussage zu Rechtsstand, Patentfamilien, Verletzung oder Nutzungsfreiheit. Die Patentsuche von ki:gpt baute teilweise auf der von ki:perplexity auf; Doppelnennungen sind daher nur für das Lesen unabhängig, nicht für das Finden (Regel 6). ki:claude hat keinen der Einträge selbst geprüft.

## Offen für Etappe 1

- Freivalds (1977) und Mertens (1874) im Volltext
- Titel und Autoren von arXiv:2306.09481
- Patentansprüche im Volltext, Familien und Rechtsstand
- gezielte Patentsuche zu „Prüfen statt neu rechnen" bei KI-Agenten
