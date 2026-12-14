# Author: Moritz
# Moritz Beat Italic: die Kursive, der kursive Stil von Moritz Beat.
# Die Kursive ist Moritz Beat eins zu eins, nur geneigt: dieselben Rezepte, dieselben
# Vor- und Nachbreiten, dieselben Dickten. Geneigt wird jede Glyphe; wie, steht in bau.py.
import math

from baukasten.rezept import Rezepte
from text import formen as T

NEIGUNG_GRAD = 10.0
SCHRAEG = math.tan(math.radians(NEIGUNG_GRAD))

MASTER = T.MASTER
STANDARD = T.STANDARD
INSTANZEN = T.INSTANZEN


class Param(T.Param):
    """Maße wie Moritz Beat."""

    def __init__(self, gewicht, m=1.0, sf=None):
        T.Param.__init__(self, gewicht, m, sf)
        self.kursiv = True

    def klein(self, m, sf):
        return Param(self.gewicht, m, sf)


R = Rezepte(T.R)       # alle Rezepte von Moritz Beat, unverändert
z = R.z
G = T.G
