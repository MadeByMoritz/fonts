# Author: Moritz
# Moritz Beat-Cursive: die kursive Begleitschrift zu Moritz Beat.
# Die Kursive ist Moritz Beat eins zu eins, nur geneigt: dieselben Rezepte, dieselben
# Vor- und Nachbreiten, dieselben Dickten. Geneigt wird das Skelett, erst danach zieht
# der Stift aus – so bleiben die Strichstärken in den Rundungen gleichmäßig, anders als
# bei einem nachträglich schräggestellten Umriss.
# Neu gezeichnet (geneigt) werden nur Buchstaben und Ziffern; alles andere wird
# unverändert aus Moritz Beat übernommen (siehe uebernahme.py).
import math

from baukasten.rezept import Rezepte
from text import formen as T

NEIGUNG_GRAD = 10.0
SCHRAEG = math.tan(math.radians(NEIGUNG_GRAD))

MASTER = T.MASTER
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
