#!/usr/bin/env python3
# Author: Moritz
# Stand des Zeichensatzes: Zahl der Zeichen je Unicode-Bereich und was fehlt.
import collections, os, sys, time, unicodedata
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sources")))
from groove import bau
t = time.time()
gl, cmap, fehler = bau.baue(400)
z = collections.Counter()
for cp in cmap:
    z[unicodedata.name(chr(cp), "?").split()[0]] += 1
print("%d Zeichen, %d Glyphen, %.0f s" % (len(cmap), len(gl), time.time() - t))
print(", ".join("%s %d" % q for q in z.most_common(40)))
f = collections.Counter(v for v in fehler.values())
print("Fehler:", len(fehler), f.most_common(25))
