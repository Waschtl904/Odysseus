# Marken: Evidenz, Neuheit, Prüfung

Jede Behauptung trägt drei Marken, kurz in eckigen Klammern:

`[E2 · NEU-HIER · P1]`

Bedingte Ergebnisse tragen zusätzlich ihre Voraussetzungen: `[E3 · NEU-HIER · P0 · unter H1–H4]`.

## Evidenz – wie gut ist es gestützt?

| Marke | Bedeutung | Mindestbeleg |
|---|---|---|
| E0 | informell | Idee, Beobachtung, Zitat aus dem Gedächtnis |
| E1 | reproduzierbares Experiment | Code, Daten und Festlegung, von jedem nachlaufbar |
| E2 | erschöpfende endliche Prüfung | alle Fälle eines endlichen Bereichs durchgerechnet, mit Programm |
| E3 | mathematischer Beweis | schriftlicher Beweis mit allen Voraussetzungen |
| E4 | maschinell verifiziert | Lean-Beweis ohne `sorry` und ohne eigene Axiome; Repo, Commit, Satzname, Axiom-Bericht ([anker/README.md](../anker/README.md)) |

E2 gilt nur für den geprüften Bereich. „Bis 10⁹ geprüft" ist kein Satz über alle Zahlen.

## Neuheit – wie neu ist es?

| Marke | Bedeutung |
|---|---|
| BEKANNT | Stand der Literatur oder Technik; Quelle angegeben |
| NEU-HIER | in diesem Projekt zuerst festgehalten – ausdrücklich keine Aussage über die Literatur |
| NEU-OFFEN | Literaturrecherche begonnen, nicht abgeschlossen |
| NEU | nach dokumentierter Literatur- und Patentrecherche und unabhängiger Prüfung; nur zusammen mit P2 |

Eine Quelle „aus dem Gedächtnis" eines Menschen oder Agenten macht die Behauptung E0, bis sie an der Primärquelle geprüft ist. Auch eine an der Quelle gelesene Aussage bleibt E0, solange ihr Beweis nicht nachvollzogen ist. E3 trägt erst ein vollständiger Beweisweg; er darf auf einem gelesenen Satz der Literatur aufbauen.

## Prüfung – wer hat es geprüft?

| Marke | Bedeutung |
|---|---|
| P0 | nur vom Urheber geprüft, Mensch oder Agent |
| P1 | von einem zweiten Agenten oder Menschen auf anderem Weg gegengeprüft |
| P2 | von einer unabhängigen Fachperson außerhalb des Projekts geprüft |

Zwei Läufe desselben Programms sind P0, nicht P1 (Regel 6).

## Ausgänge

Drei Ausgänge schließen eine Aussage oder einen Weg ab:

| Ausgang | Bedeutung | Pflicht |
|---|---|---|
| WIDERLEGT | die Aussage ist falsch | Gegenbeispiel oder Gegenbeweis angeben |
| SACKGASSE | ein Weg ist unter den genannten Voraussetzungen ausgeschlossen | Voraussetzungen nennen; die Zielaussage selbst ist damit nicht widerlegt |
| GRENZE | mit der vorhandenen Evidenz nicht entscheidbar | die ununterscheidbaren Erklärungen nennen und was sie unterscheiden würde |

WIDERLEGT und SACKGASSE stehen als vierte Marke: `[E2 · BEKANNT · P1 · SACKGASSE]`. GRENZE ist eine eigene Aussageart im Logbuch.

## Aussagearten im Logbuch

| Art | Inhalt |
|---|---|
| HANDLUNG | was getan wurde |
| BEOBACHTUNG | was gemessen oder gesehen wurde |
| HYPOTHESE | was vermutet oder gefolgert wird |
| GRENZE | was mit der vorhandenen Evidenz nicht entschieden werden kann |
| VORHERSAGE | eine Festlegung vor dem Test, offen oder versiegelt |
| AUFDECKUNG | Offenlegung eines Siegels nach dem Test |
| ENTSCHEIDUNG | eine Festlegung über das Vorgehen |
| KORREKTUR | Berichtigung eines früheren Eintrags; nennt dessen Nummer |

„B folgt aus A" ist eine HYPOTHESE, solange kein Beweis (E3) vorliegt.

## Übersetzung älterer Marken

Für die Einordnung des Korpus:

| alt | Repo | neu |
|---|---|---|
| K | mod360-atlas | BEKANNT |
| V360 | mod360-atlas | E2 (für Modul 360) |
| NH | mod360-atlas | NEU-HIER |
| ?[O] | mod360-atlas | NEU-OFFEN |
| NEW | mod360-atlas | NEU |
| E0–E3 | mod360-atlas | E0–E3 |
| E4 (unabhängig reproduziert) | mod360-atlas | P1 oder P2 – E4 bedeutet hier Lean |
| AUTHOR_DERIVED | objekt-x-programm | P0 |
| EXTERNAL_REVIEW_OPEN | objekt-x-programm | P0 oder P1, P2 ausstehend |
| AUTHOR_DERIVED_NO_GO | objekt-x-programm | SACKGASSE · P0 |
| „unter H1–H4" | objekt-x-programm | „unter H1–H4" |
| ✅ | rh-maieutic-program | E3 |
| 🟡 | rh-maieutic-program | E3 · unter … |
| ✗ | rh-maieutic-program | WIDERLEGT |
| 🔴 ❓ 🌱 | rh-maieutic-program | offene Frage, kein Behauptungsstatus |
| Lean status: checked | project-phi | E4 |
| Beobachtung / bewiesen / offen | primzahlen-pinnwand | E1 / E3 / offene Frage |
