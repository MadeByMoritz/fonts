#!/usr/bin/env python3
# Author: Moritz
# Zieht aus den Mitschriften der Subagents jeden Werkzeugaufruf (Befehl oder Datei) nach nachweis/agenten.jsonl
# und prüft, dass keine Schriftdatei, kein Netz und kein Bild im Spiel war.
#   agentenlog.py <Ordner mit *.output>
import glob, hashlib, json, os, re, sys
W = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
VERBOTEN = re.compile(r"\.(ttf|otf|woff2?|ttc|pfb|bdf|pcf|ufo|glyphs|sfd)\b|fc-list|fc-match|/usr/share/fonts|curl |wget |pip |https?://|\.png", re.I)
SCHRIFT = re.compile(r"\.(ttf|otf|woff2?|ttc|pfb|bdf|pcf|ufo|glyphs|sfd)\b|fc-list|fc-match|/usr/share/fonts", re.I)
aus, n, treffer = [], 0, []
for f in sorted(glob.glob(os.path.join(sys.argv[1], "*.output"))):
    zeilen = open(f, encoding="utf8", errors="replace").read().splitlines()
    calls, modell, auftrag, netz = [], set(), None, []
    for z in zeilen:
        try: e = json.loads(z)
        except ValueError: continue
        if not isinstance(e, dict): continue
        m = e.get("message") or {}
        if not isinstance(m, dict): continue
        if m.get("model"): modell.add(m["model"])
        c = m.get("content")
        if auftrag is None and e.get("type") == "user":
            auftrag = c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict))
        for x in c if isinstance(c, list) else []:
            if isinstance(x, dict) and x.get("type") == "tool_use":
                i = x.get("input", {})
                k = i.get("command") or i.get("file_path") or i.get("path") or ""
                voll = json.dumps(i, ensure_ascii=False)
                besch = bool(auftrag and '"Beschreiber"' in auftrag)
                fundst = sorted({voll[max(0, m.start() - 60):m.end() + 20] for m in SCHRIFT.finditer(voll)}) if besch and x["name"] not in ("Write", "Edit") else []
                calls.append(dict(zeit=e.get("timestamp"), werkzeug=x["name"], ziel=k[:400], **({"schrift_erwaehnt": fundst} if fundst else {})))
                if besch:
                    treffer += [("BESCHREIBER", os.path.basename(f)[:9], x["name"], t) for t in fundst]
                    continue
                # geprüft wird der Befehlskopf, nicht der geschriebene Zeichentext
                if VERBOTEN.search(k[:400]): treffer.append((os.path.basename(f), x["name"], k[:160]))
    if calls:
        n += 1
        aus.append(dict(agent=os.path.basename(f)[:-7], rolle="Beschreiber" if auftrag and '"Beschreiber"' in auftrag else "Zeichner", modell=sorted(modell), mitschrift_sha256=hashlib.sha256(open(f, "rb").read()).hexdigest(), auftrag=auftrag, aufrufe=calls))
with open(os.path.join(W, "nachweis", "agenten.jsonl"), "w", encoding="utf8") as o:
    # Pfade des Rechners kürzen; der Hash der unveränderten Mitschrift steht je Agent dabei
    t = "".join(json.dumps(a, ensure_ascii=False) + "\n" for a in aus)
    o.write(re.sub(r"/tmp/claude-\d+/[^/\s\"]+/[0-9a-f-]{36}", "<Sitzung>", t).replace(os.path.expanduser("~"), "~"))
print("%d Agents, %d Aufrufe, Modelle: %s" % (n, sum(len(a["aufrufe"]) for a in aus), sorted({m for a in aus for m in a["modell"]})))
print("Zu prüfen:", len(treffer)); [print("  ", t) for t in treffer[:40]]
