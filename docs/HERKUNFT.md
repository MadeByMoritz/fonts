# Herkunft (Clean-Room-Nachweis)

Dieses Dokument beschreibt, wie jedes Zeichen von Moritz Pulse, Moritz Beat, Moritz Beat Italic, Moritz Code, Moritz Rhythm und Moritz Rhythm Italic entstanden ist, welche Werkzeuge liefen und welche Vorlagen benutzt wurden.

Moritz Groove ist anders entstanden und hat einen eigenen Nachweis: [`groove/docs/HERKUNFT.md`](../groove/docs/HERKUNFT.md). Die folgende Erklärung gilt für die übrigen Schriften.

## Erklärung

Für diese Schriften wurden keine fremden Schriftdaten verwendet.

- Es wurde keine fremde Schriftdatei geöffnet, importiert, konvertiert, vermessen, nachgezeichnet oder als Vorlage gerendert – weder TTF, OTF, WOFF, UFO oder Glyphs-Dateien noch Bilder oder Screenshots fremder Schriften.
- Aus keiner fremden Schrift wurde etwas übernommen: keine Umrisse, keine Einzelzeichen, keine Kerning-Tabellen, keine Metriken, kein Feature-Code, kein Hinting, keine Glyphen aus Editor-Vorlagen.
- Kein Zeichen stammt aus einer Fallback-Schrift. Jedes Zeichen des Zeichensatzes ist selbst konstruiert.
- Das Repo enthält keine fremde Schriftdatei, keinen Text einer fremden Schriftlizenz und keine fremden Copyright-Zeilen. `scripts/check.py` prüft das bei jedem Bau. Der Lizenztext in `LICENSE.md` ist die Moritz Open License (MOL) 1.0, von Moritz selbst geschrieben und unverändert aus seinem Repository MadeByMoritz/MOL übernommen.

Die im Auftrag genannten Schriften (die heute in den Marken benutzt werden) dienten nur als Geschmacksbeschreibung in Worten. Im Styleguide-Repo liegen Dateien dieser Schriften; sie wurden nicht geöffnet. Gelesen wurden dort nur die Dateiliste, Moritz' eigenes Skript `moritzlabs/logos/build-logos.py` mit der Wortmarke und die Farbwerte der Marke 343.im aus `343im/logos/build_logos.py`.

## Einzige Formvorlage

Die MoritzLabs-Wortmarke (eigene Zeichnung von Moritz): zehn Buchstaben M O R I T Z L A B S als Mittellinien auf einem 20er-Raster, Strichstärke 3,6, Eckradius 4, stumpfe Enden, spitze Ecken. Die Pfade stehen im Auftrag und in `scripts/specimen.py` (für das Blatt „Logo-Abgleich“). Aus ihr sind der Baukasten und die zehn Versalien von Moritz Pulse abgeleitet.

## Wie die Zeichen entstehen

Quelle der Wahrheit ist Code. Jede Form ist als Skelett aus Geraden und Bögen beschrieben; ein Stift zieht das Skelett zum Umriss aus.

| Schritt | Datei | Was dort passiert |
|---|---|---|
| Geometrie-Kern | `sources/baukasten/geometrie.py` | Skelettlinien (`Pfad`), elliptischer Stift (`Stift`), Ausziehen zum Umriss (`strichumriss`), gefüllte Grundformen |
| Glyphen-Behälter | `sources/baukasten/glyphe.py` | sammelt Striche, Flächen, Komponenten, Anker; neigt das Skelett für die Kursive |
| Buchstaben und Ziffern, Display | `sources/display/formen.py` | Parameter je Gewicht und ein Rezept je Zeichen auf dem 20er-Raster der Wortmarke |
| Buchstaben und Ziffern, Text | `sources/text/formen.py` | Parameter je Gewicht und ein Rezept je Zeichen (Superellipsen-Bögen, weiche Enden) |
| Kursive | `sources/cursive/formen.py`, `sources/cursive/bau.py` | Neigung aller Glyphen von Moritz Beat: geneigtes Skelett, wo das Rezept es verträgt, sonst geneigter Umriss |
| Moritz Code | `sources/mono/formen.py`, `sources/mono/bau.py` | Einpassen aller Glyphen von Moritz Beat in eine Zelle, eigene Formen für i, j, l, I, 1, r, f, t |
| Moritz Rhythm | `sources/serif/formen.py`, `sources/serif/serifen.py` | Skelette von Moritz Beat mit flachem Stift (Kontrast), Serifen, Bärte und Tropfen aus eigener Geometrie an den Strichenden, eigene Formen für l, g, J, Q, C, G, æ, œ |
| Moritz Rhythm Italic | `sources/serifcursive/formen.py`, `sources/serifcursive/bau.py` | Neigung aller Glyphen von Moritz Rhythm, wie bei Moritz Beat Italic |
| Satzzeichen, Symbole, Pfeile | `sources/baukasten/zeichen.py` | gemeinsamer Bauplan; jede Familie zeichnet mit eigenem Stift, eigener Punktform, eigenen Maßen |
| Akzente und Akzentbuchstaben | `sources/baukasten/akzente.py` | kombinierende Zeichen mit Ankern; Akzentbuchstaben als Komponenten |
| Abgeleitete Zeichen | `sources/baukasten/familie.py` | Tabellen- und Mediävalziffern, Hoch-/Tiefstellungen, Brüche, Versal-Satzzeichen |
| Zurichtung und Kerning | `sources/baukasten/kerning.py` | eigenes Messverfahren auf den fertigen Umrissen (siehe `docs/DESIGN.md`) |
| Features | `sources/baukasten/features.py` | erzeugt `features.fea`; selbst geschriebener Code |
| Ausgabe | `sources/baukasten/ufo.py`, `scripts/build.py`, `scripts/nachbearbeitung.py` | UFO-Master, Designspace, Bau und Tabellen der fertigen Fonts |

Die UFO-Master in `sources/*/masters` und die Dateien `features.fea` werden bei jedem Bau aus diesen Skripten neu geschrieben.

### Zeichen im Einzelnen

- **A–Z, a–z, 0–9 und Sonderbuchstaben** (ß, ẞ, Æ, Œ, Ø, Ð, Þ, ŋ, ð, þ, ſ, ĸ, ƒ, &, ?): je ein Rezept in `display/formen.py` bzw. `text/formen.py`. Die Rezepte nennen nur Maße des Schnitts (Versalhöhe, x-Höhe, Stiftstärke, Radien, Breiten) und Punkte des Skeletts.
- **Akzentbuchstaben**: Komponenten aus Grundbuchstabe und Akzent. Welcher Buchstabe aus welchen Teilen besteht, stammt aus den Unicode-Daten der Python-Standardbibliothek (`unicodedata.decomposition`), nicht aus einer Schrift. Die Lage der Akzente ergibt sich aus selbst gesetzten Ankern.
- **Satzzeichen, Rechenzeichen, Währung, Pfeile, Oberflächen-Symbole**: Rezepte in `baukasten/zeichen.py`. Währungs- und Kreiszeichen setzen sich aus den eigenen Buchstaben der jeweiligen Familie zusammen (zum Beispiel $ aus S und zwei Strichen, @ aus Ring und kleinem a).
- **Kursive**: Jede Glyphe ist die entsprechende Glyphe von Moritz Beat, um 10 Grad geneigt (`cursive/bau.py`). Wo das Rezept es verträgt, wird das Skelett geneigt und dann ausgezogen; bei 28 Zeichen (Klammern, Pfeile, <, >, ×, @, ©, ®, ª, º, %, ‰, ™, № und einige Symbole; Liste in `docs/ZEICHEN.md`) wird der fertige Umriss von Moritz Beat geneigt. `scripts/check.py` vergleicht Dickten und Höhen in den fertigen Fonts.
- **Moritz Rhythm**: Jede Glyphe entsteht aus dem Skelett-Rezept von Moritz Beat oder einem eigenen Rezept (`serif/formen.py`), ausgezogen mit einem flacheren Stift. Serifen, Kehlen, Bärte und Tropfen sind eigene Geometrie aus Geraden und kubischen Kurven (`serif/serifen.py`); ihre Maße sind eigene Festlegungen je Gewicht. Es wurde keine Serifenschrift als Vorlage geöffnet, vermessen, gerendert oder angesehen; benutzt wurden nur allgemeine Begriffe der Schriftgestaltung (Fuß- und Kopfserife, Kehle, Tropfen, Bart, Wechsel von kräftigen und feinen Strichen).
- **Moritz Rhythm Italic**: Jede Glyphe ist die entsprechende Glyphe von Moritz Rhythm, um 10 Grad geneigt (`serifcursive/bau.py`), auf denselben zwei Wegen wie bei Moritz Beat Italic.
- **Moritz Code**: Jede Glyphe entsteht aus dem Rezept von Moritz Beat, waagerecht in die Zelle von 600 Einheiten eingepasst (`mono/bau.py`); acht Zeichen haben ein eigenes Rezept (`mono/formen.py`). Es wurde keine dicktengleiche Schrift als Vorlage geöffnet, vermessen oder angesehen; Zellbreite, Füße und Fahnen sind eigene Festlegungen.
- **.notdef**: eigenes Kästchen mit Diagonale (`baukasten/zeichen.py`).

### Was keine Schriftdaten sind

- **Glyphennamen**: Die Zuordnung Codepunkt → Name nach der Adobe Glyph List kommt aus `fontTools.agl`. Das ist eine Namensliste, keine Form.
- **Unicode-Zerlegung**: siehe oben, aus `unicodedata`.
- **Hinting**: ttfautohint (TTF) und otfautohint (OTF) berechnen die Angaben aus den eigenen Umrissen; es wird kein Hinting einer anderen Schrift übernommen.
- **Magisk-Installationsskript**: selbst geschrieben, ruft nur die von Magisk bereitgestellte Funktion `install_module` auf.

## Werkzeuge

Alle Werkzeuge sind Open Source und liefern keine Buchstabenformen. Die Versionen sind in `requirements.txt` festgeschrieben.

| Werkzeug | Version | Wofür |
|---|---|---|
| Python | 3.13.5 | Skripte |
| fontTools | 4.69.1 | Tabellen lesen und schreiben, Designspace, WOFF2, Glyphennamen |
| fontmake | 3.12.2 | Bau der variablen TTF und der statischen TTF und OTF aus UFO und Designspace |
| cffsubr | 0.4.0 | Abhängigkeit von fontmake: verdichtet die Umrisse der OTF zu Unterprogrammen |
| ufo2ft | 3.11.0 | Übersetzung UFO → TrueType, Features `kern`, `mark`, `mkmk` aus eigenen Kerning-Werten und Ankern |
| ufoLib2 | 0.19.1 | UFO schreiben und lesen |
| skia-pathops | 0.9.2 | Überlappungen in den statischen Schnitten entfernen |
| booleanOperations | 0.10.0 | Abhängigkeit von fontmake, im Bau nicht benutzt |
| brotli | 1.2.1 | WOFF2-Kompression |
| ttfautohint (ttfautohint-py) | 0.6.1 | Hinting der statischen TTF |
| AFDKO (afdko), daraus `otfautohint` | 5.0.1 | Hinting der statischen OTF |
| uharfbuzz | 0.57.0 | Textsatz für die Vorschauen (Kerning, Features) |
| resvg (resvg_py) | 0.5.0 | PNG-Fassungen der Vorschau-Blätter |
| fontbakery | 1.1.0 | Prüfung, Profil „universal“ |
| rsvg-convert | 2.60.0 | nur während des Entwurfs zum Ansehen von Zwischenständen, kein Teil des Baus |
| pycairo | 1.27.0 | nur während des Entwurfs von Moritz Rhythm zum Ansehen von Zwischenständen (Umrisse direkt aus den Rezepten gerastert), kein Teil des Baus |

## Entstehung

Die Schriften wurden im Dezember 2026 im Auftrag von Moritz von Claude (Anthropic) als KI-Assistent entworfen und gebaut, Moritz Rhythm und ihre Kursive am 20.12.2026 in einer eigenen Arbeitssitzung. Moritz hat dabei die Richtung der Serifen anhand von Vergleichsbildern gewählt. Die Formen wurden als Code geschrieben, gerendert, angesehen und nachgebessert. Moritz hat die Richtung beider Familien anhand eines Entwurfsblatts der Kernzeichen freigegeben. Die Namen der Familien hat Moritz festgelegt (zur Umbenennung der Text-Schrift siehe unten).

## Namensgleichheiten

Die Text-Schrift hieß bis zum 13.12.2026 „Moritz Sans“. Weil es bereits eine Grotesk dieses Namens gibt (Moritz Zimmer, 2015–2016), hat Moritz sie am 14.12.2026 in „Moritz Beat“ umbenannt; die Kursive hieß zunächst „Moritz Beat-Cursive“ und heißt seit dem 14.12.2026 „Moritz Beat Italic“, weil „Italic“ der Stilname ist, den Betriebssysteme und Programme kennen. An den Formen hat sich durch die Umbenennungen nichts geändert. Die Schrift von Moritz Zimmer wurde nie geöffnet oder angesehen.

Websuche am 13. und 14.12.2026 (nur Trefferlisten gelesen, keine Schriftdateien oder Schriftbilder geöffnet):

| Name | Befund |
|---|---|
| Moritz Pulse | keine Schrift dieses Namens gefunden |
| Moritz Beat | keine Schrift dieses Namens gefunden |
| Moritz Beat-Cursive (früherer Name der Kursiven) | keine Schrift dieses Namens gefunden |
| Moritz Code | nicht gesucht (Name von Moritz am 14.12.2026 festgelegt; eine Websuche nach diesem Namen hat nicht stattgefunden) |
| Moritz Rhythm | nicht gesucht (Name von Moritz am 20.12.2026 festgelegt; eine Websuche nach diesem Namen hat nicht stattgefunden) |
| Moritz | eine Schrift namens „Moritz“ bei Solotype (Dan X. Solo) |
| Pulse | mehrere Schriften: „Pulse“ und „Pulse Rounded“ (Cappello Designs), „Pulse JP“ (jpFonts), eine „Pulse“ bei TypeType, eine bei YouWorkForThem, „Pulse – Bold Racing Typeface“ (HipFonts), „PulseDemo“ |
| Beat | mehrere Schriften: „Beat“ (MADType), „EF Beat“ (Elsner+Flake), „Square Beat“ (Hanoded) |

Die Schriften in diesem Repo haben mit keiner der genannten zu tun. Ob einer dieser Namen als Marke eingetragen ist, wurde nicht geprüft.
