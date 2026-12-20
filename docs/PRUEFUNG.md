# Prüfung

Automatisch erzeugt von `scripts/check.py`. Handgeschrieben sind nur die Erklärungen in `docs/pruefung-erklaerungen.json`, die hier eingefügt werden.

## Eigene Prüfungen (check.py)

| Ergebnis | Prüfung |
|---|---|
| ok | Zeichensatz: alle 440 Codepunkte in jedem Schnitt, ohne Umriss nur die Leerzeichen |
| ok | Kursiven: jede Glyphe geneigt, Dickten und Höhen identisch mit der aufrechten Schrift (Moritz Beat Italic zu Moritz Beat; Moritz Rhythm Italic zu Moritz Rhythm; 7420 Vergleiche) |
| ok | Master punktkompatibel, variable Fonts mit Achse wght, allen benannten Instanzen und der vorgesehenen Standardlage |
| ok | Vertikale Metriken in allen Fonts identisch ((950, -250, 0)) |
| ok | Font-Metadaten aus config.py: Namen, Stilverknüpfung, usWeightClass, fsType 0, Vendor-ID |
| ok | OpenType-Features vorhanden (kern außer Monospace, mark, mkmk, ccmp, case, lnum/onum, pnum/tnum, zero, frac, sups, subs, ordn; ss01 nur Display) |
| ok | Features wirken (mit HarfBuzz gesetzt): Ziffernvarianten, Brüche, Hoch-/Tiefstellung, case, ordn, ccmp, ss01, Kerning, Akzente |
| ok | Variable Fonts ergeben an allen benannten Instanzen dieselben Dickten und Zuordnungen wie die statischen Schnitte |
| ok | Monospace: jede Glyphe 600 breit (kombinierende Akzente und U+200B: 0), als dicktengleich gekennzeichnet – 14 Dateien: TTF, variabel, OTF, Standard-Datei |
| ok | Webfonts: zu jeder TTF gibt es eine lesbare WOFF2 mit gleichem Inhalt |
| ok | OTF: zu jeder statischen TTF gibt es eine gehintete OTF mit gleichen Zeichen, Dickten, Namen, Features und Umrissen |
| ok | Standard-Dateien: Moritz Pulse in Medium, Moritz Code in Light, Moritz Rhythm in Light, Moritz Beat in Light |
| ok | Dateigrößen: alle 121 Font-Dateien unter 64 MB (größte: fonts/variable/MoritzRhythm-Italic[wght].ttf mit 348 KB) |
| ok | Unterscheidungspaare eindeutig (Maß ≥ 0,12 in jedem Schnitt) |
| ok | Keine fremde Schriftdatei und kein OFL-Text im Repo oder in den Fonts |

### Unterscheidungspaare

Maß für die Verschiedenheit zweier Zeichen: der größte Wert aus Formabweichung (Anteil unterschiedlicher Rasterpunkte der auf ihre Hülle normierten Formen), Abweichung des Seitenverhältnisses und Abweichung der Höhe. 0 = gleich, 1 = völlig verschieden. Grenze: 0,12.

| Schnitt | I l | I 1 | l 1 | I \| | l \| | O 0 | O D | O Q | D 0 | B 8 | S 5 | A M | r n | c d |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Moritz Pulse ExtraLight | 0,87 | 0,90 | 0,96 | 0,27 | 0,90 | 0,68 | 0,56 | 0,74 | 0,48 | 0,73 | 0,54 | 0,35 | 0,48 | 0,77 |
| Moritz Pulse Regular | 0,69 | 0,76 | 0,90 | 0,27 | 0,77 | 0,49 | 0,36 | 0,67 | 0,34 | 0,44 | 0,33 | 0,37 | 0,47 | 0,68 |
| Moritz Pulse Medium | 0,63 | 0,71 | 0,87 | 0,27 | 0,73 | 0,43 | 0,28 | 0,62 | 0,35 | 0,39 | 0,31 | 0,33 | 0,48 | 0,65 |
| Moritz Pulse Bold | 0,52 | 0,62 | 0,83 | 0,27 | 0,65 | 0,33 | 0,19 | 0,56 | 0,28 | 0,32 | 0,26 | 0,23 | 0,45 | 0,61 |
| Moritz Pulse Black | 0,34 | 0,48 | 0,65 | 0,27 | 0,52 | 0,29 | 0,15 | 0,45 | 0,24 | 0,25 | 0,20 | 0,22 | 0,43 | 0,51 |
| Moritz Beat ExtraLight | 0,71 | 0,87 | 0,95 | 0,27 | 0,77 | 0,24 | 0,61 | 0,50 | 0,56 | 0,52 | 0,62 | 0,94 | 0,63 | 0,82 |
| Moritz Beat Light | 0,60 | 0,80 | 0,93 | 0,28 | 0,68 | 0,23 | 0,50 | 0,37 | 0,51 | 0,43 | 0,52 | 0,91 | 0,58 | 0,76 |
| Moritz Beat Regular | 0,50 | 0,73 | 0,89 | 0,27 | 0,61 | 0,23 | 0,45 | 0,30 | 0,46 | 0,32 | 0,42 | 0,87 | 0,55 | 0,73 |
| Moritz Beat Medium | 0,45 | 0,67 | 0,87 | 0,27 | 0,55 | 0,23 | 0,39 | 0,25 | 0,41 | 0,28 | 0,36 | 0,83 | 0,51 | 0,70 |
| Moritz Beat SemiBold | 0,40 | 0,61 | 0,85 | 0,27 | 0,51 | 0,23 | 0,34 | 0,22 | 0,36 | 0,24 | 0,31 | 0,78 | 0,50 | 0,67 |
| Moritz Beat Bold | 0,35 | 0,56 | 0,77 | 0,27 | 0,48 | 0,23 | 0,31 | 0,19 | 0,32 | 0,22 | 0,28 | 0,73 | 0,50 | 0,63 |
| Moritz Beat Italic ExtraLight | 0,43 | 0,92 | 0,92 | 0,27 | 0,48 | 0,32 | 0,58 | 0,53 | 0,59 | 0,50 | 0,68 | 0,93 | 0,74 | 0,80 |
| Moritz Beat Italic Light | 0,34 | 0,85 | 0,86 | 0,27 | 0,39 | 0,25 | 0,47 | 0,37 | 0,46 | 0,36 | 0,54 | 0,88 | 0,64 | 0,75 |
| Moritz Beat Italic Regular | 0,29 | 0,72 | 0,76 | 0,27 | 0,34 | 0,22 | 0,39 | 0,29 | 0,38 | 0,27 | 0,44 | 0,83 | 0,59 | 0,71 |
| Moritz Beat Italic Medium | 0,26 | 0,60 | 0,65 | 0,27 | 0,30 | 0,22 | 0,33 | 0,25 | 0,33 | 0,24 | 0,36 | 0,78 | 0,55 | 0,68 |
| Moritz Beat Italic SemiBold | 0,23 | 0,51 | 0,56 | 0,27 | 0,28 | 0,22 | 0,30 | 0,21 | 0,29 | 0,19 | 0,31 | 0,74 | 0,53 | 0,65 |
| Moritz Beat Italic Bold | 0,21 | 0,42 | 0,48 | 0,27 | 0,26 | 0,22 | 0,26 | 0,18 | 0,26 | 0,17 | 0,27 | 0,69 | 0,51 | 0,62 |
| Moritz Code ExtraLight | 0,82 | 0,83 | 0,88 | 0,94 | 0,94 | 0,28 | 0,57 | 0,47 | 0,61 | 0,51 | 0,66 | 0,93 | 0,92 | 0,82 |
| Moritz Code Light | 0,69 | 0,80 | 0,88 | 0,93 | 0,91 | 0,21 | 0,48 | 0,38 | 0,55 | 0,41 | 0,60 | 0,90 | 0,89 | 0,77 |
| Moritz Code Regular | 0,67 | 0,66 | 0,86 | 0,91 | 0,89 | 0,21 | 0,42 | 0,31 | 0,50 | 0,36 | 0,52 | 0,86 | 0,86 | 0,75 |
| Moritz Code Medium | 0,60 | 0,60 | 0,84 | 0,89 | 0,87 | 0,20 | 0,37 | 0,26 | 0,44 | 0,30 | 0,44 | 0,82 | 0,84 | 0,72 |
| Moritz Code SemiBold | 0,55 | 0,55 | 0,82 | 0,86 | 0,84 | 0,19 | 0,32 | 0,23 | 0,40 | 0,26 | 0,39 | 0,76 | 0,82 | 0,70 |
| Moritz Code Bold | 0,53 | 0,49 | 0,71 | 0,84 | 0,82 | 0,19 | 0,29 | 0,20 | 0,36 | 0,21 | 0,36 | 0,71 | 0,79 | 0,67 |
| Moritz Rhythm ExtraLight | 0,19 | 0,93 | 0,94 | 0,78 | 0,76 | 0,27 | 0,64 | 0,74 | 0,59 | 0,53 | 0,67 | 0,93 | 0,83 | 0,84 |
| Moritz Rhythm Light | 0,18 | 0,90 | 0,92 | 0,73 | 0,70 | 0,23 | 0,54 | 0,64 | 0,50 | 0,45 | 0,64 | 0,91 | 0,76 | 0,76 |
| Moritz Rhythm Regular | 0,17 | 0,77 | 0,74 | 0,70 | 0,66 | 0,23 | 0,45 | 0,58 | 0,42 | 0,42 | 0,56 | 0,87 | 0,72 | 0,70 |
| Moritz Rhythm Medium | 0,15 | 0,66 | 0,62 | 0,67 | 0,62 | 0,23 | 0,43 | 0,52 | 0,42 | 0,33 | 0,54 | 0,87 | 0,67 | 0,66 |
| Moritz Rhythm SemiBold | 0,13 | 0,56 | 0,56 | 0,64 | 0,59 | 0,22 | 0,39 | 0,48 | 0,39 | 0,30 | 0,49 | 0,83 | 0,61 | 0,62 |
| Moritz Rhythm Bold | 0,14 | 0,49 | 0,45 | 0,63 | 0,57 | 0,23 | 0,33 | 0,44 | 0,34 | 0,28 | 0,43 | 0,81 | 0,58 | 0,59 |
| Moritz Rhythm Italic ExtraLight | 0,66 | 0,95 | 0,89 | 0,63 | 0,66 | 0,36 | 0,62 | 0,68 | 0,70 | 0,59 | 0,74 | 0,94 | 0,79 | 0,81 |
| Moritz Rhythm Italic Light | 0,54 | 0,92 | 0,72 | 0,48 | 0,56 | 0,32 | 0,59 | 0,58 | 0,64 | 0,52 | 0,68 | 0,89 | 0,66 | 0,74 |
| Moritz Rhythm Italic Regular | 0,47 | 0,79 | 0,54 | 0,44 | 0,48 | 0,28 | 0,54 | 0,53 | 0,56 | 0,45 | 0,60 | 0,84 | 0,61 | 0,69 |
| Moritz Rhythm Italic Medium | 0,41 | 0,66 | 0,42 | 0,44 | 0,41 | 0,26 | 0,50 | 0,47 | 0,50 | 0,38 | 0,56 | 0,81 | 0,58 | 0,65 |
| Moritz Rhythm Italic SemiBold | 0,38 | 0,55 | 0,32 | 0,44 | 0,38 | 0,25 | 0,46 | 0,43 | 0,46 | 0,35 | 0,53 | 0,77 | 0,56 | 0,62 |
| Moritz Rhythm Italic Bold | 0,33 | 0,46 | 0,25 | 0,44 | 0,33 | 0,24 | 0,41 | 0,40 | 0,42 | 0,32 | 0,46 | 0,74 | 0,53 | 0,59 |

## Hinting

| Datei | Hinting |
|---|---|
| `MoritzBeat-Bold` | ttfautohint |
| `MoritzBeat-Bold.otf` | otfautohint |
| `MoritzBeat-BoldItalic` | ttfautohint |
| `MoritzBeat-BoldItalic.otf` | otfautohint |
| `MoritzBeat-ExtraLight` | ttfautohint |
| `MoritzBeat-ExtraLight.otf` | otfautohint |
| `MoritzBeat-ExtraLightItalic` | ttfautohint |
| `MoritzBeat-ExtraLightItalic.otf` | otfautohint |
| `MoritzBeat-Italic` | ttfautohint |
| `MoritzBeat-Italic.otf` | otfautohint |
| `MoritzBeat-Italic[wght]` | ungehintet (variabel) |
| `MoritzBeat-Light` | ttfautohint |
| `MoritzBeat-Light.otf` | otfautohint |
| `MoritzBeat-LightItalic` | ttfautohint |
| `MoritzBeat-LightItalic.otf` | otfautohint |
| `MoritzBeat-Medium` | ttfautohint |
| `MoritzBeat-Medium.otf` | otfautohint |
| `MoritzBeat-MediumItalic` | ttfautohint |
| `MoritzBeat-MediumItalic.otf` | otfautohint |
| `MoritzBeat-Regular` | ttfautohint |
| `MoritzBeat-Regular.otf` | otfautohint |
| `MoritzBeat-SemiBold` | ttfautohint |
| `MoritzBeat-SemiBold.otf` | otfautohint |
| `MoritzBeat-SemiBoldItalic` | ttfautohint |
| `MoritzBeat-SemiBoldItalic.otf` | otfautohint |
| `MoritzBeat[wght]` | ungehintet (variabel) |
| `MoritzCode-Bold` | ttfautohint |
| `MoritzCode-Bold.otf` | otfautohint |
| `MoritzCode-ExtraLight` | ttfautohint |
| `MoritzCode-ExtraLight.otf` | otfautohint |
| `MoritzCode-Light` | ttfautohint |
| `MoritzCode-Light.otf` | otfautohint |
| `MoritzCode-Medium` | ttfautohint |
| `MoritzCode-Medium.otf` | otfautohint |
| `MoritzCode-Regular` | ttfautohint |
| `MoritzCode-Regular.otf` | otfautohint |
| `MoritzCode-SemiBold` | ttfautohint |
| `MoritzCode-SemiBold.otf` | otfautohint |
| `MoritzCode[wght]` | ungehintet (variabel) |
| `MoritzPulse-Black` | ttfautohint |
| `MoritzPulse-Black.otf` | otfautohint |
| `MoritzPulse-Bold` | ttfautohint |
| `MoritzPulse-Bold.otf` | otfautohint |
| `MoritzPulse-ExtraLight` | ttfautohint |
| `MoritzPulse-ExtraLight.otf` | otfautohint |
| `MoritzPulse-Medium` | ttfautohint |
| `MoritzPulse-Medium.otf` | otfautohint |
| `MoritzPulse-Regular` | ttfautohint |
| `MoritzPulse-Regular.otf` | otfautohint |
| `MoritzPulse[wght]` | ungehintet (variabel) |
| `MoritzRhythm-Bold` | ttfautohint |
| `MoritzRhythm-Bold.otf` | otfautohint |
| `MoritzRhythm-BoldItalic` | ttfautohint |
| `MoritzRhythm-BoldItalic.otf` | otfautohint |
| `MoritzRhythm-ExtraLight` | ttfautohint |
| `MoritzRhythm-ExtraLight.otf` | otfautohint |
| `MoritzRhythm-ExtraLightItalic` | ttfautohint |
| `MoritzRhythm-ExtraLightItalic.otf` | otfautohint |
| `MoritzRhythm-Italic` | ttfautohint |
| `MoritzRhythm-Italic.otf` | otfautohint |
| `MoritzRhythm-Italic[wght]` | ungehintet (variabel) |
| `MoritzRhythm-Light` | ttfautohint |
| `MoritzRhythm-Light.otf` | otfautohint |
| `MoritzRhythm-LightItalic` | ttfautohint |
| `MoritzRhythm-LightItalic.otf` | otfautohint |
| `MoritzRhythm-Medium` | ttfautohint |
| `MoritzRhythm-Medium.otf` | otfautohint |
| `MoritzRhythm-MediumItalic` | ttfautohint |
| `MoritzRhythm-MediumItalic.otf` | otfautohint |
| `MoritzRhythm-Regular` | ttfautohint |
| `MoritzRhythm-Regular.otf` | otfautohint |
| `MoritzRhythm-SemiBold` | ttfautohint |
| `MoritzRhythm-SemiBold.otf` | otfautohint |
| `MoritzRhythm-SemiBoldItalic` | ttfautohint |
| `MoritzRhythm-SemiBoldItalic.otf` | otfautohint |
| `MoritzRhythm[wght]` | ungehintet (variabel) |

TTF: ttfautohint (TrueType-Anweisungen). OTF: otfautohint aus dem AFDKO (Stamm-Hints je Glyphe, dazu Ausrichtungszonen und Standardstämme im Font). Beide rechnen nur aus den eigenen Umrissen.

## Dateigrößen

| Ordner | Dateien | zusammen | größte Datei |
|---|---:|---:|---|
| `fonts/ttf` | 35 | 4724 KB | `MoritzRhythm-BoldItalic.ttf` (157 KB) |
| `fonts/otf` | 35 | 3884 KB | `MoritzRhythm-MediumItalic.otf` (144 KB) |
| `fonts/variable` | 6 | 1614 KB | `MoritzRhythm-Italic[wght].ttf` (348 KB) |
| `fonts/webfonts` | 41 | 2248 KB | `MoritzRhythm-Italic[wght].woff2` (144 KB) |
| `fonts/standard` | 4 | 518 KB | `MoritzRhythm.ttf` (151 KB) |

Die Grenze von 64 MB je Datei wird in keinem Format auch nur annähernd erreicht. Platz gespart wird nur ohne Verlust an Form: TTF mit Komponenten für Akzentbuchstaben, OTF mit Unterprogrammen (cffsubr), WOFF2 mit Brotli.

## fontbakery (Profil universal)

Ohne die Prüfung `fontdata_namecheck`: Sie fragt den Schriftnamen bei einem Online-Dienst ab. Bei den OTF von Moritz Code ohne `opentype/monospace`: Diese Prüfung von fontbakery stürzt bei dicktengleichen OTF ab, weil sie die Tabelle `glyf` liest, die es in OTF mit CFF-Umrissen nicht gibt. Was sie prüfen würde (eine Dickte für alle Zeichen, Kennzeichen als dicktengleich), prüft `scripts/check.py` für TTF und OTF selbst.

Zusammenfassung: 0 (not finished), 228 INFO, 5579 PASS, 2799 SKIP, 196 WARN.

Kein FATAL.

Kein ERROR.

Kein FAIL.

### WARN

- **alt_caron** – 7 Datei(en): `MoritzCode-Bold.ttf`, `MoritzCode-ExtraLight.ttf`, `MoritzCode-Light.ttf`, `MoritzCode-Medium.ttf` …
  - Meldung: dcaron is decomposed and therefore could not be checked. Please check manually.
  - Erklärung: In Moritz Code sind Akzentbuchstaben als volle Umrisse gespeichert, weil Grundbuchstabe und Akzent gemeinsam in die Zelle eingepasst werden. fontbakery kann den Haken an ď, ľ und ť deshalb nicht automatisch prüfen; er ist dieselbe Form wie in Moritz Beat.
- **contour_count** – 35 Datei(en): `MoritzBeat-Bold.ttf`, `MoritzBeat-BoldItalic.ttf`, `MoritzBeat-ExtraLight.ttf`, `MoritzBeat-ExtraLightItalic.ttf` …
  - Meldung: This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are infered from the typical ammounts of contours observed in a large collection of reference font families. The divergences listed below may s
  - Erklärung: Die Prüfung vergleicht die Zahl der Konturen mit dem, was in einer Sammlung anderer Schriften üblich ist. Abweichungen sind hier Entwurf: zum Beispiel das @ aus eingesetztem a und einem Strich, der sich mit ihm überlagert, das ™ mit Unterstrich, ª und º mit Unterstrich, das konstruierte & der Display.
- **interpolation_issues** – 1 Datei(en): `MoritzRhythm[wght].ttf`
  - Meldung: Interpolation issues were found in the font: - Contour 1 start point differs in glyph 'W' between location wght=300 and location wght=200
  - Erklärung: Betrifft nur das W im variablen Font von Moritz Rhythm: Die zweite Kontur (die dünne Schräge) ist lang, schmal und fast punktsymmetrisch, deshalb hält die Prüfung sie zwischen ExtraLight und Light rückwärts gelesen für ähnlicher. Tatsächlich beginnt sie in allen Mastern am selben Punkt mit derselben Umlaufrichtung; `fonttools varLib.interpolatable` findet in den UFO-Mastern keinen Fehler, und zwischen 200 und 300 wandern Fläche, Ausdehnung und Startpunkt gleichmäßig.
- **mandatory_avar_table** – 6 Datei(en): `MoritzBeat-Italic[wght].ttf`, `MoritzBeat[wght].ttf`, `MoritzCode[wght].ttf`, `MoritzPulse[wght].ttf` …
  - Meldung: This variable font does not have an avar table. Most variable fonts should include an avar table to correctly define axes progression rates.
  - Erklärung: Die Gewichtsachse verläuft zwischen den Mastern linear; eine avar-Tabelle ist nicht nötig.
- **opentype/STAT/ital_axis** – 6 Datei(en): `(Familie: Moritz Code, OTF)`, `(Familie: Moritz Code, statisch)`, `(Familie: Moritz Code, variabel)`, `(Familie: Moritz Pulse, OTF)` …
  - Meldung: fonts/otf/MoritzCode-ExtraLight.otf has STAT table 'ital' axis with wrong linked value. Expected: 1.0, got 
  - Erklärung: Moritz Pulse und Moritz Code haben keine Kursive. Ihre STAT-Tabelle nennt deshalb keinen kursiven Partner; fontbakery erwartet den Verweis immer. Moritz Beat verweist auf Moritz Beat Italic, Moritz Rhythm auf Moritz Rhythm Italic.
- **opentype/monospace** – 7 Datei(en): `MoritzCode-Bold.ttf`, `MoritzCode-ExtraLight.ttf`, `MoritzCode-Light.ttf`, `MoritzCode-Medium.ttf` …
  - Meldung: The OpenType spec recommends at https://learn.microsoft.com/en-us/typography/opentype/spec/recom#hhea-table that hhea.numberOfHMetrics be set to 3 but this font has 519 instead. Please read https://github.com/fonttools/fonttools/issues/3014 to decide whether t
  - Erklärung: Empfehlung der OpenType-Spezifikation für dicktengleiche Schriften, die nur erfüllbar ist, wenn wirklich jede Glyphe dieselbe Dickte hat. In Moritz Code haben die 27 kombinierenden Akzente und U+200B die Dickte null, wie es für diese Zeichen üblich ist; die Tabelle der Dickten ist deshalb länger. Auf die Darstellung hat das keinen Einfluss: Alle übrigen Zeichen sind 600 breit, die Kennzeichen (post.isFixedPitch, Panose) sind gesetzt, und fontconfig erkennt TTF, OTF und variablen Font als dicktengleich.
- **overlapping_path_segments** – 16 Datei(en): `MoritzBeat-ExtraLight.ttf`, `MoritzBeat-Italic[wght].ttf`, `MoritzBeat-MediumItalic.ttf`, `MoritzBeat[wght].ttf` …
  - Meldung: The following glyphs have overlapping path segments: * eth (U+00F0): B<<573.0,256.0>-<573.0,256.0>-<573.0,256.0>> has the same coordinates as a previous segment.
  - Erklärung: Betrifft einzelne Zeichen, in denen zwei Striche mit deckungsgleichen Eckrundungen aufeinanderliegen (zum Beispiel Stamm und Arm am selben Eckpunkt) oder in denen nach dem Entfernen der Überlappungen ein doppelter Kurvenabschnitt stehen bleibt. Die Darstellung ist davon nicht betroffen.
- **soft_hyphen** – 76 Datei(en): `MoritzBeat-Bold.otf`, `MoritzBeat-Bold.ttf`, `MoritzBeat-BoldItalic.otf`, `MoritzBeat-BoldItalic.ttf` …
  - Meldung: This font has a 'Soft Hyphen' character.
  - Erklärung: U+00AD gehört zum Pflicht-Zeichensatz des Auftrags.
- **unreachable_glyphs** – 42 Datei(en): `MoritzBeat-Bold.otf`, `MoritzBeat-BoldItalic.otf`, `MoritzBeat-ExtraLight.otf`, `MoritzBeat-ExtraLightItalic.otf` …
  - Meldung: The following glyphs could not be reached by codepoint or substitution rules: - caroncomb.alt - commaturnedabovecomb
  - Erklärung: Betrifft nur die OTF: caroncomb.alt und commaturnedabovecomb sind die Akzentformen für ď, ľ, ť und ģ. In den TTF hängen sie als Komponenten an diesen Buchstaben; in den OTF sind die Buchstaben als volle Umrisse gespeichert, die beiden Akzentglyphen bleiben ohne Verweis stehen. Sie stören nicht und kosten wenige Byte.

## Ungeprüft

Diese Punkte konnten in der Bau-Umgebung (Linux-Server ohne Bildschirm) nicht geprüft werden:

- **Windows**: Installation, Stilverknüpfung in Office (Schaltflächen Fett und Kursiv), Ersetzen der Systemschrift über die Registrierung, ClearType-Darstellung des Hintings.
- **macOS, iOS und iPadOS**: Installation und Darstellung. Das Konfigurationsprofil `install/apple/moritz-fonts.mobileconfig` wurde nur als gültige Plist mit 35 Schrift-Einträgen gelesen, nicht auf einem Gerät installiert.
- **Android**: Magisk-Modul und der Weg für Samsung ohne Root (kein Gerät vorhanden).
- **Linux-Oberflächen**: Wirkung der fontconfig-Datei in GNOME und KDE. Geprüft ist nur, dass fontconfig die Dateien liest und die Namen richtig erkennt. Die Regeln für Moritz Rhythm (`serif`, Light als Voreinstellung) sind noch nicht mit `fc-match` geprüft.
- **Browser außer Chromium**: Firefox und Safari wurden nicht geprüft.
- **Druck**: keine Probe auf Papier.
- **Weiterarbeit in Fontra, FontForge oder Glyphs**: Die UFO-Master und Designspace-Dateien wurden mit ufoLib2 und fontmake gelesen, aber in keinem Editor geöffnet.
- **GitHub Actions**: Der Workflow ist nur als Vorlage vorhanden (`ci/github-workflow-build.yml`) und nie gelaufen. Das Zugriffstoken des Erstaufbaus durfte keine Workflow-Dateien schreiben, und Moritz hat entschieden, vorerst keinen Workflow einzurichten (die freien Actions-Minuten des Kontos sind aufgebraucht).
- **Kombinierende Akzente in Moritz Code**: Sie haben die Dickte null und werden über die Akzentpositionierung (`mark`) gesetzt. Geprüft ist das mit HarfBuzz; wie Terminals ohne Textsatz-Bibliothek sie darstellen, ist ungeprüft. Fertige Akzentbuchstaben (ä, é, ž …) sind davon nicht betroffen.
- **Sprachen**: Die Akzentbuchstaben wurden auf den Zeichensatz-Blättern angesehen, aber nicht von Muttersprachlern beurteilt (Polnisch, Tschechisch, Türkisch, Ungarisch und weitere).

Geprüft wurde dagegen:

- Bau aus einem frischen Klon, alle Punkte von `scripts/check.py`, fontbakery.
- Darstellung der gehinteten Schnitte bei 12 bis 18 Pixeln mit FreeType.
- Durchsicht aller Glyphen aller 35 Schnitte auf den Übersichts-Blättern.
- Web in Chromium (headless): `beispiel/index.html` lädt über `css/fonts.css` alle variablen WOFF2, `font-style: italic` greift auf die Kursive, Tabellenziffern sind gleich breit, die Features `onum`, `zero`, `case` und `ss01` wirken; `specimen/schriftprobe.html` lädt ohne Fehler in heller, dunkler und schmaler Ansicht.
