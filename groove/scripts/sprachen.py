#!/usr/bin/env python3
# Author: Moritz
# Welche Sprachen deckt Moritz Groove ab? Vergleicht die Pflichtzeichen aus CLDR mit dem Zeichensatz.
import collections, json, os, sys, unicodedata
W = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path[:0] = [os.path.join(W, "sources")]
def pruefe(cmap):
    D = json.load(open(os.path.join(W, "sources", "groove", "sprachen.json"), encoding="utf8"))
    ok, fehlt = [], {}
    for k, d in D.items():
        f = [c for c in d["zeichen"] if ord(c) not in cmap and not all(ord(x) in cmap for x in unicodedata.normalize("NFD", c))]
        if f: fehlt[k] = (d["name"], "".join(f), len(d["zeichen"]))
        else: ok.append(d["name"])
    return ok, fehlt
if __name__ == "__main__":
    from groove import bau
    gl, cmap, _ = bau.baue(400)
    ok, fehlt = pruefe(cmap)
    print("abgedeckt", len(ok), "nicht", len(fehlt))
    schrift = collections.defaultdict(list)
    for k, (n, f, g) in fehlt.items():
        s = collections.Counter(unicodedata.name(c, "?").split()[0] for c in f).most_common(1)[0][0]
        schrift[s].append((n, f))
    for s, l in sorted(schrift.items(), key=lambda x: -len(x[1])):
        a = sorted({c for _, f in l for c in f})
        print(s, "| Sprachen:", ", ".join(n for n, _ in l)[:300], "| fehlen %d:" % len(a), "".join(a)[:220])
