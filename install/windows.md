# Installation unter Windows

Stand: ungeprüft auf einem echten Windows-Rechner (siehe `docs/PRUEFUNG.md`). Die Schritte folgen dem üblichen Weg für TrueType-Schriften.

## Schriften installieren

1. Den Ordner `fonts/ttf` öffnen (statische Schnitte, mit Hinting für die Bildschirmdarstellung).
2. Alle `.ttf`-Dateien markieren, Rechtsklick, „Für alle Benutzer installieren“. Ohne Administratorrechte genügt „Installieren“; die Schriften gelten dann nur für das eigene Konto.
3. Programme neu starten. In der Schriftliste erscheinen „Moritz Pulse“, „Moritz Beat“, „Moritz Code“ (für Terminal und Editor) und „Moritz Rhythm“ (Serifenschrift). Die Kursiven liegen als kursiver Stil in „Moritz Beat“ und „Moritz Rhythm“ (Schaltfläche „Kursiv“ oder Strg+K/Strg+I), ihre vollen Namen sind „Moritz Beat Italic“ und „Moritz Rhythm Italic“.

Die variablen Fonts aus `fonts/variable` lassen sich ebenfalls installieren (Windows 10 ab Version 1709). Bitte entweder die statischen oder die variablen Dateien einer Familie installieren, nicht beide zugleich; sonst zeigt Windows doppelte Einträge.

## Systemschrift ersetzen

Windows bietet keine Einstellung für die Schrift der Oberfläche. Der übliche Weg ist ein Ersatz-Eintrag in der Registrierung, der „Segoe UI“ auf eine andere Schrift umleitet. Das wirkt auf Menüs, Explorer und viele ältere Dialoge, nicht aber auf alle modernen Apps.

Achtung: Vorher einen Wiederherstellungspunkt anlegen. Eine falsch geschriebene Schrift führt zu unlesbaren Dialogen.

Datei `moritz-sans-als-systemschrift.reg` mit diesem Inhalt anlegen und doppelklicken, danach ab- und wieder anmelden:

```
Windows Registry Editor Version 5.00

[HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts]
"Segoe UI (TrueType)"=""
"Segoe UI Bold (TrueType)"=""
"Segoe UI Bold Italic (TrueType)"=""
"Segoe UI Italic (TrueType)"=""
"Segoe UI Light (TrueType)"=""
"Segoe UI Semibold (TrueType)"=""

[HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\FontSubstitutes]
"Segoe UI"="Moritz Beat"
```

Zurück zur Originalschrift mit `segoe-ui-wiederherstellen.reg`:

```
Windows Registry Editor Version 5.00

[HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts]
"Segoe UI (TrueType)"="segoeui.ttf"
"Segoe UI Bold (TrueType)"="segoeuib.ttf"
"Segoe UI Bold Italic (TrueType)"="segoeuiz.ttf"
"Segoe UI Italic (TrueType)"="segoeuii.ttf"
"Segoe UI Light (TrueType)"="segoeuil.ttf"
"Segoe UI Semibold (TrueType)"="seguisb.ttf"

[HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\FontSubstitutes]
"Segoe UI"=-
```

## Deinstallieren

Einstellungen → Personalisierung → Schriftarten, die Familie öffnen und „Deinstallieren“ wählen.
