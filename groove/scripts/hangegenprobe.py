#!/usr/bin/env python3
# Author: Moritz
# Gegenprobe der Han-Baupläne: passen erstes und letztes Bauteil und der Anfang des zweiten Teils zum Cangjie-Code
# des Zeichens (Unihan)? Zeigt nur Widersprüche; sie sind Hinweise, keine sicheren Fehler. --liste gibt alle aus.
import os, re, sys
W = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path[:0] = [os.path.join(W, "sources")]
import json
from groove.han import satz
F = json.load(open(os.path.join(satz.HIER, "fakten.json"), encoding="utf8"))
CJ, um = F["cangjie"], set(F["umfang"])
CJ = {k: (v if isinstance(v, list) else v.split()) for k, v in CJ.items()}
EXTRA = {"亻": "O", "扌": "Q", "氵": "E", "忄": "P", "犭": "KH", "礻": "IF", "衤": "L", "糹": "VF", "纟": "VM", "讠": "IV", "饣": "NV", "飠": "OI", "钅": "OV", "釒": "C", "阝": "NL", "牜": "HQ", "⺼": "B", "⻊": "RM", "艹": "T", "⺮": "H", "刂": "LN", "灬": "F", "攵": "OK", "辶": "Y", "丬": "LM", "冫": "IM", "𤣩": "MG"}
EXTRA = {k: [v] for k, v in EXTRA.items()}
def erst(b): return erst(b[1]) if isinstance(b, tuple) else {c[0] for c in EXTRA.get(b, CJ.get(b, []))}
def letzt(b): return letzt(b[-1]) if isinstance(b, tuple) else {c[-1] for c in EXTRA.get(b, CJ.get(b, []))}
aus = {}
for c, p in satz.lade_plaene().items():
    if c not in um or p[:1] not in "⿰⿱" or c not in CJ: continue
    b = satz.baum(p)
    a, z = erst(b[1]), letzt(b[2])
    m = erst(b[2])
    gut = any((not a or k[0] in a) and (not z or k[-1] in z) and (not m or m & set(k[1:])) for k in CJ[c])
    if not gut: aus[c] = p
print(len(aus), "Widersprüche")
if "--liste" in sys.argv: print(" ".join(c + p for c, p in aus.items()))
# strengere Runde: Rest des Codes nach dem ersten Teil muss dem Code des zweiten Teils entsprechen
def codes(b): return EXTRA.get(b, CJ.get(b, [])) if not isinstance(b, tuple) else []
streng = {}
for c, p in satz.lade_plaene().items():
    if c not in um or p[:1] not in "⿰⿱" or c not in CJ or c in aus: continue
    b = satz.baum(p)
    A, B = codes(b[1]), codes(b[2])
    if not A or not B: continue
    ok = False
    for k in CJ[c]:
        for x in A:
            r = k[1:] if len(x) == 1 else (k[2:] if k[:2] == x[0] + x[-1] else k[1:])
            for y in B:
                if r == y or (len(y) > 3 and r and r[0] == y[0] and r[-1] == y[-1]) or (len(y) == 3 and r == y[0] + y[-1]):
                    ok = True
    if not ok: streng[c] = p
print(len(streng), "strenge Hinweise")
if "--streng" in sys.argv: print(" ".join(c + p[1:] for c, p in streng.items()))
