# Author: Moritz
# Zentrale Konfiguration aller Schriften. Namen, Copyright und Lizenzangaben
# stehen nur hier; die Bauskripte lesen sie von dieser einen Stelle. Auch alle Dateinamen
# (Fonts, UFO-Master, Designspace, CSS) leiten sich aus diesen Namen ab.

DISPLAY_NAME  = "Moritz Pulse"     # von Moritz festgelegt
TEXT_NAME     = "Moritz Beat"      # von Moritz festgelegt (bis 13.12.2026: "Moritz Sans")
CURSIVE_STIL  = "Italic"           # Stilname der Kursiven; "Italic" ist der Name, den Programme kennen
CURSIVE_NAME  = TEXT_NAME + " " + CURSIVE_STIL    # Anzeigename der Kursiven: kursiver Stil der Text-Schrift
MONO_NAME     = "Moritz Code"      # von Moritz festgelegt: dicktengleiche Schrift für Code, baut auf der Text-Schrift auf
SERIF_NAME    = "Moritz Rhythm"    # von Moritz festgelegt: Serifenschrift, baut auf der Text-Schrift auf
SERIF_KURSIV_NAME = SERIF_NAME + " " + CURSIVE_STIL   # Anzeigename ihrer Kursive: kursiver Stil der Serifenschrift
SERIF_STANDARD = "Light"           # voreingestelltes Gewicht der Serifenschrift, wie bei der Text-Schrift
TEXT_STANDARD = "Light"            # von Moritz festgelegt: voreingestelltes Gewicht der Text-Schrift (Schnitte bleiben unverändert)
# Standard-Dateien: je Familie ein einzelner Schnitt als Datei ohne Stilnamen (MoritzBeat.ttf),
# für alle, die nur eine Datei wollen. Von Moritz festgelegt: Beat und Code in Light, Pulse in Medium.
# Rhythm folgt Beat: Light.
STANDARD_SCHNITT = {"display": "Medium", "text": "Light", "mono": "Light", "serif": "Light"}
COPYRIGHT     = "Copyright 2026 Moritz Eckhard Nickel (Made by Moritz)"
LICENSE_NAME  = "Moritz Open License (MOL) 1.0"
LICENSE_URL   = "https://legal.madebymoritz.de/lizenzen"
VENDOR_ID     = "MBM "
VERSION       = "1.300"            # 1.300 = Version 1.3 (zweite Nachkommastelle = Korrekturstand)
# Familien, an denen sich in dieser Version nichts ändert, behalten in ihren Font-Dateien ihre Nummer
# (die Dateien bleiben Byte für Byte gleich). Alle anderen tragen VERSION.
FONT_VERSION  = {"display": "1.210", "mono": "1.210"}
DESIGNER      = "Made by Moritz"
