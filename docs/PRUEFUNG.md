# Prüfung

Automatisch erzeugt von `scripts/check.py`. Handgeschrieben sind nur die Erklärungen in `docs/pruefung-erklaerungen.json`, die hier eingefügt werden.

## Eigene Prüfungen (check.py)

| Ergebnis | Prüfung |
|---|---|
| ok | Zeichensatz: alle 440 Codepunkte in jedem Schnitt, ohne Umriss nur die Leerzeichen |
| ok | Kursive: jede Glyphe geneigt, Dickten und Höhen identisch mit Moritz Beat (3710 Vergleiche) |
| ok | Master punktkompatibel, variable Fonts mit Achse wght und allen benannten Instanzen |
| ok | Vertikale Metriken in allen Fonts identisch ((950, -250, 0)) |
| ok | Font-Metadaten aus config.py: Namen, Stilverknüpfung, usWeightClass, fsType 0, Vendor-ID |
| ok | OpenType-Features vorhanden (kern, mark, mkmk, ccmp, case, lnum/onum, pnum/tnum, zero, frac, sups, subs, ordn; ss01 nur Display) |
| ok | Features wirken (mit HarfBuzz gesetzt): Ziffernvarianten, Brüche, Hoch-/Tiefstellung, case, ordn, ccmp, ss01, Kerning, Akzente |
| ok | Variable Fonts ergeben an allen benannten Instanzen dieselben Dickten und Zuordnungen wie die statischen Schnitte |
| ok | Webfonts: zu jeder TTF gibt es eine lesbare WOFF2 mit gleichem Inhalt |
| ok | OTF: zu jeder statischen TTF gibt es eine gehintete OTF mit gleichen Zeichen, Dickten, Namen, Features und Umrissen |
| ok | Dateigrößen: alle 54 Font-Dateien unter 64 MB (größte: fonts/variable/MoritzPulse[wght].ttf mit 252 KB) |
| ok | Unterscheidungspaare eindeutig (Maß ≥ 0,12 in jedem Schnitt) |
| ok | Keine fremde Schriftdatei und kein OFL-Text im Repo oder in den Fonts |

### Unterscheidungspaare

Maß für die Verschiedenheit zweier Zeichen: der größte Wert aus Formabweichung (Anteil unterschiedlicher Rasterpunkte der auf ihre Hülle normierten Formen), Abweichung des Seitenverhältnisses und Abweichung der Höhe. 0 = gleich, 1 = völlig verschieden. Grenze: 0,12.

| Schnitt | I l | I 1 | l 1 | I \| | l \| | O 0 | O D | O Q | D 0 | B 8 | S 5 | A M | r n | c d |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Moritz Pulse ExtraLight | 0,87 | 0,90 | 0,96 | 0,27 | 0,90 | 0,68 | 0,56 | 0,74 | 0,48 | 0,73 | 0,54 | 0,35 | 0,48 | 0,77 |
| Moritz Pulse Regular | 0,69 | 0,76 | 0,90 | 0,27 | 0,77 | 0,49 | 0,36 | 0,67 | 0,34 | 0,44 | 0,33 | 0,37 | 0,47 | 0,68 |
| Moritz Pulse Bold | 0,52 | 0,62 | 0,83 | 0,27 | 0,65 | 0,33 | 0,19 | 0,56 | 0,28 | 0,32 | 0,26 | 0,23 | 0,45 | 0,61 |
| Moritz Pulse Black | 0,34 | 0,48 | 0,65 | 0,27 | 0,52 | 0,29 | 0,15 | 0,45 | 0,24 | 0,25 | 0,20 | 0,22 | 0,43 | 0,51 |
| Moritz Beat ExtraLight | 0,71 | 0,87 | 0,95 | 0,27 | 0,77 | 0,24 | 0,61 | 0,50 | 0,56 | 0,52 | 0,62 | 0,94 | 0,63 | 0,82 |
| Moritz Beat Light | 0,60 | 0,80 | 0,93 | 0,27 | 0,68 | 0,23 | 0,50 | 0,37 | 0,51 | 0,42 | 0,52 | 0,90 | 0,58 | 0,76 |
| Moritz Beat Regular | 0,50 | 0,73 | 0,89 | 0,27 | 0,61 | 0,23 | 0,45 | 0,30 | 0,46 | 0,32 | 0,42 | 0,87 | 0,55 | 0,72 |
| Moritz Beat Medium | 0,45 | 0,67 | 0,87 | 0,27 | 0,55 | 0,23 | 0,39 | 0,25 | 0,41 | 0,28 | 0,36 | 0,83 | 0,51 | 0,70 |
| Moritz Beat SemiBold | 0,40 | 0,61 | 0,85 | 0,27 | 0,51 | 0,23 | 0,34 | 0,22 | 0,36 | 0,24 | 0,31 | 0,78 | 0,50 | 0,66 |
| Moritz Beat Bold | 0,35 | 0,56 | 0,77 | 0,27 | 0,48 | 0,23 | 0,31 | 0,19 | 0,32 | 0,22 | 0,28 | 0,73 | 0,50 | 0,63 |
| Moritz Beat Italic ExtraLight | 0,43 | 0,92 | 0,92 | 0,27 | 0,48 | 0,32 | 0,58 | 0,53 | 0,59 | 0,50 | 0,68 | 0,93 | 0,74 | 0,79 |
| Moritz Beat Italic Light | 0,34 | 0,85 | 0,86 | 0,27 | 0,39 | 0,24 | 0,46 | 0,38 | 0,46 | 0,35 | 0,54 | 0,88 | 0,63 | 0,74 |
| Moritz Beat Italic Regular | 0,29 | 0,72 | 0,76 | 0,27 | 0,34 | 0,22 | 0,39 | 0,29 | 0,38 | 0,27 | 0,44 | 0,83 | 0,59 | 0,70 |
| Moritz Beat Italic Medium | 0,26 | 0,60 | 0,65 | 0,27 | 0,30 | 0,22 | 0,33 | 0,25 | 0,33 | 0,24 | 0,36 | 0,78 | 0,55 | 0,68 |
| Moritz Beat Italic SemiBold | 0,23 | 0,51 | 0,56 | 0,27 | 0,28 | 0,22 | 0,30 | 0,21 | 0,29 | 0,19 | 0,31 | 0,74 | 0,53 | 0,65 |
| Moritz Beat Italic Bold | 0,21 | 0,42 | 0,48 | 0,27 | 0,26 | 0,22 | 0,26 | 0,18 | 0,26 | 0,17 | 0,27 | 0,69 | 0,51 | 0,62 |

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
| `MoritzPulse-Black` | ttfautohint |
| `MoritzPulse-Black.otf` | otfautohint |
| `MoritzPulse-Bold` | ttfautohint |
| `MoritzPulse-Bold.otf` | otfautohint |
| `MoritzPulse-ExtraLight` | ttfautohint |
| `MoritzPulse-ExtraLight.otf` | otfautohint |
| `MoritzPulse-Regular` | ttfautohint |
| `MoritzPulse-Regular.otf` | otfautohint |
| `MoritzPulse[wght]` | ungehintet (variabel) |

TTF: ttfautohint (TrueType-Anweisungen). OTF: otfautohint aus dem AFDKO (Stamm-Hints je Glyphe, dazu Ausrichtungszonen und Standardstämme im Font). Beide rechnen nur aus den eigenen Umrissen.

## Dateigrößen

| Ordner | Dateien | zusammen | größte Datei |
|---|---:|---:|---|
| `fonts/ttf` | 16 | 2110 KB | `MoritzPulse-Black.ttf` (138 KB) |
| `fonts/otf` | 16 | 1836 KB | `MoritzPulse-Black.otf` (121 KB) |
| `fonts/variable` | 3 | 687 KB | `MoritzPulse[wght].ttf` (252 KB) |
| `fonts/webfonts` | 19 | 980 KB | `MoritzPulse[wght].woff2` (99 KB) |

Die Grenze von 64 MB je Datei wird in keinem Format auch nur annähernd erreicht. Platz gespart wird nur ohne Verlust an Form: TTF mit Komponenten für Akzentbuchstaben, OTF mit Unterprogrammen (cffsubr), WOFF2 mit Brotli.

## fontbakery (Profil universal)

Ohne die Prüfung `fontdata_namecheck`: Sie fragt den Schriftnamen bei einem Online-Dienst ab.

Zusammenfassung: 0 (not finished), 105 INFO, 2599 PASS, 1284 SKIP, 74 WARN.

Kein FATAL.

Kein ERROR.

Kein FAIL.

### WARN

- **contour_count** – 16 Datei(en): `MoritzBeat-Bold.ttf`, `MoritzBeat-BoldItalic.ttf`, `MoritzBeat-ExtraLight.ttf`, `MoritzBeat-ExtraLightItalic.ttf` …
  - Meldung: This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are infered from the typical ammounts of contours observed in a large collection of reference font families. The divergences listed below may s
  - Erklärung: Die Prüfung vergleicht die Zahl der Konturen mit dem, was in einer Sammlung anderer Schriften üblich ist. Abweichungen sind hier Entwurf: zum Beispiel das @ aus eingesetztem a und einem Strich, der sich mit ihm überlagert, das ™ mit Unterstrich, ª und º mit Unterstrich, das konstruierte & der Display.
- **mandatory_avar_table** – 3 Datei(en): `MoritzBeat-Italic[wght].ttf`, `MoritzBeat[wght].ttf`, `MoritzPulse[wght].ttf`
  - Meldung: This variable font does not have an avar table. Most variable fonts should include an avar table to correctly define axes progression rates.
  - Erklärung: Die Gewichtsachse verläuft zwischen den Mastern linear; eine avar-Tabelle ist nicht nötig.
- **overlapping_path_segments** – 4 Datei(en): `MoritzBeat-ExtraLight.ttf`, `MoritzBeat-Italic[wght].ttf`, `MoritzBeat-MediumItalic.ttf`, `MoritzBeat[wght].ttf`
  - Meldung: The following glyphs have overlapping path segments: * eth (U+00F0): B<<573.0,256.0>-<573.0,256.0>-<573.0,256.0>> has the same coordinates as a previous segment.
  - Erklärung: Betrifft einzelne Zeichen, in denen zwei Striche mit deckungsgleichen Eckrundungen aufeinanderliegen (zum Beispiel Stamm und Arm am selben Eckpunkt) oder in denen nach dem Entfernen der Überlappungen ein doppelter Kurvenabschnitt stehen bleibt. Die Darstellung ist davon nicht betroffen.
- **soft_hyphen** – 35 Datei(en): `MoritzBeat-Bold.otf`, `MoritzBeat-Bold.ttf`, `MoritzBeat-BoldItalic.otf`, `MoritzBeat-BoldItalic.ttf` …
  - Meldung: This font has a 'Soft Hyphen' character.
  - Erklärung: U+00AD gehört zum Pflicht-Zeichensatz des Auftrags.
- **unreachable_glyphs** – 16 Datei(en): `MoritzBeat-Bold.otf`, `MoritzBeat-BoldItalic.otf`, `MoritzBeat-ExtraLight.otf`, `MoritzBeat-ExtraLightItalic.otf` …
  - Meldung: The following glyphs could not be reached by codepoint or substitution rules: - caroncomb.alt - commaturnedabovecomb
  - Erklärung: Betrifft nur die OTF: caroncomb.alt und commaturnedabovecomb sind die Akzentformen für ď, ľ, ť und ģ. In den TTF hängen sie als Komponenten an diesen Buchstaben; in den OTF sind die Buchstaben als volle Umrisse gespeichert, die beiden Akzentglyphen bleiben ohne Verweis stehen. Sie stören nicht und kosten wenige Byte.

## Ungeprüft

Diese Punkte konnten in der Bau-Umgebung (Linux-Server ohne Bildschirm) nicht geprüft werden:

- **Windows**: Installation, Stilverknüpfung in Office (Schaltflächen Fett und Kursiv), Ersetzen der Systemschrift über die Registrierung, ClearType-Darstellung des Hintings.
- **macOS, iOS und iPadOS**: Installation und Darstellung. Das Konfigurationsprofil `install/apple/moritz-fonts.mobileconfig` wurde nur als gültige Plist mit 16 Schrift-Einträgen gelesen, nicht auf einem Gerät installiert.
- **Android**: Magisk-Modul und der Weg für Samsung ohne Root (kein Gerät vorhanden).
- **Linux-Oberflächen**: Wirkung der fontconfig-Datei in GNOME und KDE. Geprüft ist nur, dass fontconfig die Dateien liest und die Namen richtig erkennt.
- **Browser außer Chromium**: Firefox und Safari wurden nicht geprüft.
- **Druck**: keine Probe auf Papier.
- **Weiterarbeit in Fontra, FontForge oder Glyphs**: Die UFO-Master und Designspace-Dateien wurden mit ufoLib2 und fontmake gelesen, aber in keinem Editor geöffnet.
- **GitHub Actions**: Der Workflow ist nur als Vorlage vorhanden (`ci/github-workflow-build.yml`) und nie gelaufen. Das Zugriffstoken des Erstaufbaus durfte keine Workflow-Dateien schreiben, und Moritz hat entschieden, vorerst keinen Workflow einzurichten (die freien Actions-Minuten des Kontos sind aufgebraucht).
- **Sprachen**: Die Akzentbuchstaben wurden auf den Zeichensatz-Blättern angesehen, aber nicht von Muttersprachlern beurteilt (Polnisch, Tschechisch, Türkisch, Ungarisch und weitere).

Geprüft wurde dagegen:

- Bau aus einem frischen Klon, alle Punkte von `scripts/check.py`, fontbakery.
- Darstellung der gehinteten Schnitte bei 12 bis 18 Pixeln mit FreeType.
- Durchsicht aller Glyphen aller 16 Schnitte auf den Übersichts-Blättern.
- Web in Chromium (headless): `beispiel/index.html` lädt über `css/fonts.css` alle drei variablen WOFF2, `font-style: italic` greift auf die Kursive, Tabellenziffern sind gleich breit, die Features `onum`, `zero`, `case` und `ss01` wirken; `specimen/schriftprobe.html` lädt ohne Fehler in heller, dunkler und schmaler Ansicht.
