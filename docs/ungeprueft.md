Diese Punkte konnten in der Bau-Umgebung (Linux-Server ohne Bildschirm) nicht geprüft werden:

- **Windows**: Installation, Stilverknüpfung in Office (Schaltflächen Fett und Kursiv), Ersetzen der Systemschrift über die Registrierung, ClearType-Darstellung des Hintings.
- **macOS und iOS**: Installation und Darstellung.
- **Android**: Magisk-Modul und der Weg für Samsung ohne Root (kein Gerät vorhanden).
- **Linux-Oberflächen**: Wirkung der fontconfig-Datei in GNOME und KDE. Geprüft ist nur, dass fontconfig die Dateien liest und die Namen richtig erkennt.
- **Browser**: `css/fonts.css` wurde nicht in echten Browsern geladen. Die variablen WOFF2-Dateien wurden nur mit fontTools und HarfBuzz gelesen.
- **Druck**: keine Probe auf Papier.
- **Weiterarbeit in Fontra, FontForge oder Glyphs**: Die UFO-Master und Designspace-Dateien wurden mit ufoLib2 und fontmake gelesen, aber in keinem Editor geöffnet.
- **GitHub Actions**: Der Workflow ist nur als Vorlage vorhanden (`ci/github-workflow-build.yml`) und nie gelaufen. Das Zugriffstoken des Erstaufbaus durfte keine Workflow-Dateien schreiben, und Moritz hat entschieden, vorerst keinen Workflow einzurichten (die freien Actions-Minuten des Kontos sind aufgebraucht).
- **Sprachen**: Die Akzentbuchstaben wurden auf den Zeichensatz-Blättern angesehen, aber nicht von Muttersprachlern beurteilt (Polnisch, Tschechisch, Türkisch, Ungarisch und weitere).

Geprüft wurde dagegen: Bau aus einem frischen Klon, alle Punkte von `scripts/check.py`, fontbakery, die Darstellung der gehinteten Schnitte bei 12 bis 18 Pixeln mit FreeType und die Durchsicht aller Vorschau-Blätter.
