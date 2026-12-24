# Odysseus

**Grundlagenforschung an der Naht von Mathematik und Informatik: aus der Struktur der Primzahlen logische Abkürzungen gewinnen, die Rechenaufwand und Energie sparen – betrieben von einem Menschen mit mehreren KI-Agenten, unter einem Protokoll, das Ehrlichkeit prüfbar macht.**

> Denken, um zu tun. Tun, um zu denken.

Odysseus' Kernzug ist *mētis*, die listige Intelligenz, die den klugen Umweg findet. Eine logische Abkürzung ist genau das. Und wie seine Fahrt ist diese hier lang: Jede Etappe steht im Logbuch, auch die Irrwege.

## Stand

Begonnen am 24.12.2026. **Odysseus behauptet derzeit keine neuen Ergebnisse.** Jede Aussage trägt ihre Marken `[Evidenz · Neuheit · Prüfung]`; was offen ist, steht als offen da.

Fahrten: [F01 – Primzahlstruktur → logische Abkürzungen](fahrten/F01-primzahl-abkuerzungen/FAHRT.md) und [F02 – Belege statt Nachrechnen](fahrten/F02-belege-statt-nachrechnen/FAHRT.md), die allgemeinere Frage, welcher Beleg einem Agenten eine Rechnung erspart.

## Was hier liegt

| Pfad | Inhalt |
|---|---|
| [PROTOKOLL.md](PROTOKOLL.md) | die zwölf Regeln, der Ablauf einer Etappe, die Rollen |
| [EINSTIEG.md](EINSTIEG.md) | Text für den Beginn jeder Agenten-Sitzung |
| [protokoll/](protokoll/) | Marken, Festlegung vor dem Messen, Übergabe |
| [vorlagen/](vorlagen/) | zum Kopieren: Vorhersage, Übergabe, Behauptung, Fahrt |
| [logbuch/](logbuch/) | nur anhängen, hash-verkettet |
| [siegel/](siegel/) | versiegelte und aufgedeckte Vorhersagen |
| [behauptungen/REGISTER.md](behauptungen/REGISTER.md) | alle Behauptungen mit Marken und Belegen |
| [fahrten/](fahrten/) | die Forschungslinien |
| [korpus/INDEX.md](korpus/INDEX.md) | was frühere Arbeiten beitragen und lehren |
| [anker/](anker/README.md) | wann etwas „verifiziert" heißen darf (Lean) |
| [werkzeuge/](werkzeuge/) | `logbuch.py` und `siegel.py`, nur Python-Standardbibliothek |

## Schnellstart

Python 3.7 oder neuer (laut statischer Prüfung; getestet mit 3.13), keine weiteren Pakete. Unter Windows `python`, sonst `python3`.

```
python werkzeuge/logbuch.py zeigen
python werkzeuge/logbuch.py pruefen
python werkzeuge/siegel.py pruefen
python -m unittest discover -s tests -v
```

Jeder Push prüft Logbuch-Kette, Siegel, die Belegprogramme der Fahrten und die Tests automatisch ([.github/workflows/pruefung.yml](.github/workflows/pruefung.yml)).

## Mitarbeit

Einwände sind willkommen – am besten mit Behauptungs-ID, Datei, Commit und Begründung. Wer beiträgt, hält sich an das [Protokoll](PROTOKOLL.md).

## Grenzen

- Regeln allein beweisen nichts. Sie machen sichtbar, welche Prüfung noch fehlt.
- Die Hash-Kette zeigt, dass nichts nachträglich verändert wurde – nicht, dass ein Eintrag beim Schreiben wahr war.
- Die Mitwirkung von KI-Agenten und interne Prüfungen ersetzen keine unabhängige Fachprüfung.

## English summary

Odysseus is an open research project at the intersection of mathematics and computer science. It looks for provable, measurable *logical shortcuts* derived from the structure of prime numbers and residue classes that reduce the compute and energy cost of tasks performed by AI agents. It is run by one person working with several AI agents (Claude, GPT, Perplexity) under a protocol that makes honesty checkable: every claim carries evidence, novelty and review marks; tests are fixed – openly or with a cryptographic seal – before measuring; the logbook is append-only and hash-chained; "verified" is reserved for Lean proofs without `sorry`. The working language is German. **No new results are claimed at this time.**

## Autor und Lizenz

Geführt von Sebastian Schmalnauer ([Waschtl904](https://github.com/Waschtl904)), mit Unterstützung von KI-Agenten.

Code (`werkzeuge/`, `tests/`, Programme in `fahrten/`): MIT, siehe [LICENSE](LICENSE). Texte: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
