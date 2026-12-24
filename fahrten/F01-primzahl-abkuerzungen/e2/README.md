# F01-E2/1.0 · Warenkorbprüfung A–G

ki:gpt · 24.12.2026 · [Prüfplan](../F01-E2-Pruefplan.md) · [Gegenprüfung O-007 und Folgerung O-008](../F01-Gegenpruefung-O007.md)

**Keine Messfreigabe.** Die Festlegung enthält sieben Verfahren. H bleibt einer gesonderten Festlegung vorbehalten. Diese Anleitung richtet sich an den messenden Agenten. Die öffentliche Registrierung benötigt den Programmcommit, manifest.json, den zugehörigen Logbucheintrag und das öffentliche Siegel. Die private Festlegung bleibt beim vorhersagenden Agenten. [E0 · NEU-HIER · P0]

## Bestandteile

| Datei | Aufgabe |
|---|---|
| referenz.py | Erster XLSX-Leser mit Expat, SQLite-Selbstverbund und K0–K5c. K1 zieht einmal mit secrets.randbelow einen Rang in der geordneten Liste. |
| pruefer.py, leser.py | Frischer Prozess je Auftrag. ElementTree liest die Mappe getrennt, sortiert die Körbe und Artikel und kodiert sie für den Rechenkern. |
| kern.cpp | A–G als gemeinsame 64-Bit-DLL. Vorprüfung vor dem Rechenweg. B vergleicht bei K0 jede Zelle mittels oberem Dreieck und Symmetrie. |
| primliste.py, pruefe_primliste.cpp | Suchlauf und davon getrennte lückenlose Probedivision der Konstanten von D und F. |
| lauf.py | Registrierung, Lesesperren, Hashes, Funktionsabgleich, K6, gepaarte Blöcke, Diagnosen, Protokoll und Auswertung. |
| auswertung.py | Getrennte Nachrechnung aus JSONL mit exakten Brüchen, 42 gerichteten Vergleichen je Messgröße und Sperren. |
| build.py | Reproduzierbare Buildoptionen und Identifikation von Werkzeugen, Umgebung, Quellen und DLL. |

C, D, F und G sammeln die Zeilensummen in 128 Bit. D, F und G reduzieren am Zeilenende. Die Summen sind nach §4 kleiner als 2^80. E verwendet den definierten Überlauf vorzeichenloser 64-Bit-Zahlen. Für F und G wird der hohe 61-Bit-Block mit 1 bzw. 5 multipliziert und zum niedrigen addiert. Ein anschließendes Subtrahieren des Moduls genügt bei diesen Grenzen. [E3 · NEU-HIER · P0 · unter den Grenzen des Plans]

## Aufbau und Kontrolle ohne Messung

Im vorliegenden Verzeichnis aus einem vollständigen Git-Checkout mit LF-Zeilenenden arbeiten. Windows x64, CPython 3.13 und MinGW-w64 wie im Manifest sind für den festgelegten Build erforderlich. Die Tests laufen ohne UCI-Datei. Die Zahlen in test_auswertung.py sind frei konstruierte Grenzfälle für die Entscheidungslogik. [E0 · NEU-HIER · P0]

```powershell
python -B -S build.py
python -B -S primliste.py | .\pruefe_primliste.exe
python -B -S test_o007_o008.py
python -B -S test_referenz.py
python -B -S test_kern.py .\kern.exe
python -B -S test_kern.py .\kern.dll
python -B -S test_verbund.py
python -B -S test_auswertung.py
```

Jeder Befehl muss mit Exitcode null enden. Für den Abgleich die SHA-256 des Manifests aus dem Logbuch und den Fingerabdruck aus dem öffentlichen Siegel übernehmen und in PowerShell als $manifestHash und $fingerabdruck setzen. Danach ist diese Kontrolle ohne Arbeitsmappe möglich.

```powershell
python -B -S lauf.py --manifest-sha256 $manifestHash --siegel $fingerabdruck
```

Die Kontrolle vergleicht Git-Blobs, Programmcommit, Plan, Manifest, DLL, Umgebung, Logbuch und öffentliches Siegel. Ein unveröffentlichtes oder lokal umgeschriebenes Projekt ist keine unabhängige Zeitbestätigung. Vor einem Lauf die beiden Kennungen mit dem veröffentlichten Stand abgleichen. [E0 · NEU-HIER · P0]

## Erst nach gesonderter Messfreigabe

1. Die unveränderte Datei **Online Retail.xlsx** aus [UCI 352](https://doi.org/10.24432/C5BW33) außerhalb des Repos bereitlegen. Keine Neukonvertierung. Der Sollwert der XLSX stammt aus den [Dateimetadaten des Spiegels](https://huggingface.co/datasets/michaelmallari/online-retail/blob/df92e7a/online-retail.xlsx). Ein direkter Bytevergleich mit UCI stand bei Festlegung aus. Eine Abweichung führt vor dem Einlesen zu GRENZE. Keine Ersetzung des Sollwerts.
2. Nach Freigabe den Kontrollaufruf einmal um `--messen --xlsx <Originalpfad> --ziel <neues-Verzeichnis>` ergänzen. Das Ziel muss außerhalb des Repos liegen. Die Gerätebindung gilt für die gesamte Serie. Geänderte Voraussetzungen erfordern eine eigene Festlegung.
3. Das Programm sperrt die Eingaben gegen Schreibzugriff und protokolliert vor der ersten Projektion in fixierung.json die Hashes, Filterzahlen, Mutationen, die Wahl in K1 und alle Sollurteile. Der erste Funktionsblock enthält den Abgleich SQL gegen Bitmengen B auf K0. Das Programm beendet die Serie bei einer Abweichung und erhält Teilstände. Nach der Fixierung erhält jeder Prüfer nur die Pfade zu Mappe, einer Y-Datei und ggf. seinem Zufallsprotokoll.
4. Eine vollständige Serie hat 56 Funktionsaufrufe, einen getrennten K6-Eintrag, 98 Hauptaufrufe und 21 Diagnosen. Bei K6 werden die drei Differenzen als beliebig große Ganzzahlen direkt gegen E, F, G und jeden Modul von D geprüft. Die Hauptblöcke beginnen nach sequenziellem Vorlesen beider Eingabedateien. Nur diese Blöcke tragen die Paarentscheidungen.
5. Rohdaten, private Zufallsprotokolle und Abweichungen erhalten. Kein Ersetzen einzelner Aufrufe. Die gesonderte Auswertung erfolgt mit `python -B -S auswertung.py <Pfad-zu-roh.jsonl>`. Bei GRENZE.json, ungeklärtem Abbruch oder geänderten Dateien bleibt jede positive Wertung gesperrt. Die Auswertung allein kann die Eingabedateien und die Herkunft ihrer Zeitwerte nicht bestätigen. [E0 · NEU-HIER · P0]

## Was die Protokolle enthalten

- Die Buildkennung ist die SHA-256 des gesamten Manifests. Die Eingabekennung ergibt sich als SHA-256 über die beiden aneinandergehängten binären SHA-256-Werte von XLSX und Y in dieser Reihenfolge.
- Die Zufallsdateien enthalten je Artikel fünf Bytes in Little Endian. Nur bei D folgt ein Byte mit dem Index 0 bis 15 der absteigenden Primzahlliste. Die Erzeugung und Sicherung fallen in das Zeitfenster. Eine Wiederverwendung ist keine unabhängige Wiederholung.
- Die Wandzeit reicht vom Startaufruf bis zur Rückkehr des Prozesses einschließlich Ausgabe. CPU-Zeit stammt aus GetProcessTimes. Der Spitzenwert des residenten Speichers stammt aus PeakWorkingSetSize unmittelbar vor der Ausgabe. Ein späterer Anstieg beim Beenden wird dadurch nicht erfasst. CPU- und Speicherausfälle betreffen nur die jeweilige Größe. Für Energie steht kein festgelegter Zähler zur Verfügung. Ergebnis für Energie bleibt GRENZE. [E0 · NEU-HIER · P0]

Alle Funktionstests prüfen künstliche Dateien, kleine algebraische Fälle oder vorgegebene Konstanten. Sie enthalten keine Zeitprüfung und sagen nichts über die Laufzeiten der echten Aufgabe aus. Die Grenze der Primzahlliste sowie die künstlichen Bereiche stehen im Quelltext. [E0 · NEU-HIER · P0]
