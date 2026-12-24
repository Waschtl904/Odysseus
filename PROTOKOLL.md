# Protokoll

Das Protokoll ist das Betriebssystem von Odysseus. Es gilt für Menschen und KI-Agenten gleichermaßen. Jede Regel nennt ihre Herkunft – das Protokoll hält sich damit selbst an Regel 1.

Bei Widersprüchen zwischen Dokumenten dieses Repos gilt dieses Protokoll. Der Widerspruch selbst wird im Logbuch festgehalten.

## Die zwölf Regeln

1. **Herkunft vor Inhalt.** Jede Aussage nennt, wer sie gemacht hat (`mensch:name` oder `ki:name`) und worauf sie beruht. Wer die Aussage eines anderen wiedergibt, nennt die Quelle. Eine Aussage ohne Herkunft gilt nicht.
   *Herkunft: Belegtrennung in objekt-x-programm; Herkunftsgraph aus eigener, nicht öffentlicher Vorarbeit.*

2. **Jede Behauptung trägt drei Marken:** Evidenz (E0–E4), Neuheit (BEKANNT · NEU-HIER · NEU-OFFEN · NEU) und Prüfung (P0–P2). Bedingte Ergebnisse tragen zusätzlich „unter …". Siehe [protokoll/status.md](protokoll/status.md).
   *Herkunft: Status- und Evidenzcodes in mod360-atlas; AUTHOR_DERIVED / EXTERNAL_REVIEW_OPEN in objekt-x-programm.*

3. **Exakt gerechnet ist nicht neu.** Eine korrekte Rechnung sagt nichts über Neuheit. NEU steht erst nach dokumentierter Literatur- und Patentrecherche und unabhängiger Prüfung von außen (P2).
   *Herkunft: mod360-atlas („exact computation is not the same as mathematical novelty").*

4. **Erst festlegen, dann messen.** Jeder Test wird vorher festgelegt – offen committet oder versiegelt – und die Festlegung danach nicht mehr geändert. Berichtigungen stehen getrennt. Siehe [protokoll/vorab-registrierung.md](protokoll/vorab-registrierung.md).
   *Herkunft: primzahlen-pinnwand (Festlegung vor dem Zähllauf hochgeladen); Siegel als Commitment-Verfahren aus eigener Vorarbeit.*

5. **Grenzen benennen statt überspielen.** Reicht die Evidenz nicht, um zwei Erklärungen zu unterscheiden, lautet die Aussage GRENZE – nicht „die wahrscheinlichere". Gleiche Evidenz führt zu gleicher Aussage und gleichem nächsten Schritt.
   *Herkunft: eigene, nicht öffentliche Vorarbeit (Aussageklasse „Grenze").*

6. **Abhängige Belege zählen einmal.** Bestätigungen aus derselben Quelle – derselbe Code, dieselben Daten, derselbe Agent – sind ein Beleg. Gegenprüfung heißt: anderer Weg, anderes Programm oder anderer Agent.
   *Herkunft: primzahlen-pinnwand (zweites, eigenständiges Sieb; Blockfehler statt naiver Fehler); eigene Vorarbeit.*

7. **Die stärkste einfache Lösung ist der Gegner.** Eine Abkürzung zählt nur, wenn sie auf einer echten Aufgabe die stärkste einfache Alternative schlägt – direkter Code, Caching, Kurzschluss, Neustart –, gemessen über den ganzen Ablauf, nicht nur am isolierten Schritt.
   *Herkunft: abgestimmt mit dem Anwendungsprojekt LOGOS.*

8. **Ein Lauf bestätigt seinen Prüfumfang – nicht mehr.** Ein grüner Test, ein Merge oder ein bestandener Rechenlauf beweist nichts über seinen ausgewiesenen Umfang hinaus. Merge, Statuseinordnung und unabhängige Prüfung sind getrennte Schritte.
   *Herkunft: objekt-x-programm.*

9. **Geschichte wird nicht umgeschrieben.** Das Logbuch ist nur-anhängen und hash-verkettet. Fehler werden mit KORREKTUR-Einträgen berichtigt, nie durch Löschen oder Ändern. Gescheiterte Wege bleiben als SACKGASSE sichtbar.
   *Herkunft: objekt-x-programm (datierte Rückblicke, unveränderte Originale); Hash-Kette aus eigener Vorarbeit.*

10. **„Verifiziert" heißt maschinell geprüft.** Das Wort ist für E4 reserviert: ein Lean-Beweis ohne `sorry` und ohne eigene Axiome, mit Repo, Commit und Satzname. Ein Ergebnis für ein eingeschränktes Modell ist keine Schranke für alle Verfahren. Siehe [anker/README.md](anker/README.md).
    *Herkunft: project-phi (Verifikationspolitik, Claim-Register).*

11. **Sag, was du gelesen hast.** Wer über Material spricht, nennt, was er tatsächlich gelesen hat und was nicht. „Alle" heißt alle – und die Meldung eines Werkzeugs, eine Liste sei vollständig, ist selbst eine Behauptung, die geprüft werden muss.
    *Herkunft: Am 24.12.2026 meldete ein Werkzeug eine unvollständige Repo-Liste als vollständig; der Agent übernahm das zunächst ungeprüft.*

12. **Ein Einstieg, eine Übergabe.** Jede Agenten-Sitzung beginnt mit [EINSTIEG.md](EINSTIEG.md) und endet mit einem Übergabe-Block, der den Logbuch-Stand nennt (Nummer und Hash-Anfang). So bleiben Reihenfolge und Herkunft über Fenster und Agenten hinweg prüfbar. Siehe [protokoll/uebergabe.md](protokoll/uebergabe.md).
    *Herkunft: Master-Prompt in song-nexus; Einstiegsprompt in objekt-x-programm.*

## Ablauf einer Etappe

Eine Fahrt ist eine Forschungslinie (`fahrten/Fxx-…`) und besteht aus Etappen. Jede Etappe läuft so:

1. **Frage stellen** – in der FAHRT.md, mit Bezug auf das, was schon feststeht.
2. **Festlegen** – Vorhersage, Messgröße, Methode und Entscheidungsregel, bevor gemessen wird; offen oder versiegelt.
3. **Durchführen** – jede HANDLUNG und BEOBACHTUNG ins Logbuch.
4. **Aufdecken und vergleichen** – Festlegung gegen Ergebnis, nach der vorher festgelegten Regel.
5. **Einordnen** – Behauptungen mit Marken ins Register; was nicht entscheidbar ist, als GRENZE; ausgeschlossene Wege als SACKGASSE.
6. **Drei Pflichtfragen** an jedes Ergebnis:
   - *Voraussetzungsfrage:* Was wurde vorausgesetzt, ohne es zu beweisen?
   - *Negationsfrage:* Was folgt, wenn eine Voraussetzung falsch ist – wo liegt die Gegenbeispielklasse?
   - *Objektfrage:* Welche Objekte mussten existieren, damit es funktioniert – und welche neue Frage erzeugen sie?
7. **Übergeben** – Übergabe-Block mit Logbuch-Stand.

*Herkunft der Pflichtfragen: rh-maieutic-program (sokratisches Standardprotokoll).*

## Rollen der Agenten

Die Rollen sind ein Vorschlag, keine Pflicht. Entscheidend ist Regel 6: Was ein Agent herleitet, prüft ein anderer auf anderem Weg.

| Rolle | Aufgabe | naheliegend |
|---|---|---|
| Kartograf | Quellen, Literatur, Patente – die Küstenkarte vor jeder Neuheitsbehauptung | ki:perplexity |
| Navigator | Herleitung, Code, Messung | ki:claude oder ki:gpt |
| Prüfer | unabhängige Gegenrechnung auf anderem Weg | der jeweils andere Agent |
| Mentor | Fragen, Entscheidungen, Freigaben, Veröffentlichung | mensch:waschtl904 |

*Mentor* ist in der Odyssee der Freund, dem Odysseus vor der Abfahrt sein ganzes Haus anvertraute. Der Name ersetzt seit dem 24.12.2026 „Kapitän" (Logbuch Nr. 18); die Aufgaben sind dieselben.

## Von der Fahrt zur Anwendung

Odysseus denkt, LOGOS tut – und jede Messung in der Anwendung fließt als BEOBACHTUNG zurück in die Fahrt. Ein Ergebnis geht in die Anwendung, wenn

1. es mindestens E1 erreicht hat, also eine reproduzierbare Wirkung auf einer echten Aufgabenklasse zeigt,
2. die Küstenkarte – Literatur- und Patentrecherche – dafür begonnen ist und
3. ein festgelegter Testplan für den Vergleich mit der stärksten einfachen Lösung vorliegt (Regel 7).

Die Übergabe wird im Logbuch als ENTSCHEIDUNG festgehalten.

## Was das Protokoll nicht leistet

- Die Hash-Kette beweist, dass nichts nachträglich verändert wurde. Sie beweist nicht, dass ein Eintrag beim Schreiben wahr war.
- Zeitstempel im Logbuch kommen von der Uhr des schreibenden Rechners. Einen unabhängigen Zeitpunkt liefert erst das Hochladen auf GitHub.
- Marken ersetzen keine Prüfung. Sie machen sichtbar, welche Prüfung noch fehlt.
