#!/usr/bin/env python3
# Author: Moritz
# Schneller Test ohne Han/Hangul: Regular als TTF in build/ bauen und Zeilen setzen.
import os, sys
W = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path[:0] = [os.path.join(W, "scripts"), os.path.join(W, "sources")]
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
import build, satzprobe
from groove import bau, merkmale
from text import formen
w = int(sys.argv[1])
gl, cmap, _ = bau.baue(w, mit_han=False, mit_hangul=False)
build.pruefe_namen(gl)
order = build.ordnung(gl, cmap); fb = FontBuilder(1000, isTTF=True); fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap); G = {}
class K: pass
for n in order:
    p = TTGlyphPen(None); k = K(); k.konturen = gl[n].aufgeloest(gl)
    build.zeichne(Cu2QuPen(p, 1.0, reverse_direction=True), k, False); G[n] = p.glyph()
fb.setupGlyf(G)
build.fontinfo(fb, w, "Regular", formen.Param(w), cmap, order, {n: (max(0, round(gl[n].breite)), getattr(fb.font["glyf"][n], "xMin", 0) or 0) for n in order})
fb.addOpenTypeFeatures(merkmale.erzeuge(gl)); z = os.path.join(W, "build", "MoritzGroove-Probe.ttf"); fb.save(z)
print(len(cmap), satzprobe.setze(z, open(sys.argv[2], encoding="utf8").read().splitlines(), os.path.join(W, "build", "pruefzeile")))
