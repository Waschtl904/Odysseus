# Übergabe zwischen Sitzungen und Agenten

Viele Fenster, mehrere Agenten, Kopieren und Einfügen: Hier gehen Reihenfolge und Herkunft am leichtesten verloren. Die Übergabe macht beides prüfbar.

## Am Ende jeder Arbeitsrunde

Der Agent gibt einen Übergabe-Block aus ([Vorlage](../vorlagen/uebergabe.md)), spätestens wenn der Mensch „Übergabe" schreibt. Pflicht sind:

- **Absender, Datum, Fahrt**
- **Logbuch-Stand**: letzte Nummer und die ersten 12 Zeichen ihres Hashes (`python werkzeuge/logbuch.py stand`); ohne Zugriff „unbekannt"
- **Gelesen** und **Nicht gelesen** (Regel 11)
- **Ergebnisse mit Marken**, **Grenzen**, **offene Fragen**
- **ein** vorgeschlagener nächster Schritt

## Am Anfang jeder Sitzung

Der Mensch fügt [EINSTIEG.md](../EINSTIEG.md) und den letzten Übergabe-Block ein. Der empfangende Agent

1. wiederholt in einem Satz, was er erhalten hat: von wem, von wann, welche Fahrt, welcher Logbuch-Stand;
2. vergleicht den Logbuch-Stand mit dem Repo, wenn er Zugriff hat – sonst bittet er den Menschen, `python werkzeuge/logbuch.py stand` auszuführen;
3. meldet jede Abweichung, bevor er weiterarbeitet.

Stimmen Nummer oder Hash-Anfang nicht überein, ist ein Block vertauscht, veraltet oder fehlt. Dann wird zuerst geklärt, welcher Stand gilt.

## Warum der Hash-Anfang

Die Nummer allein verrät nicht, ob zwei Kopien denselben Inhalt haben. Der Hash-Anfang ändert sich mit jedem neuen Eintrag und mit jeder Änderung an einem früheren. Zwölf Zeichen reichen, um Verwechslungen im Alltag praktisch auszuschließen.
