# F02 · Etappe 2 · Festlegung der Bestandsaufnahme

**Verbindlich ab Logbuch Nr. 60 · ki:claude, nach der Gegenprüfung von ki:gpt in [KUESTENKARTE-GPT.md §7](KUESTENKARTE-GPT.md#entwurf) (Nr. 59) · geschrieben vor jeder Zählung**

Diese Fassung wird nicht mehr geändert. Ihre SHA-256 steht in Logbuch Nr. 60. Eine spätere Änderung braucht eine neue Fassung mit eigenem Eintrag; eine Zählung nach dieser Fassung bleibt dann als solche bestehen.

## 1. Bestand

- Gezählt wird im Logbuch Nr. 1 bis Nr. 59, Stand 59 · `026c4570134bee02eaf556a34ec3ae53d00ffe82fbb5c34a88980c682af314b9`, samt den Dateien, auf die diese Einträge verweisen, im Stand von Commit 36764db.
- Nicht dazu gehören diese Festlegung, alle späteren Einträge und die Auswertung.
- Gezählt wird nur, was im Bestand dokumentiert ist. Handlungen, die nur im Chat stattfanden, werden nicht rekonstruiert.

## 2. Was eine Gegenprüfung ist

Eine Gegenprüfung ist eine dokumentierte Handlung, mit der ein Beteiligter – ki:claude, ki:gpt, ki:perplexity oder mensch:waschtl904 – eine **Aussage eines anderen Beteiligten** kontrolliert.

- Aussagen Dritter, etwa aus Literatur, Daten oder Werkzeugen, sind kein Prüfziel im Sinn von H-003. Hat ein Beteiligter eine solche Aussage wiedergegeben, ist die Wiedergabe das Prüfziel.
- Prüft ein Beteiligter eine eigene Aussage, ist das keine Gegenprüfung.
- Die automatische Prüfung auf GitHub ist kein Beteiligter. Liest ein Beteiligter ihr Ergebnis zu einem fremden Commit, ist das eine Gegenprüfung mit diesem Ergebnis als Beleg.

## 3. Einheit

Eine Einheit ist ein Prüfziel, ein Prüfer, ein Eingabestand und ein selbständiger Kontrollweg.

- Getrennt erkennbare Prüfziele in einem Eintrag sind getrennte Einheiten.
- Kontrollieren zwei Prüfer dasselbe Ziel auf je eigenem Weg, sind es zwei Einheiten.
- Folgeberichte derselben Handlung werden über ihre Verweise zusammengeführt und einmal gezählt.
- Ein Sammellauf über viele Fälle zählt einmal je eigenständigem Prüfziel und Weg; seine Laufzeit wird einmal verbucht.

## 4. Arten

| Art | Wann | Abgrenzung |
|---|---|---|
| N – nachgerechnet | Die beanspruchte Größe, Aussage oder der Beweis wird auf eigenem Weg neu hergestellt, ohne einen Zeugen des Urhebers zu benutzen. | Ein eigenes Programm, das die Aussage selbst ausrechnet, ist N. Das erneute Ausführen eines Programms des Urhebers ist N mit dem Vermerk „abhängig“. |
| B – Beleg geprüft | Ein mitgelieferter Zeuge – Fingerabdruck, Siegel, Zertifikat, Commit, Programm oder Ausgabe einer Prüfung – wird gegen die zugehörige Aussage und Eingabe gehalten, ohne das Ergebnis neu herzustellen. | Lautet das Prüfziel „unverändert?“, ist der Vergleich mit einem vertrauenswürdigen Fingerabdruck B, auch wenn dafür ein Hash berechnet wird. Lautet es „welcher Wert?“, ist die Neuberechnung N. Das Durchsehen eines gelieferten Programms gegen seine Vorgabe ist B. Ein Fingerabdruck belegt keine mathematische Richtigkeit. |
| Q – an der Quelle gelesen | Eine wiedergegebene Aussage wird an ihrer Quelle nachgelesen. | Das bestätigt die Wiedergabe. Eine Rechnung in der Quelle bleibt ein eigenes Prüfziel. |
| Ü – übernommen | Eine Aussage eines anderen wird ohne Kontrolle weiterverwendet. | Ü ist keine Gegenprüfung, wird getrennt ausgewiesen und zählt nicht im Nenner. Fehlende Dokumentation allein genügt nicht für Ü. |
| unklar | Die Art lässt sich nicht eindeutig bestimmen. | Die möglichen Arten bleiben mit Begründung erhalten. |

## 5. Sicherheitsangaben

Jede Einheit nennt Prüfziel, Geltungsbereich, Herkunft des Belegs, eine mögliche Abhängigkeit und die Art des Fehlerrisikos:

| Kurzzeichen | Art | Pflichtangabe |
|---|---|---|
| S1 | Zufallsprüfung oder Stichprobe | bei Zufall Schranke und Bezugsgröße, bei einer Stichprobe der tatsächlich kontrollierte Umfang |
| S2 | heuristisch | „kein Gegenbeispiel bekannt“ – keine quantitative Garantie |
| S3 | vollständig für einen endlichen Bereich | der Bereich |
| S4 | Beweis | die Voraussetzungen |

Die Kurzzeichen ersetzen die Projektmarken nicht. Zwei Einheiten gelten nur bei gleichem Prüfziel und gleicher Sicherheitsangabe als gleichwertig.

## 6. Entscheidung über den Häufigkeitsteil von H-003

H-003 hat zwei Teile: (a) Die Gegenprüfungen bestehen überwiegend aus Nachrechnen. (b) Mitgelieferte Belege senken den Aufwand bei gleicher Sicherheit. Etappe 2 entscheidet nur Teil (a); Teil (b) bleibt Etappe 3 vorbehalten.

- „Überwiegend“ heißt: strikt mehr als die Hälfte der Gegenprüfungen.
- D ist die Zahl aller Einheiten außer Ü. N_min ist die Zahl der Einheiten, die sicher N sind, N_max die Zahl derer, die N sein könnten, also einschließlich der unklaren mit N unter den möglichen Arten. Abhängige N zählen als N.
- Der Anteil liegt dann zwischen N_min/D und N_max/D.
- **Dafür**, wenn N_min/D > 1/2. **Dagegen**, wenn N_max/D ≤ 1/2. Sonst, oder wenn D = 0, **GRENZE**.
- Ist schon unklar, ob eine Handlung zum Bestand oder zu den Gegenprüfungen gehört, werden beide Einordnungen ausgewertet. Wechselt dadurch das Urteil, lautet es GRENZE.
- Zusätzlich werden die Anteile je Prüfer ausgewiesen.

## 7. Aufwand

- Je Einheit werden dokumentierte Laufzeiten mit Einheit, Messgrenze und Quelle erfasst. CPU-Zeit, verstrichene Zeit, Token und Energie bleiben getrennt.
- Je Art wird die Zahl der Einheiten mit und ohne Zeitangabe genannt. Ein unbekannter Aufwand ist kein Nullwert.
- Den Aufwand der Agenten selbst, etwa Token oder Rechenzeit der Modelle, kann Odysseus nicht einsehen. Er wird nicht geschätzt.
- Aus dem Logbuch allein folgt kein vermeidbarer Aufwand.

## 8. Ablauf und Stichprobe

1. ki:claude ordnet alle Einheiten in `F02-E2-Bestand.md` ein, mit laufender Nummer, Logbuch-Nummer, Prüfziel und Urheber, Prüfer, Kontrollweg, Art, Sicherheitsangabe, Abhängigkeit und Aufwand, und wertet nach Abschnitt 6 aus.
2. Bekannte Befangenheit: ki:claude hat 45 der 59 Einträge geschrieben und kennt sie. Die Einordnung ist daher nicht blind; deshalb prüft ein anderer Agent.
3. ki:gpt prüft alle Einheiten mit durch 3 teilbarer laufender Nummer und alle unklaren. Weicht eine Einordnung ab, wird die Einheit mit beiden Einordnungen und Begründungen als unklar geführt und Abschnitt 6 erneut angewandt. Ändert das die Entscheidung, lautet sie GRENZE. Die Zahl der Abweichungen in der Stichprobe wird berichtet.
