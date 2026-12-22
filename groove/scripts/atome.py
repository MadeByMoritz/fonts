#!/usr/bin/env python3
# Author: Moritz
# Welche Bauteile braucht der Han-Umfang noch? Löst alle Pläne auf und zählt, was sich nicht weiter zerlegen lässt.
import collections, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sources"))
from groove.han import satz
S = satz.Satz()
F = json.load(open(os.path.join(satz.HIER, "fakten.json"), encoding="utf8"))
n, rand = collections.Counter(), collections.defaultdict(set)
def geh(k, c, tief=0):
    if tief > 12: n["KREIS " + str(k)[:6]] += 1; return
    if isinstance(k, str):
        p = S.plaene.get(k[0])
        if k in S.teile: return
        if not p or p == k[0]: n[k] += 1; rand[k].add(c); return
        return geh(satz.baum(p), c, tief + 1)
    if k[0] in "⿴⿵⿶⿷⿸⿹⿺" and not (isinstance(k[1], str) and k[1] not in S.plaene): n["!INNEN " + str(k[1])] += 1; rand["!INNEN " + str(k[1])].add(c)
    for x in k[1:]: geh(x, c, tief + 1)
for c in F["umfang"]:
    try: geh(c, c)
    except satz.PlanFehler as e: print("PLAN", c, e)
print(len(n), "Bauteile:", " ".join("%s%d" % q for q in n.most_common() if q[1] > 1))
print("nur einmal:", " ".join("%s(%s)" % (k, "".join(rand[k])) for k, v in n.items() if v == 1))
print("INNEN:", " ".join("%s:%s" % (k[7:], "".join(sorted(v))[:12]) for k, v in rand.items() if k[0] == "!"))
