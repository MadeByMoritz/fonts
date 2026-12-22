#!/usr/bin/env python3
# Author: Moritz
# Abnahme-Blätter: alle setzbaren Han-Zeichen des Umfangs in Reihenfolge, ohne Beschriftung, sehr dicht.
#   hanblatt.py <von> <anzahl> [gewicht]
import json, os, sys
W = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path[:0] = [os.path.join(W, "sources"), os.path.join(W, "scripts")]
from groove.han import satz
from baukasten.glyphe import svg_pfad
from text import formen
import blatt
u = json.load(open(os.path.join(satz.HIER, "fakten.json"), encoding="utf8"))["umfang"]
if sys.argv[1] == "datei":
    u, a, n = open(sys.argv[2], encoding="utf8").read()[int(sys.argv[4]):int(sys.argv[5])], 0, 9999
elif sys.argv[1] == "text":
    u, a, n = sys.argv[2], 0, 9999
else:
    a, n = int(sys.argv[1]), int(sys.argv[2])
P = formen.Param(int(sys.argv[3]) if len(sys.argv) > 3 else 400)
S = satz.Satz()
sp, z = (40, 36) if sys.argv[1] != "text" else (20, 64)
o, k = [], 0
for c in u[a:a + n]:
    x, y = k % sp * z, k // sp * z
    k += 1
    try:
        g = S.glyphe(P, c)
        o.append('<path d="%s"/>' % svg_pfad(g.konturen, x + 1, y + z * 0.86, (z - 2) / 1000.0))
    except Exception as e:
        o.append('<path fill="#e88" d="M%d %dh%dv%dh-%dz"/>' % (x + 8, y + 8, z - 16, z - 16, z - 16))
H = -(-k // sp) * z
f = os.path.join(W, "specimen", "pruefblaetter", "han-%s.svg" % (sys.argv[1] + (sys.argv[4] if len(sys.argv) > 4 else "")))
open(f, "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"><rect width="100%%" height="100%%" fill="#fff"/>%s</svg>' % (sp * z, H, sp * z, H, "".join(o)))
print(blatt.png(f))
