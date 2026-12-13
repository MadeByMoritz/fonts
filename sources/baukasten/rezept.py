# Author: Moritz
# Kleine Hilfen für die Rezept-Module der Familien.


class Rezepte(dict):
    """Verzeichnis Glyphenname -> Rezeptfunktion(P) -> Glyphe."""

    def z(self, *namen):
        def deko(f):
            for n in namen:
                self[n] = f
            return f
        return deko


def interp(w, tab):
    """Stückweise lineare Interpolation über das Gewicht."""
    ks = sorted(tab)
    if w <= ks[0]:
        return float(tab[ks[0]])
    if w >= ks[-1]:
        return float(tab[ks[-1]])
    for a, b in zip(ks, ks[1:]):
        if a <= w <= b:
            t = (w - a) / float(b - a)
            return tab[a] + (tab[b] - tab[a]) * t


def halbbreite(stift, p0, p1, s=1.0):
    """Halbe waagerechte Ausdehnung eines schrägen Strichs von p0 nach p1."""
    import math
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    l = math.hypot(dx, dy)
    nx, ny = -dy / l, dx / l
    h = math.hypot(stift.hx * nx, stift.hy * ny) * s
    return h / max(abs(nx), 1e-6)
