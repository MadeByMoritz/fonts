#!/usr/bin/env python3
# Author: Moritz
# Zieht aus CLDR (Unicode, reine Textdaten) je Sprache die Pflichtzeichen und legt sie als sprachen.json ab.
import glob, json, os, re, sys, unicodedata
import xml.etree.ElementTree as ET
def menge(s):
    s = s.strip()
    if s in ("↑↑↑", ""): return None
    if s[0] == "[": s = s[1:-1]
    out, i, letzt = set(), 0, None
    def eins(i):
        if s[i] == "\\":
            if s[i + 1] == "u": return (chr(int(s[i + 3:s.index("}", i)], 16)), s.index("}", i) + 1) if s[i + 2] == "{" else (chr(int(s[i + 2:i + 6], 16)), i + 6)
            return s[i + 1], i + 2
        return s[i], i + 1
    while i < len(s):
        if s[i] == " ": i += 1; continue
        if s[i] == "{":
            j = s.index("}", i); t = s[i + 1:j]; k = 0
            while k < len(t): out.add(t[k] if t[k] != "\\" else t[k + 1]); k += 1 if t[k] != "\\" else 2
            i = j + 1; letzt = None; continue
        if s[i] == "-" and letzt:
            c, i = eins(i + 1); out |= {chr(x) for x in range(ord(letzt), ord(c) + 1)}; letzt = None; continue
        letzt, i = eins(i); out.add(letzt)
    return out
D = {}
en = ET.parse(sys.argv[1] + "/en.xml"); de = ET.parse(sys.argv[1] + "/de.xml")
nam = {e.get("type"): e.text for e in en.iter("language") if not e.get("alt")}; nam.update({e.get("type"): e.text for e in de.iter("language") if not e.get("alt")})
for f in sorted(glob.glob(sys.argv[1] + "/*.xml")):
    k = os.path.basename(f)[:-4]
    r = ET.parse(f).getroot(); m = set()
    for e in r.iter("exemplarCharacters"):
        if e.get("type") in (None, "numbers", "punctuation"):
            try: q = menge(e.text or "")
            except Exception as x: q = None
            if q: m |= q if e.get("type") is None else {c for c in q if ord(c) > 0x7F}
    if not m: continue
    m |= {u for c in m for u in c.upper() if len(c.upper()) == 1}
    m = {c for c in m if not unicodedata.category(c).startswith("C") and c != " "}
    D[k] = dict(name=nam.get(k, nam.get(k.split("_")[0], k)) + (" (" + "_".join(k.split("_")[1:]) + ")" if "_" in k else ""), zeichen="".join(sorted(m)))
json.dump(D, open(sys.argv[2], "w"), ensure_ascii=False, indent=0)
print(len(D), "Sprachen")
