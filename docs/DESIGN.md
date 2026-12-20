# Entwurf

Entwurfsentscheidungen, Maße und Abweichungen vom Auftrag. Alle Zahlen in Einheiten bei 1000 Einheiten pro Geviert.

## Gemeinsame Metriken

| Maß | Moritz Pulse | Moritz Beat | Moritz Beat Italic | Moritz Rhythm | Moritz Rhythm Italic |
|---|---:|---:|---:|---:|---:|
| Versalhöhe | 700 | 700 | 700 | 700 | 700 |
| x-Höhe | 525 | 520 | 520 | 520 | 520 |
| Oberlänge | 750 | 750 | 750 | 750 | 750 |
| Unterlänge | −210 | −210 | −210 | −210 | −210 |
| Zeile oben (hhea, OS/2 typo, win) | 950 | 950 | 950 | 950 | 950 |
| Zeile unten (hhea, OS/2 typo, win) | −250 | −250 | −250 | −250 | −250 |
| Zeilenabstand (lineGap) | 0 | 0 | 0 | 0 | 0 |
| Unterstreichung (Lage / Stärke) | −110 / 64 | −110 / 64 | −110 / 64 | −110 / 64 | −110 / 64 |
| Neigung | 0° | 0° | 10° | 0° | 10° |

Die Zeilenmaße sind in allen Font-Dateien identisch, `USE_TYPO_METRICS` ist gesetzt. Die Zeile ist damit 1200 Einheiten hoch (Zeilenhöhe 1,2). Der höchste Umriss ist ĥ (939 in Moritz Pulse Black), der tiefste der Unterstrich und die Klammern (−240).

Die x-Höhe der Display liegt bei 525 statt 520, weil das genau 15 Rastereinheiten der Wortmarke sind (20 Einheiten = Versalhöhe).

## Baukasten

Jede Form ist ein Skelett aus Geraden und Bögen. Ein elliptischer Stift zieht es aus: `hx` ist die halbe Stärke senkrechter, `hy` die halbe Stärke waagerechter Striche. Dadurch sind Waagerechte von selbst etwas dünner als Senkrechte, und Rundungen haben überall die passende Stärke – auch nach dem Neigen für die Kursive, denn geneigt wird das Skelett, nicht der fertige Umriss.

Weitere Mittel:

- **Stärkefaktor je Knoten**: Bögen beginnen im Stamm ausgedünnt (Text: Faktor 0,90 im ExtraLight bis 0,58 im Bold), damit die Anschlüsse in fetten Schnitten nicht zulaufen.
- **Kappen**: Strichenden sind stumpf; die Schnittrichtung ist wählbar (Schrägen enden waagerecht). In Moritz Beat sind die beiden Ecken jedes Strichendes leicht gerundet (Radius 5 bis 17).
- **Überhang**: Rundungen in Moritz Beat ragen 9 bis 12 Einheiten über Grundlinie und x-Höhe hinaus.
- **Dreistöckige Kleinbuchstaben** der Display (a, e, s) bekommen im Black dünnere Balken, damit zwei Innenräume von je mindestens 58 Einheiten bleiben.
- **Mittelbalken** (A, B, E, H, 8) sind in den fetten Schnitten bis 14 % dünner als die Außenbalken.
- **Schrägen** sind bis 10 % dünner als Stämme.

Die Master unterscheiden sich nur in Zahlenwerten, nie im Aufbau. Deshalb sind alle Master punktkompatibel, und überlappende Striche bleiben in den Mastern und in den variablen Fonts als eigene Konturen stehen. In den statischen Schnitten entfernt der Bau die Überlappungen.

## Moritz Pulse (Display)

Rechteck-Groteske auf dem 20er-Raster der Wortmarke: 1 Rastereinheit = 35 Einheiten. Master bei 200, 400, 700 und 900; Medium 500 ist zwischen Regular und Bold interpoliert.

| Schnitt | Stamm | Balken | Eckradius außen | Breitenfaktor | Vorbreite gerader Stämme |
|---|---:|---:|---:|---:|---:|
| ExtraLight 200 | 32 | 32 | 188 | 0,93 | 82 |
| Regular 400 | 78 | 75 | 196 | 0,96 | 72 |
| Medium 500 | 94 | 89 | 198 | 0,97 | 68 |
| Bold 700 | 126 | 117 | 203 | 1,00 | 60 |
| Black 900 | 184 | 156 | 214 | 1,07 | 50 |

Entscheidungen:

- **Versalien**: M, O, R, I, T, Z, L, A, B, S folgen der Wortmarke. A und M sind beide Bögen; A trägt den Querbalken, M den kurzen Mittelstamm und ist breiter.
- **K und k** haben geknickte Arme (waagerecht, 45 Grad, senkrecht) wie das Bein des R. Von Moritz so bestätigt.
- **Kleinbuchstaben**: n, h, m, u, b, d, p, q haben an der Stammseite eine spitze, an der anderen Seite eine runde Ecke – wie R, P und B der Wortmarke. a ist zweistöckig, g einstöckig mit geradem Abstrich und Haken.
- **Ziffern**: Die 0 ist schmaler als das O und hat einen sehr großen Eckradius (Pillenform). Die 1 hat eine schräge Fahne mit flacher Oberkante, die 2 und die 7 eine Schräge, die 4 ist oben offen, die 5 hat links oben eine spitze Ecke.
- **Unterscheidung**: O breit mit kleinem Radius, 0 schmal mit großem Radius, D mit spitzen Ecken links und großem Radius rechts, Q mit Schrägstrich. B mit gerader linker Kante, 8 aus zwei Ringen mit Taille. I ist ein reiner Stamm, l hat unten einen Bogen nach rechts, 1 die Fahne. S ist rundum gerundet, 5 hat die spitze Ecke.
- **Punkte** sind Quadrate mit leicht gerundeten Ecken, Komma und Anführungszeichen schräge Striche.
- **&** ist als Et-Form konstruiert (oben ein offener Bogen, unten ein Bauch, dessen Stamm den Mittelbalken kreuzt), damit es ohne spitze Winkel in den Baukasten passt.
- **@** ist ein Kreisring mit dem kleinen a der Display.
- **ss01** ersetzt O (und alle Akzent-O) durch das O mit Zeitmarke.

Abweichungen von der Wortmarke im Bold („MORITZLABS“):

- Die waagerechten Balken sind 117 statt 126 stark (optischer Ausgleich), die Mittelbalken von A und B noch etwas dünner.
- Die Buchstabenabstände sind nicht einheitlich 3,4 Rastereinheiten: T, Z und L haben offene Seiten mit kleinerer Vorbreite, dazu kommt Kerning. Das gesetzte Wort ist etwa 3 % schmaler als die Wortmarke.
- Das Z hat dieselbe Geometrie wie in der Wortmarke; seine Gehrungsspitzen liegen innerhalb der Dickte, statt in die Nachbarbuchstaben zu ragen.
- Das O trägt die Zeitmarke nur über `ss01`.

Das Blatt `specimen/display/logo-abgleich-*.svg` legt Schrift und Wortmarke übereinander.

## Moritz Beat (Text)

Grotesk mit leicht eckig gespannten Rundungen: Viertelbögen als kubische Kurven mit Griff-Faktor 0,60 (Kreis: 0,5523). Master bei 200, 300, 400 und 700; Medium und SemiBold sind interpoliert. Der Master bei 300 trägt die Standardlage des variablen Fonts: Light ist das voreingestellte Gewicht.

| Schnitt | Stamm | Balken | Versalstamm | Breitenfaktor | Vorbreite gerade | Vorbreite rund |
|---|---:|---:|---:|---:|---:|---:|
| ExtraLight 200 | 38 | 36 | 40 | 0,955 | 80 | 52 |
| Light 300 | 59 | 54 | 62 | 0,978 | 74 | 46 |
| Regular 400 | 80 | 71 | 86 | 1,000 | 68 | 40 |
| Medium 500 | 99 | 86 | 107 | 1,025 | 62 | 36 |
| SemiBold 600 | 119 | 100 | 128 | 1,050 | 56 | 31 |
| Bold 700 | 138 | 113 | 149 | 1,075 | 50 | 27 |

Entscheidungen:

- Zweistöckiges a, einstöckiges g, l mit Bogen nach rechts, 1 mit Fahne und flacher Oberkante.
- c: seit Version 1.3 etwas breiter, 490 statt 468 Einheiten Nennbreite im Regular (Wunsch von Moritz, 20.12.2026). Das breitere c gilt auch für ç, ć, ĉ, ċ, č, ¢ und die Kursive; Moritz Code behält das alte c (`c_breite` in `sources/mono/formen.py`).
- Offene Öffnungen bei a, c, e, s; die Enden sind quer zum Strich geschnitten.
- a: Der Bauch läuft oben als gerader Balken in voller Stärke in den Stamm. Ober- und Unterkante sind waagerecht, ohne Verjüngung und ohne Knick (Wunsch von Moritz, 14.12.2026).
- z, Z, 2, 4, 7: Die Schräge endet an der Innenkante des Balkens, an den sie stößt, und ihre Außenkante trifft dort das Balkenende. Kein Balken steht über die Schräge hinaus.
- S, s und $: Das Rückgrat verlässt jede Wende in einer Kurve, deren Krümmung gleichmäßig auf null abnimmt, und läuft als Gerade durch die Mitte. Die Gerade ist 5 Grad steiler als die flachste Lösung ohne Gerade (Neigung der Mitte im Versal-S: 14 Grad im ExtraLight, 18,5 Grad im Bold). Jede Hälfte hat nur eine Krümmungsrichtung; die Mitte ist in den fetten Schnitten bis 5 % kräftiger ausgezogen, weil der Stift quer schmaler ist.
- Die 0 ist deutlich schmaler als das O (Dickte der Null 641, des O 796 im Regular; Tabellenziffern 632); die durchgestrichene Null kommt über `zero`.
- Punkte sind leicht eckig gespannte Kreise, passend zum i-Punkt. Komma, Anführungszeichen und Apostroph sind schlichte, leicht schräge Striche: „ ‚ , ’ ” neigen sich wie /, “ und ‘ gespiegelt.
- @: das kleine a der Familie (auf 64 % verkleinert); sein Stamm läuft unten nach rechts heraus, steigt rechts in den Bogen und zieht außen herum. Der Bogen bleibt rechts unten offen. Bis zum 14.12.2026 war das @ ein geschlossener Ring mit eingestelltem a; Moritz wollte ein richtiges At-Zeichen.
- ™: T und M auf 40 % verkleinert, darunter ein Unterstrich. ª, º und № tragen denselben Unterstrich.

## Moritz Beat Italic (Kursive)

- Die Kursive ist Moritz Beat eins zu eins, nur um 10 Grad geneigt: jede Glyphe, auch Satzzeichen, Symbole, Währung, Pfeile und Akzente. Keine eigenen kursiven Formen. So entschieden von Moritz am 14.12.2026, nachdem die erste Fassung (einstöckiges a, Ein- und Ausläufe an den Stämmen) neben Moritz Beat zu verschieden aussah.
- Geneigt wird um die halbe x-Höhe. Zwei Wege führen zum selben Ort (`sources/cursive/bau.py`):
  - Skelett geneigt: Die Mittellinie der Striche wird geneigt, dann zieht der Stift aus. Die Strichstärken in den Rundungen bleiben gleichmäßig. Das gilt für alle Buchstaben und Ziffern und die meisten übrigen Zeichen.
  - Umriss geneigt: Der fertige Umriss von Moritz Beat wird geneigt. Das gilt für 28 Zeichen (Klammern, Pfeile, <, >, ×, @, ©, ®, ª, º, %, ‰, ™, № und einige Symbole; Liste in `docs/ZEICHEN.md`), deren Rezepte spiegeln, drehen oder verkleinerte Buchstaben einsetzen. Hier werden schräge Striche und Bögen auf einer Seite bis rund 9 % kräftiger, auf der anderen ebenso viel dünner.
  - Welcher Weg gilt, entscheidet der Bau: Das geneigte Skelett gilt nur, wenn sein Umriss in allen drei Mastern höchstens 11 % der Stammstärke vom geneigten Umriss entfernt liegt und Ober- und Unterkante auf 2,5 Einheiten stimmen.
- Dickten, Vor- und Nachbreiten und Anker sind dieselben wie in Moritz Beat. Geneigte Stämme sind waagerecht gemessen rund 1 % breiter; der Umriss wird in die Dickte von Moritz Beat eingemittet.
- Das Kerning ist das von Moritz Beat: Eine Neigung lässt die waagerechten Abstände zweier Zeichen in jeder Höhe gleich.
- Namen: Die Kursive ist der Stil „Italic“ der Familie Moritz Beat („Moritz Beat Italic“, „Moritz Beat Bold Italic“, Dateien `MoritzBeat-Italic`, `MoritzBeat-BoldItalic` …). Der Stilname steht in `sources/config.py` (`CURSIVE_STIL`).

## Moritz Code

Die dicktengleiche Schrift für Code, Terminal, Kennungen und Tabellen. Sie baut auf Moritz Beat auf, soll aber dünner und technischer sein (Vorgabe von Moritz, 14.12.2026). Eigene Familie mit sechs Gewichten (variabel `wght` 200–700), ohne Kursive.

- **Zelle**: Jedes Zeichen ist 600 Einheiten breit, auch alle Leerzeichen. Kombinierende Akzente und U+200B haben die Dickte null. Höhen und Zeilenmaße sind die von Moritz Beat.
- **Stammstärke**: 34 / 60 / 106 bei 200 / 400 / 700. Regular entspricht damit Moritz Beat Light (59), Bold liegt zwischen Medium und SemiBold von Moritz Beat.
- **Technischer Ton**: Die Bögen sind mit Griff-Faktor 0,66 eckiger gespannt als in Moritz Beat (0,60).
- **Einpassen** (`sources/mono/bau.py`): Die ganze Schrift wird für Zugwerte von 0,44 bis 1,20 gebaut; je Glyphe gilt der Bau, dessen zusammengeschobene Dickte der Zelle am nächsten kommt. Der Rest verteilt sich gleichmäßig auf beide Seiten. Vor dem Zusammenschieben ist der Stift waagerecht um den Kehrwert breiter; rechnerisch ist das dasselbe, als würde das Skelett schmaler gezeichnet und mit dem normalen Stift ausgezogen. Die Strichstärken bleiben also erhalten.
- **Züge**: Kleinbuchstaben liegen zwischen etwa 0,94 und 1,16, Versalien zwischen 0,74 und 1,06, m, M und W bei rund 0,65, æ, œ, Œ, ‰ und № bei 0,5 bis 0,6. Buchstaben und Ziffern dürfen bis 1,16 breiter gezogen werden, Satzzeichen und Symbole werden nur eingemittet.
- **Leichtere Striche in dichten Zeichen**: Unter Zug 0,74 nimmt die Strichstärke ab, bis auf 76 % bei Zug 0,44. So bleiben die Innenräume von m, w, M, W, æ und œ offen.
- **Eigene Formen** (`sources/mono/formen.py`): I mit Kopf- und Fußbalken; l mit Fahne links oben und Bogen nach rechts; 1 mit Fuß; i und j mit Fahne, i dazu mit Fuß; r mit Fahne und Fuß; f und t mit breiteren Armen, f mit Fuß. I, l, 1 und | sind damit eindeutig; die übrigen stünden sonst als einzelner Strich in der Zelle.
- **Null**: immer durchgestrichen. O und 0 sind in der Zelle fast gleich breit und sonst kaum zu unterscheiden. Das Feature `zero` bleibt ohne sichtbare Wirkung erhalten.
- **Akzentbuchstaben und zusammengesetzte Zeichen** sind als volle Umrisse gespeichert, nicht als Komponenten: Grundbuchstabe und Akzent werden gemeinsam eingepasst.
- **Kein Kerning.** Akzentpositionierung (`mark`, `mkmk`) und alle übrigen Features sind vorhanden; `frac` setzt Zähler, Bruchstrich und Nenner in je eine Zelle.
- **Kennzeichen**: `post.isFixedPitch` und Panose-Verhältnis 9, damit Terminals und Editoren die Schrift als dicktengleich anbieten.

## Moritz Rhythm (Serifenschrift)

Die Serifenschrift für Lesetexte. Sie baut auf Moritz Beat auf (Vorgabe von Moritz, 20.12.2026): dieselben Skelette, Höhen, Breiten und Zeilenmaße, dieselben sechs Gewichte mit Light 300 als Voreinstellung (`SERIF_STANDARD` in `sources/config.py`). Eigen sind der Stift, die Strichenden und einige Formen. Master bei 200, 300, 400 und 700.

| Schnitt | Stamm | Haarstrich | Serife: Dicke / Ausladung / Kehle | Tropfen (Radius) | dünne Schrägen | Eckradius Strichende |
|---|---:|---:|---:|---:|---:|---:|
| ExtraLight 200 | 38 | 24 | 31 / 40 / 10 | 29 | 72 % | 3 |
| Light 300 | 59 | 31 | 41 / 47 / 13 | 42 | 63 % | 4 |
| Regular 400 | 80 | 35 | 46 / 54 / 16 | 53 | 54 % | 5 |
| Medium 500 | 99 | 41 | 53 / 57 / 18 | 62 | 51 % | 6 |
| SemiBold 600 | 119 | 46 | 60 / 59 / 20 | 70 | 49 % | 6 |
| Bold 700 | 138 | 50 | 65 / 62 / 22 | 77 | 46 % | 7 |

- **Kontrast**: Der elliptische Stift ist flach (`hy` = 62 % von `hx` im ExtraLight, 44 % im Regular, 36 % im Bold). Senkrechte sind kräftig, Waagerechte fein; die Rundungen bekommen dadurch eine senkrechte Achse, ohne dass sich ein Skelett ändert.
- **Schrägen im Wechsel**: Was von links unten nach rechts oben läuft, ist dünn (v, w, x, y, k, A, K, V, W, X, Y, Æ), dazu der linke Stamm und die steigende Schräge des M und die Stämme von N und Ŋ. Endet ein kräftiger Strich mitten auf einem dünnen (y), wird er an dessen Mittellinie abgeschnitten.
- **Serifen-Werkstatt** (`sources/serif/serifen.py`): Die Rezepte von Moritz Beat zeichnen, die Glyphe merkt sich jeden Strich (`Glyphe.strich`, nur wenn der Parameter `striche_merken` gesetzt ist), und die Werkstatt setzt an den Strichenden an. Welche Form wohin kommt, steht in `Regeln` (`sources/serif/formen.py`) oder folgt aus der Lage: freie Stammenden bekommen Füße und Kopfserifen, Versalien an Ecken mit Arm oder Bauch halbe Serifen, freie Enden der Schrägen in den genannten Zeichen waagerechte Serifen. Entschieden wird einmal je Zeichen am Regular-Schnitt; so haben alle Master dieselbe Punktstruktur.
- **Serifen**: geometrische Keile (Entscheidung von Moritz am 20.12.2026 aus drei Varianten: Platte, Keil, Haarserife). Die Unterseite liegt flach auf der Grundlinie, die Oberseite läuft als Gerade von der Spitze (45 % der Dicke) zum Strich. Jede Ecke ist kontrolliert gerundet: Die Rundung beginnt und endet tangential auf den beiden Geraden (`_keil` und `_zug` in `sources/serif/serifen.py`). Die Ecken an der Spitze haben 2 bis 4 Einheiten Radius, die Kehle zwischen Oberseite und Stamm 10 bis 22 Einheiten auf jeder Geraden. Eine frühere Fassung mit geschwungener Kehle, schräger Stirn und hohler Unterseite wirkte zu weich und wurde verworfen.
- **Kopfserifen** der Kleinbuchstaben (h, i, j, k, l, m, n, p, r, u, b, d): nur nach links, mit fallender Oberkante (Steigung 0,24 bis 0,18); der Stamm ist oben in derselben Neigung geschnitten und ragt dadurch 4 bis 12 Einheiten über die x-Höhe bzw. Oberlänge.
- **Halbe Serifen**: a, d und u unten nur nach rechts; E, F, L, B, D, P, R, M, N und Ŋ an den Ecken mit Arm oder Bauch nur nach außen.
- **Serifen an Schrägen** (v, w, x, y, k, A, K, R, V, W, X, Y, Æ): Am Ende einer Schräge ist eine Seite stumpf (die Schräge läuft von der Serife weg), die andere spitz (sie lehnt sich über die Serife). Stumpf: Keil mit 72 % der Ausladung und voller Kehle. Spitz: eine kurze, fast gleich dicke Platte (30 % der Ausladung, gemessen ab der Stelle, an der die Schräge auf Höhe der Serifenoberkante steht). So entstehen im spitzen Winkel keine Haken und Stufen. Die Schrägen haben dafür 65 % der Ausladung mehr Vorbreite.
- **Bärte**: senkrechte Keilserifen an den Armenden von E, F, L, T, Z, z, Æ, Œ, 2 und 7. Die Bogenenden von s, S, C und G sind nur quer geschnitten.
- **Tropfen** an den Bogenenden von a, c, f, ſ, r, j, ȷ, g (Ohr), J, ƒ, 2, 3, 5, 6, 9 und ?: ein Kreis, dessen Außenkante die Außenkante des Strichs fortsetzt, und eine Kehle, die ihn auf der Innenseite tangential an den Strich anschließt. So wächst der Tropfen aus dem Strich, statt als Kugel daran zu sitzen.
- **Strichenden**: Freie Enden haben kleine, runde Ecken (Radius 3 bis 7; Moritz Beat: 5 bis 17).
- **Eigene Formen**: l als gerader Stamm mit Kopf- und Fußserife; g zweistöckig mit Ohr; J mit Unterlänge (14 % der Versalhöhe); Q mit einem Schwanz, der dünn am tiefsten Punkt des Bogens ansetzt, unter der Grundlinie anschwillt und spitz ausläuft (er darf in den Raum des nächsten Zeichens ragen); C und G mit weiter herumgezogenem Bogen (Enden bei 56 und −52 Grad statt 40 Grad), damit die Bogenenden flacher auslaufen; æ und œ aus den Formen dieser Schrift (das a im æ ohne Serife unten).
- **Zurichtung**: Gerade Stämme haben 30 % der Serifen-Ausladung mehr Vorbreite, Schrägen 65 %. Stämme bleiben, wo das Rezept sie setzt; ragt eine Serife näher als 16 bis 24 Einheiten an den Rand, rückt das Zeichen nach. Danach gleicht dasselbe Verfahren wie bei Moritz Beat die Seiten an n, o, H und O an, und das Kerning wird aus den Umrissen mit Serifen berechnet.

## Moritz Rhythm Italic

Wie Moritz Beat Italic (Wunsch von Moritz, 20.12.2026): Moritz Rhythm eins zu eins, nur um 10 Grad geneigt, jede Glyphe, mit denselben Dickten, Vor- und Nachbreiten, Ankern und demselben Kerning (`sources/serifcursive/bau.py`). Wo es geht, wird das Skelett geneigt und erst dann ausgezogen; die Serifen-Werkstatt setzt an den geneigten Strichen an, Serifen, Bärte und Tropfen neigen sich mit. Sonst wird der fertige Umriss von Moritz Rhythm geneigt (Liste in `docs/ZEICHEN.md`). Es gilt derselbe Vergleich wie bei Moritz Beat Italic.

## Zurichtung und Kerning

Eigenes Verfahren in `sources/baukasten/kerning.py`:

1. **Vor- und Nachbreiten** setzt jedes Rezept nach der Form der Seite (gerader Stamm, Rundung, offene Seite, Schräge), gemessen ab der äußersten Kante des Umrisses.
2. **Abgleich**: Aus den fertigen Umrissen werden Seitenprofile gelesen (Abstand der Form vom Rand der Dickte in Schritten von 10 Einheiten). Für ein Paar zählt der Kantenabstand plus 55 % der mittleren Einbuchtung. Einbuchtungen zählen nur, soweit sie nach oben oder unten offen sind, und höchstens bis zur Tiefe der vierfachen Stamm-Vorbreite. Bezug sind n–n für Kleinbuchstaben und H–H für Versalien und Ziffern. Jede Seite eines Buchstabens wird so verschoben, dass sie neben n und o (bzw. H und O) im Mittel keinen Ausgleich braucht – begrenzt auf −32 % bis +50 % der Stamm-Vorbreite.
3. **Kerning**: Dasselbe Maß für jedes Paar von Klassen; die Differenz zum Bezug ist der Kerning-Wert. Ein Mindestabstand (40 % des Stammabstands) verhindert Berührungen. Aufweiten wird halbiert, zwischen Satzzeichen ganz unterlassen. Werte unter 14 Einheiten entfallen. Ziffern untereinander und Tabellenziffern bleiben ungekernt.
4. **Klassen**: Zeichen mit gleichem Seitenprofil teilen eine Klasse; Akzentbuchstaben folgen ihrem Grundbuchstaben, solange der Akzent seitlich nicht herausragt (ï, ĩ und ähnliche bilden eigene Klassen).

In der Kursiven laufen dieselben Schritte über geneigte Buchstaben und aufrechte Satzzeichen. Für die Formanalyse werden geneigte Zeichen aufgerichtet, damit die Neigung nicht als Einbuchtung zählt; der Versatz zwischen einem geneigten Buchstaben und einem aufrechten Satzzeichen geht voll in den Abstand ein. Buchstabenpaare bekommen dadurch dieselben Werte wie in Moritz Beat, die Übergänge wie `f.`, `r,`, `T:`, `(f)`, `„V` eigene (im Regular zum Beispiel `T.` −66 statt −32, `f.` −44 statt 0, `f)` +42 statt 0).

Schrägen wie A und V tragen sehr kleine Vor- und Nachbreiten; das Paar AV braucht in Moritz Beat deshalb keinen eigenen Kerning-Wert.

## OpenType-Features

| Feature | Wirkung |
|---|---|
| `kern` | Klassen-Kerning |
| `mark`, `mkmk` | kombinierende Akzente über Anker |
| `ccmp` | i und j verlieren vor einem Akzent den Punkt; über Versalien stehen flache Akzente |
| `case` | höher gestellte Striche, Klammern, Guillemets, ·, •, ¡, ¿ und @ zwischen Versalien |
| `lnum` / `onum` | Versalziffern (Standard) / Mediävalziffern |
| `pnum` / `tnum` | proportionale Ziffern (Standard) / Tabellenziffern |
| `zero` | durchgestrichene Null |
| `frac`, `numr`, `dnom` | Brüche aus Ziffer, Schrägstrich, Ziffer |
| `sups`, `subs`, `sinf` | hoch- und tiefgestellte Ziffern |
| `ordn` | a und o nach einer Ziffer werden ª und º; „No.“ wird № |
| `ss01` | nur Moritz Pulse: O mit Zeitmarke |

Ligaturen gibt es keine; es kollidiert kein Buchstabenpaar.

## Abweichungen vom Auftrag

- **Master**: Moritz Pulse hat vier Master (200, 400, 700, 900), Moritz Beat, Moritz Rhythm und ihre Kursiven je vier (200, 300, 400, 700), Moritz Code drei (200, 400, 700) statt der geforderten mindestens zwei.
- **Mediävalziffern** gibt es nach Rücksprache in allen Schriften, nicht nur in der Display.
- **Vierte Schrift**: Moritz Code steht nicht im Auftrag; Moritz hat sie am 14.12.2026 für Version 1.1 bestellt.
- **Serifenschrift**: Moritz Rhythm und Moritz Rhythm Italic stehen nicht im Auftrag; Moritz hat sie am 20.12.2026 für Version 1.3 bestellt, aufbauend auf Moritz Beat, die Kursive wie bei Moritz Beat nur geneigt.
- **Versionsnummern je Familie**: Mit Version 1.3 ändern sich nur Moritz Beat (breiteres c) und die Kursive; Moritz Rhythm kommt dazu. Moritz Pulse und Moritz Code bleiben unverändert und tragen in ihren Dateien weiter 1.210 (`FONT_VERSION` in `sources/config.py`), damit ihre Dateien Byte für Byte gleich bleiben.
- **Standard-Dateien und Pulse Medium**: Auf Wunsch von Moritz (14.12.2026) gibt es je Familie eine einzelne TTF ohne Stilnamen (`fonts/standard`): Moritz Beat und Moritz Code in Light, Moritz Pulse in Medium; Moritz Rhythm folgt seit 1.3 Moritz Beat und liegt in Light bei. Für Pulse kam dafür der Schnitt Medium 500 dazu. Die Dateien tragen den Familiennamen mit Stil Regular und die Gewichtsklasse 400; Umrisse und Hinting sind die des genannten Schnitts.
- **Voreingestelltes Gewicht Light**: Auf Wunsch von Moritz (14.12.2026) ist Light 300 das voreingestellte Gewicht von Moritz Beat (`TEXT_STANDARD` in `sources/config.py`). Die Schnitte bleiben unverändert; die Standardlage des variablen Fonts liegt bei 300, dafür gibt es einen vierten Master.
- **Kursive ohne eigene Formen, alles geneigt**: Der Auftrag verlangt eine Kursive mit eigenen Formen, in der nur Buchstaben und Ziffern neu gezeichnet sind und alles andere unverändert aus der Text-Schrift stammt. Auf Wunsch von Moritz (14.12.2026) ist die Kursive stattdessen Moritz Beat eins zu eins, nur geneigt, und zwar in jeder Glyphe.
- **U+00AD** (weiches Trennzeichen) trägt die Form des Bindestrichs und ist damit das einzige „Leerzeichen“ der Liste mit Umriss.
- **Zusätzliche Codepunkte**: Ω U+03A9, Δ U+0394 und μ U+03BC zeigen auf dieselben Glyphen wie U+2126, U+2206 und U+00B5, weil Tastaturen und Texte meist die griechischen Codepunkte liefern.
- **Zusätzliche Features**: `numr`, `dnom`, `sinf`.
- **Zusätzliche Formate**: OTF (CFF) für alle statischen Schnitte und `css/fonts-eingebettet.css`, auf Wunsch von Moritz (14.12.2026). Die OTF sind mit otfautohint (AFDKO) gehintet.
- **Namen der Kursiven**: Der Auftrag nennt „Moritz Beat-Cursive“. Moritz hat am 14.12.2026 entschieden, den üblichen Stilnamen „Italic“ zu nehmen: Die Kursive ist „Moritz Beat Italic“, mit Gewicht „Moritz Beat Bold Italic“. Programme erkennen die Stilverknüpfung damit ohne Sonderbehandlung.
- **Zusätzliche Ordner und Skripte**: `sources/baukasten/` (gemeinsamer Kern), `sources/serif/` und `sources/serifcursive/` (Moritz Rhythm und ihre Kursive), `scripts/nachbearbeitung.py` (Tabellen, Hinting, WOFF2), `scripts/entwurf.py` (schnelle Probe direkt aus den Rezepten), `scripts/release.py` (Pakete einer Veröffentlichung), `scripts/schriftprobe_vorlage.html` (Vorlage der anklickbaren Schriftprobe), `beispiel/` (Web-Beispielseite) und `install/apple/` (macOS, iOS, iPadOS).
- **Lizenz**: `LICENSE.md` enthält seit dem 14.12.2026 den Text der MOL 1.0 aus dem Repository MadeByMoritz/MOL statt des Platzhalters; derselbe Text liegt als `MOL1.0.txt` bei (von Moritz geliefert).
- **Kein GitHub-Workflow**: Statt `.github/workflows/build.yml` liegt die Vorlage `ci/github-workflow-build.yml` im Repo. Das Zugriffstoken des Erstaufbaus durfte keine Workflow-Dateien schreiben; Moritz hat entschieden, vorerst keinen Workflow einzurichten (die freien Actions-Minuten des Kontos sind aufgebraucht).
- **PNG** entstehen mit resvg (Python-Paket), nicht mit einem Systemwerkzeug.
- **Farben der Kachel 343.im** stammen aus dem Styleguide-Repo (Türkis `#00B8D9`, Koralle `#FF4D3D`), weil der Auftrag keine Werte nennt.
