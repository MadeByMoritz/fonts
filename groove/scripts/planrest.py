#!/usr/bin/env python3
# Author: Moritz
# Übernimmt alle fehlerfreien Baupläne nach plan_00_gut.txt und verteilt den Rest auf neue Arbeitslisten.
#   planrest.py <Zeichen je Liste> [--nur-sammeln]
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planpruefung as pp
H = os.path.join(pp.W, "sources", "groove", "han")
gut = {}
wackel = {}
for f in sorted(glob.glob(H + "/plan_*.txt")):
    for z in open(f, encoding="utf8"):
        z = z.split("#")[0].strip().replace(" ", "").replace("=", "")
        if not z or z[0] not in pp.F["radikal"]:
            continue
        c, p = z[0], z[1:] or z[0]
        e = None if "hand" in f else pp.pruefe(c, p)
        if not e:
            gut[c] = p
        elif e.startswith(("Aufbau", "Radikal")):
            wackel[c] = p
u = pp.F["umfang"]
with open(H + "/plan_00_gut.txt", "w", encoding="utf8") as f:
    f.write("".join(c + (gut[c] if gut[c] != c else "") + "\n" for c in u if c in gut))
offen = [c for c in u if c not in gut]
print("gut", len(gut), "offen", len(offen), "davon wackelig", len([c for c in offen if c in wackel]))
json.dump({c: wackel[c] for c in offen if c in wackel}, open(os.path.join(pp.W, "build", "wackelig.json"), "w"), ensure_ascii=False)
if "--nur-sammeln" not in sys.argv:
    k = int(sys.argv[1])
    for f in glob.glob(H + "/liste_*.txt") + [f for f in glob.glob(H + "/plan_[0-9][0-9].txt")]:
        os.remove(f)
    for i in range(0, len(offen), k):
        t = "".join(offen[i:i + k])
        open(H + "/liste_%02d.txt" % (i // k + 1), "w", encoding="utf8").write("\n".join(t[j:j + 40] for j in range(0, len(t), 40)) + "\n")
    print("Listen:", -(-len(offen) // k))
