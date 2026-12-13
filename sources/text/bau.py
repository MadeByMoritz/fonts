# Author: Moritz
# Baut alle Glyphen eines Gewichts aus den Rezepten dieser Familie.
from baukasten import familie
from . import formen


def baue(gewicht):
    return familie.baue(formen, gewicht)
