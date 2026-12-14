# Änderungen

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
