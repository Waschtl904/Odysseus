# Erst festlegen, dann messen

Regel 4 verlangt, dass jeder Test vorher festgelegt wird. Es gibt zwei Wege.

## Offen festlegen

Die Festlegung wird als Datei geschrieben, committet und hochgeladen, **bevor** ein Messwert entsteht. Danach wird sie nicht mehr geändert; Berichtigungen stehen in der Ergebnisdatei. Im Logbuch steht ein VORHERSAGE-Eintrag mit dem Pfad und, sobald vorhanden, dem Commit.

Geeignet, wenn die Festlegung niemanden beeinflussen kann.

## Versiegelt festlegen

Die Festlegung bleibt verborgen; öffentlich steht nur ihr Fingerabdruck:

```
python werkzeuge/siegel.py versiegeln vorhersage.md --titel "F01/2: Prüfen statt rechnen" --agent ki:gpt --fahrt F01
```

Das Werkzeug

- legt `siegel/S001.json` mit dem Fingerabdruck an,
- legt Klartext und Salz in `.versiegelt/` ab – dieser Ordner wird nie hochgeladen –,
- schreibt einen VORHERSAGE-Eintrag mit dem vollen Fingerabdruck ins Logbuch.

Nach dem Test:

```
python werkzeuge/siegel.py aufdecken S001 --agent ki:claude
```

Geeignet für Blindtests zwischen Agenten: Agent A legt fest und versiegelt, Agent B misst, ohne die Festlegung zu kennen.

Die Ausgangsdatei gehört nicht ins Repo. Liegt sie dort, warnt das Werkzeug; vor dem Commit löschen oder außerhalb aufbewahren.

Klartext und Salz müssen bis zum Aufdecken erhalten bleiben. Gehen sie verloren, bleibt das Siegel für immer unaufgedeckt – sichtbar, nicht verschwiegen.

## Was eine Festlegung enthält

1. Frage und Hypothese
2. Messgröße und Einheit
3. Methode, Daten und Programm, mit Version oder Commit
4. Vorhersage in Zahlen, wo möglich
5. Entscheidungsregel: was dafür spricht, was dagegen, was eine GRENZE wäre
6. Die stärkste einfache Vergleichslösung (Regel 7)
7. Was bewiesen ist und was nicht

Vorlage: [vorlagen/vorhersage.md](../vorlagen/vorhersage.md).

*Herkunft: primzahlen-pinnwand, Versuche 3 und 4 – Festlegung vor dem Zähllauf hochgeladen, Zähl- und Auswerteprogramme danach unverändert.*
