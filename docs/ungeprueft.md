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
