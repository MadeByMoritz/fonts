#!/usr/bin/env python3
# Author: Moritz
# Entwurfs-Probe: setzt Textzeilen direkt aus den Rezepten (ohne Font-Bau) und
# schreibt ein SVG. Dient dem schnellen Ansehen während des Entwurfs.
#
#   python3 scripts/entwurf.py aus.svg display:700:"MORITZLABS" text:400:"Hallo"
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sources"))

from baukasten.glyphe import svg_pfad            # noqa: E402
from baukasten import zeichensatz                # noqa: E402


def familie(name):
    if name == "display":
        from display import bau
    elif name == "text":
        from text import bau
    else:
        from cursive import bau
    return bau


_cache = {}


def glyphen(fam, gewicht):
    key = (fam, gewicht)
    if key not in _cache:
        _cache[key] = familie(fam).baue(gewicht)
    return _cache[key]


_kern = {}


def kerning(fam, gewicht):
    """Kerning-Werte (nur für Master-Gewichte), als Funktion (a, b) -> Wert."""
    if fam not in _kern:
        import importlib
        from baukasten import familie as F
        mod = importlib.import_module(("cursive" if fam == "cursive" else fam) + ".formen")
        bau = familie(fam)
        if hasattr(bau, "kerning_von"):
            kf, gls, Ps = bau.kerning_von()
        else:
            kf, gls, Ps = mod, [glyphen(fam, w) for w in mod.MASTER], [mod.Param(w) for w in mod.MASTER]
        gruppen, kern, werte, vertreter = F.kerning_berechnen(kf, gls, Ps)
        _kern[fam] = (mod.MASTER, werte, vertreter)
    master, werte, vertreter = _kern[fam]
    if gewicht not in master:
        return None
    from baukasten import kerning as K
    w = werte[master.index(gewicht)]
    return lambda a, b: K.nachschlagen(w, vertreter, a, b)


def zeile_svg(fam, gewicht, text, x, y, groesse, farbe="#000", kern=None):
    gl = glyphen(fam, gewicht)
    if kern is True:
        kern = kerning(fam, gewicht)
    s = groesse / 1000.0
    out = []
    cx = x
    vor = None
    for ch in text:
        n = zeichensatz.NAME.get(ord(ch))
        if n is None or n not in gl:
            n = ".notdef" if ".notdef" in gl else None
        if n is None:
            cx += 300 * s
            continue
        g = gl[n]
        if kern and vor:
            cx += kern(vor, n) * s
        d = svg_pfad(g.aufgeloest(gl), cx, y, s)
        if d:
            out.append('<path d="%s"/>' % d)
        cx += g.breite * s
        vor = n
    return '<g fill="%s" fill-rule="nonzero">%s</g>' % (farbe, "".join(out)), cx


def blatt(zeilen, breite=2400, groesse=150, hg="#FFFFFF", vg="#0B0B0F", hilfslinien=False):
    teile = []
    y = groesse * 1.1
    maxx = 0
    for fam, gewicht, text in zeilen:
        if hilfslinien:
            for hy in (0, 525, 700):
                yy = y - hy * groesse / 1000.0
                teile.append('<line x1="0" x2="%d" y1="%.1f" y2="%.1f" stroke="#F37B96" stroke-width="0.6"/>' % (breite, yy, yy))
        svg, endx = zeile_svg(fam, int(gewicht), text, groesse * 0.3, y, groesse, vg, kern=KERN)
        teile.append(svg)
        maxx = max(maxx, endx)
        y += groesse * 1.35
    h = y - groesse * 0.8
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">'
            '<rect width="100%%" height="100%%" fill="%s"/>%s</svg>' % (breite, h, breite, h, hg, "".join(teile)))


KERN = None

if __name__ == "__main__":
    aus = sys.argv[1]
    args = sys.argv[2:]
    groesse = 150
    breite = 2400
    hl = False
    zeilen = []
    for a in args:
        if a.startswith("--groesse="):
            groesse = int(a.split("=")[1]); continue
        if a.startswith("--breite="):
            breite = int(a.split("=")[1]); continue
        if a == "--linien":
            hl = True; continue
        if a == "--kern":
            KERN = True; continue
        fam, gew, text = a.split(":", 2)
        zeilen.append((fam, gew, text))
    with open(aus, "w") as f:
        f.write(blatt(zeilen, breite, groesse, hilfslinien=hl))
