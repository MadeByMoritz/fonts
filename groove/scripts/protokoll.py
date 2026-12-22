#!/usr/bin/env python3
# Author: Moritz
# Cleanroom-Protokoll: hängt je Aufruf eine Zeile mit Zeit, Notiz und SHA-256 aller Quelldateien an
# nachweis/protokoll.jsonl. Jede Zeile enthält den Hash der vorigen (Kette): Nachträgliches Ändern fällt auf.
import hashlib, json, os, sys, time
W = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
Z = os.path.join(W, "nachweis", "protokoll.jsonl")
def stand():
    d = {}
    for o in ("sources", "scripts", "docs"):
        for p, dd, ff in os.walk(os.path.join(W, o)):
            dd[:] = sorted(x for x in dd if x != "__pycache__")
            for f in sorted(ff):
                q = os.path.join(p, f)
                d[os.path.relpath(q, W)] = hashlib.sha256(open(q, "rb").read()).hexdigest()
    return d
def alt():
    return [json.loads(z) for z in open(Z, encoding="utf8")] if os.path.exists(Z) else []
def pruefe():
    v = "0" * 64
    n = 0
    for z in open(Z, encoding="utf8"):
        e = json.loads(z)
        if e["vorher"] != v:
            return False, n
        v = hashlib.sha256(z.rstrip("\n").encode()).hexdigest()
        n += 1
    return True, n
def main(notiz):
    v, da = "0" * 64, {}
    if os.path.exists(Z):
        for z in open(Z, encoding="utf8"):
            v = hashlib.sha256(z.rstrip("\n").encode()).hexdigest()
            for k, h in json.loads(z)["dateien"].items():
                da[k] = h
    neu = stand()
    d = {k: h for k, h in neu.items() if da.get(k) != h}
    d.update({k: None for k in da if da[k] and k not in neu})
    e = dict(zeit=time.strftime("%Y-%m-%dT%H:%M:%S%z"), notiz=notiz, vorher=v, dateien=d)
    with open(Z, "a", encoding="utf8") as f:
        f.write(json.dumps(e, ensure_ascii=False, sort_keys=True) + "\n")
    print("Protokoll: %d geänderte Dateien" % len(d))
if __name__ == "__main__":
    print(pruefe()) if sys.argv[1:] == ["--pruefe"] else main(" ".join(sys.argv[1:]) or "Zwischenstand")
