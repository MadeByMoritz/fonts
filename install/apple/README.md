# Installation unter macOS, iOS und iPadOS

Stand: ungeprüft. In der Bau-Umgebung stand kein Apple-Gerät zur Verfügung (siehe `docs/PRUEFUNG.md`).

## macOS

1. Im Finder den Ordner `fonts/ttf` öffnen und alle `.ttf`-Dateien markieren.
2. Doppelklick öffnet die Schriftsammlung; dort „Installieren“ wählen. Alternativ die Dateien nach `~/Library/Fonts` (nur das eigene Konto) oder `/Library/Fonts` (alle Benutzer) kopieren.
3. Programme neu starten. In der Schriftliste erscheinen „Moritz Pulse“, „Moritz Beat“, „Moritz Code“ und „Moritz Rhythm“; die Kursiven sind der kursive Stil von „Moritz Beat“ und „Moritz Rhythm“.

Statt der statischen Dateien lassen sich die variablen aus `fonts/variable` installieren. Bitte nicht beide zugleich.

Die Schrift der macOS-Oberfläche lässt sich nicht austauschen. In Programmen mit eigener Einstellung lässt sich Moritz Beat als Standardschrift wählen, im Terminal und in Editoren Moritz Code.

Entfernen: in der Schriftsammlung die Familie markieren und „Entfernen“ wählen.

## iOS und iPadOS

Apple-Geräte nehmen eigene Schriften über ein Konfigurationsprofil an. `moritz-fonts.mobileconfig` wird von `scripts/build.py` erzeugt und enthält alle 35 statischen Schnitte.

1. Die Datei auf das Gerät bringen (AirDrop, Mail, iCloud Drive oder Download) und antippen.
2. Einstellungen → „Profil geladen“ → „Installieren“. Das Profil ist nicht signiert; iOS zeigt deshalb den Hinweis „Nicht signiert“.
3. Danach stehen die Schriften in Apps bereit, die eigene Schriften anbieten (Pages, Keynote, Numbers, Notizen-Apps, viele Grafik-Apps).

Die Schrift der iOS-Oberfläche lässt sich nicht austauschen.

Entfernen: Einstellungen → Allgemein → VPN und Geräteverwaltung → Profil wählen → „Profil entfernen“.

Dasselbe Profil lässt sich auch unter macOS per Doppelklick installieren (Systemeinstellungen → Datenschutz & Sicherheit → Profile).
