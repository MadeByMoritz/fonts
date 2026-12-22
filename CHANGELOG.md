# Änderungen

## Moritz Groove 1.100 (2026-12-22)

- Neu: **Moritz Groove**, die Ausweichschrift zu Moritz Beat für fremde Schriften, Mathematik und Symbole. Sechs Gewichte von ExtraLight 200 bis Bold 700, variabel `wght` 200–700, als TTF, OTF und WOFF2, dazu die Standard-Datei `MoritzGroove.ttf` (Light). Keine Kursive.
- Quellen, Skripte, Prüfbericht und Cleanroom-Nachweis liegen in `groove/`, die Fonts in `fonts/`, die Einbindung fürs Web in `css/groove.css`.
- An den übrigen Schriften ändert sich nichts; ihre Dateien bleiben Byte für Byte gleich.

## 1.300 – Version 1.3: Moritz Rhythm, breiteres c (2026-12-20)

- Neu: **Moritz Rhythm**, die Serifenschrift für Lesetexte. Sie baut auf Moritz Beat auf (dieselben Skelette, Höhen, Breiten und Zeilenmaße) und hat einen eigenen Stift mit Kontrast, geometrische Keilserifen mit kontrolliert gerundeten Ecken und Kehlen, fallende Kopfserifen, senkrechte Keile an den Armen, Tropfen mit Kehle an den Bogenenden, dünne steigende Schrägen und eigene Formen für g (zweistöckig mit Ohr), J (mit Unterlänge), Q (geschwungener Schwanz), C, G und l. Sechs Gewichte von ExtraLight 200 bis Bold 700, variabel `wght` 200–700, Light 300 als Voreinstellung, als TTF, OTF und WOFF2, dazu die Standard-Datei `MoritzRhythm.ttf` (Light).
- Neu: **Moritz Rhythm Italic**, wie Moritz Beat Italic: Moritz Rhythm eins zu eins, nur um 10 Grad geneigt, mit denselben Dickten und demselben Kerning.
- Moritz Beat und Kursive: Das c ist etwas breiter (490 statt 468 Einheiten Nennbreite im Regular), mit ihm ç, ć, ĉ, ċ, č und ¢. Moritz Code behält sein c.
- Moritz Pulse und Moritz Code sind unverändert; ihre Font-Dateien tragen weiter die Version 1.210 und bleiben Byte für Byte gleich. Neu ist dafür `FONT_VERSION` in `sources/config.py`.
- `css/fonts.css` bindet Moritz Rhythm und ihre Kursive ein und setzt `--font-serif` und `--font-weight-serif: 300`. Die fontconfig-Datei macht Moritz Rhythm zur bevorzugten Serifenschrift, das Apple-Profil enthält 35 Schnitte. Das Magisk-Modul enthält weiterhin nur Moritz Beat, die Kursive und Moritz Code.
- Neue Familien-Kennungen `serif` und `serifcursive` (`python3 scripts/build.py --nur serif`); Prüfung, Vorschauen, Schriftprobe (je Zeichen sechs Zeilen) und Release-Pakete (`MoritzRhythm-1.3.zip`) kennen sie.
- Gemeinsamer Baukasten: `Glyphe.strich` merkt sich die Striche, wenn eine Familie das verlangt (nur Moritz Rhythm). Für alle anderen Familien ändert sich nichts.

## 1.210 – Version 1.2.1: Prüfung der OTF von Moritz Code (2026-12-14)

- An den Schriften selbst ändert sich nur die Versionsnummer. Die OTF von Moritz Code waren in 1.2 in Ordnung; im Prüfbericht standen aber sechs Fehler, weil die fontbakery-Prüfung `opentype/monospace` bei dicktengleichen OTF abstürzt (sie liest die Tabelle `glyf`, die es in OTF nicht gibt).
- `scripts/check.py` prüft die Kennzeichen von Moritz Code jetzt selbst auch in den OTF und in der Standard-Datei: eine Dickte für alle Zeichen, `post.isFixedPitch`, `isFixedPitch` in den CFF-Daten, Panose, größte und mittlere Dickte. Für die OTF von Moritz Code läuft fontbakery ohne die abstürzende Prüfung.
- Die Paketnamen tragen die dreistellige Versionsnummer (1.2.1); in den Fonts steht 1.210.

## 1.200 – Moritz Code, Light als Voreinstellung, Standard-Dateien (2026-12-14)

- Neu: **Standard-Dateien** in `fonts/standard`, je Familie eine einzelne TTF ohne Stilnamen: `MoritzBeat.ttf` (Light), `MoritzCode.ttf` (Light), `MoritzPulse.ttf` (Medium). Im Release liegen sie als einzelne Dateien neben den Paketen.
- Neu: **Moritz Pulse Medium 500**, zwischen Regular und Bold interpoliert.
- Neu: **Moritz Code**, die dicktengleiche Schrift für Code, Terminal, Kennungen und Tabellen. Sie baut auf Moritz Beat auf, ist aber dünner (Regular wie Moritz Beat Light) und technischer (eckiger gespannte Rundungen). Sechs Gewichte, variabel `wght` 200–700, als TTF, OTF und WOFF2. Jedes Zeichen ist 600 Einheiten breit; I, l, 1, i, j, r, f, t haben eigene Formen mit Fahne und Fuß; die Null ist immer durchgestrichen; kein Kerning.
- **Light 300 ist das voreingestellte Gewicht von Moritz Beat.** Die sechs Schnitte bleiben unverändert. Neu ist: Der variable Font (auch der kursive) steht in seiner Standardlage auf Light und hat dafür einen Master bei 300; `css/fonts.css` setzt `--font-weight-text: 300`; das Android-Modul und die fontconfig-Datei liefern Light, wo das System das normale Gewicht anfordert.
- Moritz Beat und Kursive: Bei z, Z, 2, 4 und 7 stehen die Balkenenden nicht mehr über die Schräge hinaus. Die Schräge endet an der Innenkante des Balkens und schließt mit seinem Ende ab.
- Moritz Beat und Kursive: Im a läuft der Bauch oben als gerader Balken in den Stamm. Vorher verjüngte er sich dort, und beide Kanten knickten zum Stamm hin ab.
- `css/fonts.css` bindet Moritz Code ein und setzt `--font-mono`.
- Das Magisk-Modul ersetzt zusätzlich die dicktengleiche Systemschrift (`DroidSansMono.ttf`), die fontconfig-Datei setzt `monospace`, das Apple-Profil enthält 23 Schnitte.
- `scripts/check.py` prüft Moritz Code (eine Dickte für alle Zeichen, Kennzeichen als dicktengleich, kein Kerning) und die Standardlage der variablen Fonts.
- Die Schriftprobe zeigt je Zeichen vier Zeilen.
- Version 1.200 in allen Font-Dateien. Eine Version 1.1 ist nicht erschienen.

## 1.000 – Erste Veröffentlichung (2026-12-14)

- Die Kursive heißt jetzt **Moritz Beat Italic** (vorher Moritz Beat-Cursive). „Italic“ ist der Stilname, den Betriebssysteme und Programme kennen; die Dateien heißen `MoritzBeat-Italic`, `MoritzBeat-BoldItalic` und so weiter.
- In der Kursiven ist jetzt jede Glyphe geneigt, auch Satzzeichen, Symbole, Währung, Pfeile und Akzente. Das Kerning ist das von Moritz Beat.
- Die OTF sind mit otfautohint (AFDKO) gehintet.
- Neues @ in allen drei Schriften: Der Strich läuft vom Stamm des a in den Bogen und außen herum, statt eines a in einem geschlossenen Ring.
- Version 1.000 in allen Font-Dateien, im Magisk-Modul und im Apple-Profil.
- Neu: `scripts/release.py` packt die Pakete einer Veröffentlichung nach `dist/` (alles zusammen, je Familie, nur Web, alle SVG, Quellen mit Herkunftsnachweis, dazu Magisk-Modul, Apple-Profil, eingebettete CSS und Schriftprobe als Einzeldateien).
- Der Lizenztext liegt zusätzlich als `MOL1.0.txt` im Repo und in jedem Paket.
- Neu: OTF (CFF) für alle 16 statischen Schnitte in `fonts/otf`.
- Neu: `css/fonts-eingebettet.css` mit den drei variablen Fonts als Daten in der Datei, für Seiten ohne weitere Dateien.
- `scripts/check.py` prüft zusätzlich, dass jede OTF ihrer TTF entspricht und dass jede Font-Datei unter 64 MB bleibt.
- Moritz Beat und Kursive: S, s, $ und alle Akzentbuchstaben mit S haben ein neues Rückgrat. Vorher schlug der Strich zwischen Wende und Mitte leicht aus (jede Hälfte wechselte die Krümmungsrichtung); jetzt läuft er in einer gleichmäßig auslaufenden Kurve in eine gerade Mitte.
- Die Kursive ist jetzt Moritz Beat eins zu eins, nur um 10 Grad geneigt: dieselben Formen, dieselben Dickten. Die eigenen kursiven Formen (einstöckiges a, Ein- und Ausläufe an den Stämmen) entfallen, weil die beiden Schriften nebeneinander zu verschieden aussahen.

## 0.100 – Lizenz, Schriftprobe, weitere Plattformen (2026-12-14)

- Lizenz: Moritz Open License (MOL) 1.0. Der Text steht in `LICENSE.md`, Name und URL stehen in den Font-Dateien.
- `specimen/schriftprobe.html`: anklickbare Schriftprobe, je Zeichen drei Zeilen (Pulse, Beat, Beat-Cursive) mit allen Schnitten.
- README beginnt mit den drei Namen, jeder in seiner Schrift.
- Neu: Anleitung für macOS, iOS und iPadOS mit Konfigurationsprofil (`install/apple/`), Web-Beispielseite (`beispiel/`).
- Moritz Beat und Kursive: Die Eckrundungen der Strichenden setzen jetzt auf der Kurve selbst an; die Haken von f, t und j sind weiter. Das beseitigt kleine Kerben in den fetten Schnitten.

## 0.100 – Umbenennung (2026-12-14)

- Die Text-Schrift heißt jetzt Moritz Beat (vorher Moritz Sans), die Kursive Moritz Beat-Cursive. Grund: Es gibt bereits eine Schrift namens „Moritz Sans“. Formen, Metriken und Zeichensatz sind unverändert.
- Alle Dateinamen (Fonts, UFO-Master, Designspace) und `css/fonts.css` leiten sich jetzt aus `sources/config.py` ab; ein Namenswechsel ist eine Zeile.
- Neue Blätter: `specimen/uebersicht-*.png` (alle Glyphen aller Schnitte nebeneinander) und `specimen/kernzeichen-*.png`.
- Kerning der Kursiven korrigiert: Die Messung ist jetzt unabhängig von der Neigung. Vorher blieben Paare wie „To“ und „T.“ in den fetten kursiven Schnitten ohne Ausgleich.
- Moritz Pulse: Die Fahne der 1 hat eine flache Oberkante (vorher ragte eine Spitze über die Ziffernhöhe).
- `scripts/check.py` prüft zusätzlich, dass die Features wirken (mit HarfBuzz gesetzt), dass variable und statische Fonts übereinstimmen und dass jede WOFF2 ihrer TTF entspricht.

## 0.100 – Erstaufbau (2026-12-13)

- Moritz Pulse (Display): variable Achse `wght` 200–900, Schnitte ExtraLight, Regular, Bold, Black.
- Moritz Beat (Text): variable Achse `wght` 200–700, Schnitte ExtraLight, Light, Regular, Medium, SemiBold, Bold.
- Moritz Beat-Cursive: kursive Begleitschrift mit denselben Schnitten; zeichnet Buchstaben und Ziffern neu, alles andere stammt aus Moritz Beat.
- 440 Codepunkte je Schnitt (Auftrag Abschnitt 7), dazu Ω U+03A9, Δ U+0394 und μ U+03BC als zweite Kodierung von Ohm, Inkrement und Mikro.
- OpenType-Features: `kern`, `mark`, `mkmk`, `ccmp`, `case`, `lnum`, `onum`, `pnum`, `tnum`, `zero`, `frac`, `numr`, `dnom`, `sups`, `subs`, `sinf`, `ordn`, in Moritz Pulse zusätzlich `ss01`.
- Bau aus den Quellen mit `python3 scripts/build.py`; Vorschauen, Zeichentabelle und Prüfbericht werden dabei erzeugt.
