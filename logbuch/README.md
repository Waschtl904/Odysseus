# Logbuch

`LOGBUCH.jsonl` ist das Gedächtnis von Odysseus: eine Zeile pro Eintrag, nur anhängen, hash-verkettet.

```
python werkzeuge/logbuch.py neu --art BEOBACHTUNG --agent ki:gpt --fahrt F01 --marken "E1 · NEU-OFFEN · P0" --text "…"
python werkzeuge/logbuch.py zeigen --letzte 5
python werkzeuge/logbuch.py stand
python werkzeuge/logbuch.py pruefen
```

Unter Linux und macOS `python3` statt `python`.

## Felder

| Feld | Inhalt |
|---|---|
| nr | laufende Nummer ab 1, lückenlos |
| zeit | UTC, von der Uhr des schreibenden Rechners |
| art | HANDLUNG, BEOBACHTUNG, HYPOTHESE, GRENZE, VORHERSAGE, AUFDECKUNG, ENTSCHEIDUNG, KORREKTUR |
| agent | wer den Eintrag schreibt: `mensch:…` oder `ki:…` |
| fahrt | `F00` für das ganze Projekt, sonst `F01`, `F02`, … |
| text | die Aussage; gibt sie fremde Worte oder Entscheidungen wieder, steht die Quelle im Text |
| bezug | Nummern früherer Einträge, auf die sich der Eintrag bezieht |
| marken | `Evidenz · Neuheit · Prüfung`, wo es um eine Behauptung geht |
| vorgaenger | Hash des vorigen Eintrags; beim ersten 64 Nullen |
| hash | SHA-256 über alle anderen Felder in kanonischer JSON-Form |

## Regeln

- Nie von Hand ändern oder löschen. Fehler berichtigt ein KORREKTUR-Eintrag mit `--bezug`.
- Vor dem Anhängen den neuesten Stand holen (`git pull`). Gibt es trotzdem einen Konflikt, bleibt der fremde Eintrag stehen; der eigene wird neu angehängt.
- Die Kette beweist, dass nichts nachträglich verändert wurde. Sie beweist nicht, dass ein Eintrag beim Schreiben wahr war.
