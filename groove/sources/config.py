# Author: Moritz
# Konfiguration von Moritz Groove. Namen, Copyright und Lizenz kommen aus der Konfiguration
# der Schriftfamilie (config_beat.py, Kopie aus dem Repo fonts); hier steht nur, was neu ist.
from config_beat import *          # noqa: F401,F403

GROOVE_NAME = "Moritz Groove"      # von Moritz festgelegt: Ausweichschrift für alle übrigen Schriftsysteme
GROOVE_STANDARD = "Light"          # voreingestelltes Gewicht, wie bei Moritz Beat
VERSION = "1.100"
FONT_VERSION = {}
STANDARD_SCHNITT = {"groove": "Light"}   # MoritzGroove.ttf: ein Schnitt als einzelne Datei

# Ordner der fertigen Fonts: im Repo MadeByMoritz/fonts der gemeinsame Ordner fonts/ neben groove/, sonst fonts/ im Projekt.
import os as _os
_P = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_N = _os.path.join(_os.path.dirname(_P), "fonts")
SCHRIFTEN = _N if _os.path.exists(_os.path.join(_N, "standard", "MoritzBeat.ttf")) else _os.path.join(_P, "fonts")
