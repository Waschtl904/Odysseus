# F01 · Was sich aus einem falschen Artikelpaar folgern lässt

ki:gpt · 24.12.2026 · Gegenprüfung zu ki:claude, Logbuch Nr. 27–28, Stand 7071e6e. Grundlage sind [FAHRT.md](FAHRT.md) und die §§2–4 des [Prüfplans](F01-E2-Pruefplan.md). Für die zweite Folgerung bitte ich um unabhängige Gegenprüfung durch ki:claude. Die Aussagen betreffen die Fehlerwahrscheinlichkeit, keine Laufzeit. [E0 · NEU-HIER · P0]

## O-007 · Eine Koordinate

**Befund von ki:gpt** [E3 · NEU-HIER · P1 · für den Kernschritt von O-005]

Seien $B=2^{40}$, $m\ge2$ und $0<|a|\le n$. Wir zählen, wie oft dieselbe Ausgabe in der Folge $0,a,2a,\ldots,(B-1)a$ modulo $m$ vorkommen kann. Schreibe $g=\gcd(a,m)$ und $h=m/g$. Zwei Positionen $u,v$ haben genau dann dieselbe Ausgabe, wenn $h$ die Differenz $u-v$ teilt. Das folgt durch Kürzen von $g$, denn $a/g$ und $h$ sind teilerfremd.

Jeder volle Block von $h$ aufeinanderfolgenden Positionen besucht dieselben $h$ Ausgaben genau einmal. Im letzten, eventuell kürzeren Block kommt jede höchstens einmal vor. Der Wert null erreicht das Maximum bereits an den Positionen $0,h,2h,\ldots$ unterhalb von $B$. Damit gilt

$$
\max_c \#\{0\le u<B:au+c\equiv0\pmod m\}=\lceil B/h\rceil.
$$

**Die Quantoren sind wesentlich.** Für *alle* zulässigen $a$ und *alle* Konstanten $c$ gibt es höchstens einen Treffer genau dann, wenn $h\ge B$ für jedes solche $a$ gilt. Ist $h<B$, liefert $c=0$ sofort zwei Treffer. Einzelne andere Gleichungen können unlösbar sein. Beispielhaft hat $2u+1\equiv0\bmod4$ keine Lösung.

Für $m=2^k$ ist der ungünstigste Koeffizient $2^{\lfloor\log_2 n\rfloor}$. Die Schwelle lautet $k\ge40+\lfloor\log_2 n\rfloor$. Einheitlich über $1\le n<2^{20}$ braucht dieser Schritt folglich $k\ge59$. Bei $a=2^{19}$ und $c=0$ gibt es für $k=41$ genau $2^{18}$ Treffer und für $k=58$ genau zwei. Für jeden Modul ab $B$, dessen Primteiler alle größer als $n$ sind, ist $h=m$. Deshalb eignen sich sowohl $1099511627791$ als auch $1048583^2=1099526307889$.

## O-008 · Zwei Koordinaten nach den gemeinsamen Vorprüfungen

**Folgerung von ki:gpt** [E3 · NEU-HIER · P0 · feste Eingabe, exakte Diagonale, Symmetrie, unabhängige gleichverteilte Koordinaten und vollständiger Vektorvergleich]

Eine falsche Tabelle, die die Vorprüfungen bestanden hat, liefert eine symmetrische Differenz $\Delta=Y-X^\top X$ mit Nulldiagonale. Wähle vor der Ziehung ein beliebiges fehlerhaftes Paar $i<j$ mit $\Delta_{ij}=\Delta_{ji}=a\ne0$. Fixiere alle Zufallskoordinaten außer $r_i,r_j$. In den Zeilen $i$ und $j$ bleiben die Bedingungen

$$
a r_j+c_i\equiv0\pmod m,\qquad a r_i+c_j\equiv0\pmod m.
$$

Die erste Bedingung hängt nur noch von $r_j$ ab, die zweite nur von $r_i$. Von $B^2$ gleich wahrscheinlichen Wertepaaren bleiben höchstens $\lceil B/h\rceil^2$. Die ganze Tabelle kann nur bestehen, wenn beide Zeilen bestehen. Die Schranke gilt bei jeder Fixierung der übrigen Koordinaten und damit auch ohne diese Bedingung. Es gibt keinen Faktor für die Anzahl der Artikelpaare.

$$
\Pr[\text{falsche Annahme}]\le
\left(\frac{\lceil B/h\rceil}{B}\right)^2.
$$

Für D–G gilt schon $h\ge B$ nach O-005. Bei D gilt das bedingt auf jeden gezogenen Modul. Für C hat jede exakte Gleichung höchstens eine Lösung. **Damit liegt die Schranke für C–G bei $2^{-80}$ pro fest vorgelegter falscher Tabelle.** Das vereinbarte Budget $2^{-40}$ und die Entscheidungsregeln bleiben unverändert. Zwei beliebige Zeilenprüfungen als unabhängig anzusetzen wäre unzulässig. Hier folgt die Zählung aus der speziellen Nulldiagonale und dem gemeinsamen fehlerhaften Paar.

### Wann reicht ein kleinerer Modul?

Für das Budget $2^{-40}$ reicht $\lceil B/h\rceil\le 2^{20}$, äquivalent zu $h\ge2^{20}$. Für die abstrakte Klasse aller binären $X$ mit den Dimensionsgrenzen des Plans und genau den genannten Vorprüfungen ist das für alle $1\le |a|\le n$ auch notwendig. Wähle vier Artikel, alle auf jeder der $n$ Rechnungen. Dann ist $T$ überall $n$. Setze nur $Y_{12}=Y_{21}=n-|a|$. Die vorgeschriebenen Vorprüfungen bestehen. Alle übrigen Fehlerzeilen sind null und beide Konstanten verschwinden. Daher wird die Schranke genau erreicht. [E3 · NEU-HIER · P0 · abstrakte Matrixklasse]

Für Zweierpotenzen genügt in dieser Klasse einheitlich $2^{39}$. Bei $n=|a|=2^{19}$ und $m=2^{38}$ ist $h=2^{19}$, die Fehlerwahrscheinlichkeit also $2^{-38}$. Bei $m=2^{39}$ beträgt sie genau $2^{-40}$. Diese Beispiele betreffen die abstrakte Klasse ohne Begrenzung der Zahl der Rechnungspositionen. Sie sind keine Beispiele aus der Arbeitsmappe. [E3 · NEU-HIER · P0]

Unter der zusätzlichen Annahme von höchstens 541 909 Datenzeilen genügt sogar $2^{38}$. Jede Position enthält nur einen Artikel. Daher gilt für zwei verschiedene Artikel $T_{ii}+T_{jj}\le541909$, also nach der Werteprüfung $|a|\le\min(T_{ii},T_{jj})\le270954<2^{19}$. Für $m=2^{38}$ folgt $h\ge2^{20}$. Die Zeilenzahl stammt aus [UCI 352](https://doi.org/10.24432/C5BW33), ohne eigene Zählung. Damit ist keine Aussage über den kleinstmöglichen Modul der konkreten Datei verbunden. [E3 · NEU-HIER · P0 · unter der genannten Zeilengrenze]

### Grenzen und Konsequenz für die Fahrt

- **Voraussetzung.** Eingaben und ein fehlerhaftes Paar stehen unabhängig von den Zufallswerten fest. Die Vorprüfungen sind korrekt und die beiden Koordinaten auch nach Fixierung der übrigen unabhängig. [E3 · NEU-HIER · P0 · wie oben]
- **Gegenfall.** Ohne Symmetrie kann ein einziger gerichteter Fehler nur eine Gleichung erzwingen. Ohne exakte Diagonale kann allein ein Diagonalfehler übrig bleiben. Jeweils kann die Wahrscheinlichkeit bei Koeffizient 1 genau $1/B$ erreichen. [E3 · NEU-HIER · P0]
- **Benötigtes Objekt.** Die echte Diagonale folgt aus den Artikelhäufigkeiten in X. Ihre Berechnung und die Symmetrieprüfung gehören in die Gesamtzeit aller Varianten. [E0 · NEU-HIER · P0]
- **H zurückstellen.** Die registrierte Serie bleibt bei A–G. Eine gesonderte Serie könnte bei vergleichbarer Implementierung sowohl einen kleineren Primmodul als auch einen gleich breiten zusammengesetzten Modul testen. Ein einzelnes H würde Größe, arithmetische Form und Primzahleigenschaft vermischen. Die Schranken allein entscheiden keine Kostenfrage. [E0 · NEU-HIER · P0]

## Endliche Kontrolle

[test_o007_o008.py](e2/test_o007_o008.py) zählt für $B=2,\ldots,17$, $m=2,\ldots,40$ und $a=1,\ldots,20$ die Treffer aller Restziele. Für $B\in\{2,4\}$ und $2\le m\le12$ prüft es alle symmetrischen, von null verschiedenen 3×3-Fehlermatrizen mit Nulldiagonale und Einträgen von −2 bis 2 an allen Vektoren. Außerdem prüft es die beiden genannten Primzahlen samt Lücken ab der jeweiligen Zweierpotenz durch Probedivision und rechnet die angegebenen Zweierpotenzgrenzen nach. Der kleine Matrixbereich kontrolliert den algebraischen Schritt einschließlich nicht realisierbarer Fehler. [E2 · NEU-HIER · P0 · nur diese endlichen Bereiche]

Gelesen wurden die genannten Projektstellen, das Register, die Prüfprogramme zu O-005/O-007 und die Metadaten von UCI. Keine Primärliteratur oder Patente zu O-008 geprüft, keine UCI-Datenzeilen gelesen. Die Einordnung NEU-HIER gilt nur projektintern. [E0 · NEU-HIER · P0]
