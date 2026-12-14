# Installation unter Android

Stand: ungeprüft. In dieser Umgebung stand kein Android-Gerät zur Verfügung; weder das Magisk-Modul noch der Weg ohne Root wurden auf einem echten Gerät ausprobiert (siehe `docs/PRUEFUNG.md`). Vor dem Ausprobieren ein Backup anlegen.

## Mit Root: Magisk-Modul

`moritz-fonts-magisk.zip` wird von `scripts/build.py` aus den fertigen Fonts gepackt. Das Modul legt Moritz Beat systemlos über die Roboto-Dateien in `/system/fonts`; an der Systempartition wird nichts geändert.

1. ZIP auf das Gerät kopieren.
2. Magisk öffnen → Module → „Aus Speicher installieren“ → ZIP wählen.
3. Neu starten.

Was das Modul ersetzt:

| Datei in `/system/fonts` | Inhalt |
|---|---|
| `Roboto-Regular.ttf` | Moritz Beat, variabel (Achse `wght`) – ab Android 12 die eine Roboto-Datei für alle Gewichte. Das normale Gewicht (400) zeigt Light, das voreingestellte Gewicht von Moritz Beat; 700 bleibt Bold |
| `RobotoStatic-Regular.ttf` | Moritz Beat Light – das voreingestellte Gewicht |
| `Roboto-Thin.ttf`, `Roboto-Light.ttf`, `Roboto-Medium.ttf`, `Roboto-Bold.ttf`, `Roboto-Black.ttf` | Moritz Beat ExtraLight, ExtraLight, Regular, Bold, Bold – jeweils eine Stufe leichter, weil Light das voreingestellte Gewicht ist (ältere Android-Versionen) |
| `Roboto-Italic.ttf`, `Roboto-LightItalic.ttf`, `Roboto-MediumItalic.ttf`, `Roboto-BoldItalic.ttf`, `Roboto-ThinItalic.ttf`, `Roboto-BlackItalic.ttf` | Moritz Beat Italic, ebenso eine Stufe leichter |
| `DroidSansMono.ttf` | Moritz Code Regular – die dicktengleiche Systemschrift |

Bekannte Grenzen:

- Ab Android 12 fordert das System kursive Schrift über die Achse `ital` derselben Datei an. Moritz Beat hat diese Achse nicht; kursiver Text der Oberfläche erscheint dann aufrecht oder vom System schräggestellt.
- Hersteller-Oberflächen (Samsung One UI, MIUI, ColorOS) bringen eigene Schriftdateien und eine eigene `fonts.xml` mit. Dort greift das Modul nur für Apps, die Roboto anfordern.
- Entfernen: das Modul in Magisk löschen und neu starten.

## Samsung ohne Root

One UI lässt nur Schriften zu, die als signiertes Paket aus dem Galaxy Store kommen. Ohne Root gibt es deshalb zwei Wege, beide mit Einschränkungen:

1. Für einzelne Apps: Viele Apps (Reader, Notiz-Apps, Launcher wie Nova) laden eigene TTF-Dateien. Dafür `fonts/ttf/MoritzBeat-Regular.ttf` und die weiteren Schnitte auf das Gerät kopieren und in der App auswählen.
2. Für die ganze Oberfläche: Apps wie „zFont 3“ erzeugen aus einer TTF-Datei ein Schriftpaket und führen durch die Installation (Einstellungen → Anzeige → Schriftgröße und -stil → Schriftstil). Der Weg hängt von der One-UI-Version ab und nutzt eine Lücke, die Samsung gelegentlich schließt. Er übernimmt nur einen Schnitt (Regular); fette und kursive Schrift erzeugt das System dann künstlich.

Ein eigenes, von Samsung signiertes Schriftpaket ist nur über das Galaxy-Themes-Partnerprogramm möglich und nicht Teil dieses Repos.
