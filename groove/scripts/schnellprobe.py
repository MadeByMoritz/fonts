#!/usr/bin/env python3
# Author: Moritz
# Schnelle Zeile direkt aus den Rezepten (ohne Fontbau, ohne Textsatz): schnellprobe.py <Text> <Gewicht> ...
import os, sys
W = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path[:0] = [os.path.join(W, "sources"), os.path.join(W, "scripts")]
from groove import bau
from baukasten.glyphe import svg_pfad
import blatt
o, y, s = [], 0, 0.05
for w in map(int, sys.argv[2:]):
    gl, cmap, f = bau.baue(w, mit_han=False, mit_hangul=False)
    x, y = 10, y + 66
    for c in sys.argv[1]:
        g = gl[cmap[ord(c)]]
        if x > 1330: x, y = 10, y + 66
        o.append(svg_pfad(g.aufgeloest(gl), x, y, s)); x += g.breite * s
H = y + 20
z = os.path.join(W, "build", "schnell.svg")
open(z, "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 %d" width="1400" height="%d"><rect width="100%%" height="100%%" fill="#fff"/>%s</svg>' % (H, H, "".join('<path d="%s"/>' % q for q in o)))
print(blatt.png(z))
