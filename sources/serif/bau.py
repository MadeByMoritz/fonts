# Author: Moritz
# Moritz Rhythm: baut alle Glyphen eines Gewichts aus den Rezepten dieser Familie.
from baukasten import familie
from . import formen


def baue(gewicht):
    return familie.baue(formen, gewicht)
