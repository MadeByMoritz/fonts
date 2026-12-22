#!/usr/bin/env python3
# Author: Moritz
# Zieht aus der Unihan-Datenbank (Unicode, reine Textfakten, keine Formen) Strichzahl, Radikal und
# Zugehörigkeit zu den nationalen Zeichensätzen und legt den Han-Umfang von Moritz Groove fest.
import collections, glob, json, os, sys
D = collections.defaultdict(dict)
for f in glob.glob(os.path.join(sys.argv[1], "Unihan_*.txt")):
    for l in open(f, encoding="utf8"):
        if l[0] == "U":
            c, k, v = l.rstrip("\n").split("\t")
            if k in ("kTotalStrokes", "kRSUnicode", "kJis0", "kGB0", "kBigFive", "kCangjie"):
                D[chr(int(c[2:], 16))][k] = v
spr = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sources", "groove", "sprachen.json"), encoding="utf8"))
PFLICHT = {c for d in spr.values() for c in d["zeichen"]}      # was CLDR für Japanisch, Chinesisch, Koreanisch verlangt
umfang = sorted(c for c, d in D.items() if "kJis0" in d or "kGB0" in d or (c in PFLICHT and "kTotalStrokes" in d)
                or ("kBigFive" in d and int(d["kBigFive"].split()[0][:2], 16) <= 0xC6))
rs = lambda c: D[c].get("kRSUnicode", "0.0").split()[0].replace("'", "")
umfang.sort(key=lambda c: (int(rs(c).split(".")[0]), int(rs(c).split(".")[1]), ord(c)))
st = {c: [int(x) for x in d["kTotalStrokes"].split()] for c, d in D.items() if "kTotalStrokes" in d}
json.dump(dict(umfang="".join(umfang), striche=st, radikal={c: int(rs(c).split(".")[0]) for c in umfang},
               cangjie={c: d["kCangjie"].split()[0] for c, d in D.items() if "kCangjie" in d}),
          open(sys.argv[2], "w"), ensure_ascii=False)
print(len(umfang))
