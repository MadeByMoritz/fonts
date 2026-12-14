# Author: Moritz
# Zentrale Konfiguration aller drei Schriften. Namen, Copyright und Lizenzangaben
# stehen nur hier; die Bauskripte lesen sie von dieser einen Stelle. Auch alle Dateinamen
# (Fonts, UFO-Master, Designspace, CSS) leiten sich aus diesen Namen ab.

DISPLAY_NAME  = "Moritz Pulse"     # von Moritz festgelegt
TEXT_NAME     = "Moritz Beat"      # von Moritz festgelegt (bis 13.12.2026: "Moritz Sans")
CURSIVE_STIL  = "Italic"           # Stilname der Kursiven; "Italic" ist der Name, den Programme kennen
CURSIVE_NAME  = TEXT_NAME + " " + CURSIVE_STIL    # Anzeigename der Kursiven: kursiver Stil der Text-Schrift
MONO_NAME     = "Moritz Code"      # von Moritz festgelegt: dicktengleiche Schrift für Code, baut auf der Text-Schrift auf
TEXT_STANDARD = "Light"            # von Moritz festgelegt: voreingestelltes Gewicht der Text-Schrift (Schnitte bleiben unverändert)
# Standard-Dateien: je Familie ein einzelner Schnitt als Datei ohne Stilnamen (MoritzBeat.ttf),
# für alle, die nur eine Datei wollen. Von Moritz festgelegt: Beat und Code in Light, Pulse in Medium.
STANDARD_SCHNITT = {"display": "Medium", "text": "Light", "mono": "Light"}
COPYRIGHT     = "Copyright 2026 Moritz Eckhard Nickel (Made by Moritz)"
LICENSE_NAME  = "Moritz Open License (MOL) 1.0"
LICENSE_URL   = "https://legal.madebymoritz.de/lizenzen"
VENDOR_ID     = "MBM "
VERSION       = "1.210"            # 1.210 = Version 1.2.1 (zweite Nachkommastelle = Korrekturstand)
DESIGNER      = "Made by Moritz"
