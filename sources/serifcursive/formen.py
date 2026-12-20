# Author: Moritz
# Moritz Rhythm Italic: die Kursive, der kursive Stil von Moritz Rhythm.
# Wie bei Moritz Beat Italic: Moritz Rhythm eins zu eins, nur geneigt. Dieselben Rezepte,
# dieselben Serifen, Vor- und Nachbreiten und Dickten. Geneigt wird jede Glyphe; wie, steht in bau.py.
from cursive.formen import NEIGUNG_GRAD, SCHRAEG      # dieselbe Neigung wie Moritz Beat Italic
from baukasten.rezept import Rezepte
from serif import formen as S

MASTER = S.MASTER
STANDARD = S.STANDARD
INSTANZEN = S.INSTANZEN


class Param(S.Param):
    """Maße wie Moritz Rhythm."""

    def __init__(self, gewicht, m=1.0, sf=None):
        S.Param.__init__(self, gewicht, m, sf)
        self.kursiv = True

    def klein(self, m, sf):
        return Param(self.gewicht, m, sf)


R = Rezepte(S.R)       # alle Rezepte von Moritz Rhythm, unverändert
z = R.z
G = S.G
