# Author: Moritz
# Listet Han-Zeichen des Umfangs, die sich noch nicht setzen lassen.
import json, os, sys, collections
W = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path[:0] = [os.path.join(W, "sources")]
from groove.han import satz
from text import formen
S = satz.Satz(); P = formen.Param(400); r = collections.defaultdict(str)
for c in json.load(open(os.path.join(satz.HIER, "fakten.json"), encoding="utf8"))["umfang"]:
    try: S.glyphe(P, c)
    except Exception as e: r[str(e)] += c
print(sum(map(len, r.values()))); [print(k, v) for k, v in r.items()]
