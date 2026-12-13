# Author: Moritz
# Pflicht-Zeichensatz aller Schnitte (Auftrag Abschnitt 7), nach Gruppen sortiert,
# und die Zuordnung Codepunkt -> Glyphenname (AGL-Namen, sonst uniXXXX).
import re
from fontTools import agl


def _b(a, b):
    return list(range(a, b + 1))


GRUPPEN = [
    ("Basis-Latein", _b(0x21, 0x7E)),
    ("Latin-1", _b(0xA1, 0xAC) + _b(0xAE, 0xFF)),
    ("Latin Extended-A", _b(0x100, 0x17F)),
    ("Einzelzeichen", [0x1E9E] + _b(0x218, 0x21B) + [0x192, 0x2C6, 0x2C7] + _b(0x2D8, 0x2DD)),
    ("Typografie", [0x2010, 0x2011] + _b(0x2013, 0x2015) + _b(0x2018, 0x201A) + _b(0x201C, 0x201E)
     + [0x2039, 0x203A] + _b(0x2020, 0x2022) + [0x2026, 0x2030, 0x2032, 0x2033, 0x2044]),
    ("Leerzeichen", [0x20, 0xA0, 0x2002, 0x2003, 0x2007, 0x2009, 0x200A, 0x200B, 0x202F, 0xAD]),
    ("Währung", [0x20AC, 0x20BF]),
    ("Mathematik", [0x2212, 0x2260, 0x2248, 0x2264, 0x2265, 0x221E, 0x221A, 0x2211, 0x220F,
                    0x3C0, 0x2206, 0x2126, 0x2202]),
    ("Hoch- und Tiefstellung, Brüche", [0x2070] + _b(0x2074, 0x2079) + _b(0x2080, 0x2089) + [0x2153, 0x2154]),
    ("Zeichen", [0x2122, 0x2116]),
    ("Pfeile", _b(0x2190, 0x2199) + [0x21D0, 0x21D2]),
    ("Oberflächen-Symbole", [0x2713, 0x2717, 0x25CF, 0x25CB, 0x25A0, 0x25A1, 0x25B2, 0x25BC, 0x25C0,
                             0x25B6, 0x25B4, 0x25BE, 0x25C2, 0x25B8, 0x2605, 0x2606, 0x2665]),
    ("Kombinierende Akzente", _b(0x300, 0x304) + _b(0x306, 0x308) + _b(0x30A, 0x30C) + _b(0x326, 0x328)),
]

ALLE = []
for _n, _l in GRUPPEN:
    for _c in _l:
        if _c not in ALLE:
            ALLE.append(_c)

LEERZEICHEN = {0x20, 0xA0, 0x2002, 0x2003, 0x2007, 0x2009, 0x200A, 0x200B, 0x202F, 0xAD}
# Das weiche Trennzeichen U+00AD trägt die Form des Bindestrichs: Es wird nur sichtbar,
# wenn an dieser Stelle getrennt wird. Alle anderen Leerzeichen haben keinen Umriss.
OHNE_UMRISS = LEERZEICHEN - {0xAD}

_EIGENE = {0x162: "uni0162", 0x163: "uni0163", 0x2C6: "circumflex", 0x20: "space"}


def glyphname(cp):
    if cp in _EIGENE:
        return _EIGENE[cp]
    n = agl.UV2AGL.get(cp)
    if n is None or re.match(r"^(H|SF)\d+$", n):
        return "uni%04X" % cp
    return n


NAME = {cp: glyphname(cp) for cp in ALLE}
CODE = {n: cp for cp, n in NAME.items()}


def ist_buchstabe_oder_ziffer(cp):
    """Was die Kursive neu zeichnet: A–Z, a–z, 0–9 und alle Akzent- und
    Sonderbuchstaben des lateinischen Alphabets (Auftrag Abschnitt 5a)."""
    if 0x30 <= cp <= 0x39 or 0x41 <= cp <= 0x5A or 0x61 <= cp <= 0x7A:
        return True
    if 0xC0 <= cp <= 0xFF and cp not in (0xD7, 0xF7):
        return True
    if 0x100 <= cp <= 0x17F:
        return True
    return cp in (0x1E9E, 0x218, 0x219, 0x21A, 0x21B, 0x192)
