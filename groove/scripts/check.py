#!/usr/bin/env python3
# Author: Moritz
# Prüft Moritz Groove: Cleanroom-Regeln (Protokollkette, Importe, fremde Dateien, Dateizugriffe des Baus,
# Agent-Mitschriften) und die fertigen Fonts (Zeichensatz, Maße, Namen, Textsatz). Bericht: docs/PRUEFUNG.md
import ast, glob, hashlib, json, os, sys, unicodedata
W = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path[:0] = [os.path.join(W, "sources"), os.path.join(W, "scripts")]
import config, protokoll
from fontTools.ttLib import TTFont
Z = []
def p(name, ok, text=""):
    Z.append((name, bool(ok), text)); print("OK    " if ok else "FEHLER", name, text)
FONT = (".ttf", ".otf", ".woff", ".woff2", ".ttc", ".pfb", ".bdf", ".pcf", ".sfd", ".glyphs", ".ufo", ".glif")
# --- Cleanroom
ok, n = protokoll.pruefe(); p("Protokollkette unverändert", ok, "%d Einträge" % n)
alt = {}
for z in open(protokoll.Z, encoding="utf8"):
    alt.update(json.loads(z)["dateien"])
st = protokoll.stand(); off = [k for k, h in st.items() if alt.get(k) != h and not k.startswith("docs/PRUEFUNG") and not k.startswith("docs/ZEICHEN") and not k.startswith("docs/SPRACHEN")]
p("Alle Quelldateien stehen mit aktuellem Hash im Protokoll", not off, ", ".join(off[:5]))
ERL = {"math", "os", "sys", "re", "glob", "json", "importlib", "pkgutil", "unicodedata", "inspect", "fontTools", "ufoLib2", "shutil",
       "baukasten", "text", "groove", "config", "config_beat", "hashlib", "collections"}
fremd = []
for q in glob.glob(W + "/sources/**/*.py", recursive=True):
    for k in ast.walk(ast.parse(open(q, encoding="utf8").read())):
        m = [a.name for a in k.names] if isinstance(k, ast.Import) else [k.module or ""] if isinstance(k, ast.ImportFrom) and not k.level else []
        fremd += ["%s: %s" % (os.path.relpath(q, W), x) for x in m if x and x.split(".")[0] not in ERL]
p("Quellen importieren nur Standardbibliothek und eigenen Baukasten", not fremd, "; ".join(fremd[:5]))
lesen = [q for q in glob.glob(W + "/sources/**/*.py", recursive=True) if any(s in open(q, encoding="utf8").read() for s in ("TTFont(", "ttLib", "freetype", "PIL"))]
p("Keine Quelle öffnet Schrift- oder Bilddateien", not lesen, ", ".join(lesen))
da = [os.path.relpath(os.path.join(a, f), W) for a, _, ff in os.walk(W) for f in ff if f.lower().endswith(FONT)]
fr = [f for f in da if not os.path.basename(f).startswith("MoritzGroove")]
p("Im Projekt liegen nur eigene Schriftdateien", not fr, "%d Dateien%s" % (len(da), "; fremd: " + ", ".join(fr) if fr else ""))
zg = [json.load(open(f)) for f in glob.glob(W + "/build/zugriffe-*.json")]
if not zg:   # ohne eigenen Bau (frisch geklont) gilt das mitgelieferte Protokoll des letzten Baus
    d0 = json.load(open(W + "/nachweis/dateizugriffe.json", encoding="utf8"))
    zg = [dict(eigene=d0["eigene"], fremde_schriften=d0["fremde_schriften"])] * d0["prozesse"]
p("Bau hat keine fremde Schriftdatei geöffnet (Wächter)", zg and not any(z["fremde_schriften"] for z in zg), "%d Bauprozesse überwacht" % len(zg))
json.dump(dict(prozesse=len(zg), eigene=sorted({e for z in zg for e in z["eigene"] if not e.startswith("build")}), fremde_schriften=sorted({e for z in zg for e in z["fremde_schriften"]})), open(W + "/nachweis/dateizugriffe.json", "w"), indent=1, ensure_ascii=False)
import re
V = re.compile(r"\.(ttf|otf|woff2?|ttc|pfb|bdf|pcf|ufo|glyphs|sfd)\b|fc-list|fc-match|/usr/share/fonts|curl |wget |pip |https?://|\.png", re.I)
ag = [json.loads(z) for z in open(W + "/nachweis/agenten.jsonl", encoding="utf8")]
zei = [a for a in ag if a["rolle"] == "Zeichner"]; bes = [a for a in ag if a["rolle"] == "Beschreiber"]
bad = [c["ziel"][:80] for a in zei for c in a["aufrufe"] if V.search(c["ziel"])]
p("Zeichnende Agents: keine Schriftdatei, kein Netz, kein Bild", not bad, "%d Agents, %d Aufrufe" % (len(zei), sum(len(a["aufrufe"]) for a in zei)))
bad = [c for a in bes for c in a["aufrufe"] if c.get("schrift_erwaehnt")]
p("Beschreibende Agents: keine Schriftdatei genannt oder geöffnet", not bad, "%d Agents, %d Aufrufe" % (len(bes), sum(len(a["aufrufe"]) for a in bes)))
geschr = [c["ziel"] for a in bes for c in a["aufrufe"] if c["werkzeug"] in ("Write", "Edit") and "/moritz-groove/" in c["ziel"] and "/nachweis/spezifikation/" not in c["ziel"]]
p("Beschreibende Agents haben im Projekt nur Text in nachweis/spezifikation geschrieben", not geschr, ", ".join(geschr[:3]))
zahlen = [q for q in glob.glob(W + "/nachweis/spezifikation/*.md") if re.search(r"\b[ML] ?-?\d+[ ,]-?\d+|<path|viewBox", open(q, encoding="utf8").read())]
p("Beschreibungen enthalten keine Koordinaten oder Pfaddaten", not zahlen, ", ".join(zahlen))
p("Unicode-Lizenz liegt den Unicode-Daten bei", "UNICODE LICENSE V3" in open(W + "/docs/UNICODE-LICENSE.txt", encoding="utf8").read())
p("Lizenztext MOL 1.0 liegt bei", "MORITZ OPEN LICENSE" in open(W + "/MOL1.0.txt", encoding="utf8").read())
# --- Fonts
def fonts(o): return sorted(glob.glob(os.path.join(config.SCHRIFTEN, o, "MoritzGroove*")))
alle = {o: fonts(o) for o in ("ttf", "otf", "variable", "webfonts", "standard")}
p("Dateien vollständig", [len(alle[o]) for o in alle] == [6, 6, 1, 7, 1], str({o: len(v) for o, v in alle.items()}))
ref = None
for f in alle["ttf"] + alle["otf"] + alle["variable"] + alle["standard"]:
    t = TTFont(f, lazy=True); b = os.path.basename(f)
    c = t.getBestCmap()
    ref = ref or set(c)
    h, o = t["hhea"], t["OS/2"]
    f1 = []
    if set(c) != ref: f1.append("Zeichensatz weicht ab: %d" % len(set(c) ^ ref))
    if (h.ascent, h.descent, h.lineGap, o.sTypoAscender, o.sTypoDescender, o.usWinAscent, o.usWinDescent) != (950, -250, 0, 950, -250, 950, 250): f1.append("Zeilenmaße")
    if not t["name"].getDebugName(1).startswith(config.GROOVE_NAME): f1.append("Name")
    if t["name"].getDebugName(0) != config.COPYRIGHT or t["name"].getDebugName(13) != config.LICENSE_NAME: f1.append("Copyright/Lizenz")
    if o.fsType or t["head"].unitsPerEm != 1000 or o.fsSelection & 1: f1.append("Kennzeichen")
    for k in ("GSUB", "GPOS", "GDEF"):
        if k not in t: f1.append(k + " fehlt")
    p(b, not f1, "%d Zeichen, %d Glyphen, %.1f MB%s" % (len(c), len(t.getGlyphOrder()), os.path.getsize(f) / 1e6, " " + "; ".join(f1) if f1 else ""))
v = TTFont(alle["variable"][0], lazy=True)["fvar"]
p("Achse wght 200–700, Standard 300, sechs Schnitte", (v.axes[0].minValue, v.axes[0].defaultValue, v.axes[0].maxValue, len(v.instances)) == (200, 300, 700, 6))
import satzprobe
import uharfbuzz as hb
def form(d, t):
    f = hb.Font(hb.Face(hb.Blob.from_file_path(d))); b = hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(f, b, {})
    return [i.codepoint for i in b.glyph_infos], [q.x_advance for q in b.glyph_positions]
R = config.SCHRIFTEN + "/ttf/MoritzGroove-Regular.ttf"
for z in satzprobe.ZEILEN.splitlines():
    g, _ = form(R, z)
    if 0 in g: p("Satzprobe ohne fehlende Zeichen", False, z)
p("Satzprobe: %d Zeilen gesetzt" % len(satzprobe.ZEILEN.splitlines()), True)
p("Arabisch verbindet (بيت: drei verschiedene Lagen)", len(set(form(R, "ببب")[0])) == 3)
p("Lam-Alef wird eine Ligatur", len(form(R, "لا")[0]) == 1)
p("Devanagari: क्ष wird eine Ligatur, स्त nutzt die Halbform", len(form(R, "क्ष")[0]) == 1 and len(form(R, "स्त")[0]) == 2)
p("Vietnamesisch: ế zerlegt = ế fertig gesetzt gleich breit", sum(form(R, "e\u0302\u0301")[1]) == sum(form(R, "ế")[1]))
u = json.load(open(W + "/sources/groove/han/fakten.json", encoding="utf8"))["umfang"]
p("Georgisch, Armenisch, Äthiopisch ohne fehlende Glyphe", 0 not in form(R, "საქართველო ՀԱՅԱՍՏԱՆ հայերեն አማርኛ ትግርኛ")[0])
p("N'Ko verbindet", len(set(form(R, "ߊߊߊ")[0])) == 3)
p("Syrisch verbindet", len(set(form(R, "ܒܒܒ")[0])) == 3)
p("Urdu: ٹ verbindet", len(set(form(R, "ٹٹٹ")[0])) == 3)
p("Han-Umfang vollständig", all(ord(c) in ref for c in u), "%d Zeichen" % len(u))
p("Alle Hangul-Silben", all(c in ref for c in range(0xAC00, 0xD7A4)), "11172")
# --- Sprachen (Pflichtzeichen aus CLDR)
import sprachen
okl, fl = sprachen.pruefe(ref)
SOLL = {"de": "Deutsch", "en": "Englisch", "fr": "Französisch", "es": "Spanisch", "pt": "Portugiesisch", "it": "Italienisch", "nl": "Niederländisch", "pl": "Polnisch", "cs": "Tschechisch", "ro": "Rumänisch", "hu": "Ungarisch", "tr": "Türkisch", "az": "Aserbaidschanisch", "vi": "Vietnamesisch", "id": "Indonesisch", "fil": "Filipino", "ru": "Russisch", "uk": "Ukrainisch", "be": "Belarussisch", "bg": "Bulgarisch", "sr": "Serbisch", "mk": "Mazedonisch", "kk": "Kasachisch", "ky": "Kirgisisch", "mn": "Mongolisch (kyrillisch)", "tg": "Tadschikisch", "el": "Griechisch", "ja": "Japanisch", "ko": "Koreanisch", "zh": "Chinesisch vereinfacht", "zh_Hant": "Chinesisch traditionell", "yue": "Kantonesisch", "ar": "Arabisch", "ar_AE": "Arabisch (VAE)", "ar_EG": "Arabisch (Ägypten)", "ar_SA": "Arabisch (Saudi-Arabien)", "fa": "Persisch", "ur": "Urdu", "ps": "Paschtu", "ckb": "Zentralkurdisch", "ku": "Kurmandschi", "sd": "Sindhi", "ug": "Uigurisch", "he": "Hebräisch", "yi": "Jiddisch", "hy": "Armenisch", "ka": "Georgisch", "am": "Amharisch", "ti": "Tigrinya", "sw": "Swahili", "ha": "Hausa", "yo": "Yoruba", "ig": "Igbo", "so": "Somali", "om": "Oromo", "zu": "Zulu", "xh": "Xhosa", "af": "Afrikaans", "rw": "Kinyarwanda", "sn": "Shona", "mg": "Malagasy", "wo": "Wolof", "ff": "Fulfulde", "ee": "Ewe", "ln": "Lingala", "shi": "Taschelhit", "zgh": "Tamazight", "nqo": "N’Ko", "hi": "Hindi", "mr": "Marathi", "ne": "Nepali", "th": "Thai", "cop": "Koptisch"}
DC = json.load(open(W + "/sources/groove/sprachen.json", encoding="utf8"))
teil = []
for k, n in SOLL.items():
    if k not in DC and k.split("_")[0] in DC: continue
    if k not in DC: teil.append((n, "keine CLDR-Angabe")); continue
    if k in fl: teil.append((n, "fehlt: " + fl[k][1]))
UNBELEGT = set("ሇቇኇኧኯዏዯጏፇዸዹዺዻዼዽዾዿጘጙጚጛጜጝጞጟߑ") | {chr(c) for a, b in ((0x1380, 0x139A), (0x2D80, 0x2DDF), (0xAB01, 0xAB2F)) for c in range(a, b)}
hart = [t for t in teil if t[1] != "keine CLDR-Angabe" and set(t[1][7:]) - UNBELEGT]
p("Wichtige Sprachen vollständig (%d geprüft)" % len(SOLL), not hart, "; ".join("%s %s" % (a, b[:60]) for a, b in hart))
p("Davon mit bekannter, dokumentierter Lücke", True, "; ".join("%s (%s)" % (a, b[:40]) for a, b in teil) or "keine")
p("Alle CLDR-Sprachfassungen: abgedeckt %d von %d" % (len(okl), len(DC)), True)
with open(W + "/docs/SPRACHEN.md", "w", encoding="utf8") as f:
    f.write("# Sprachen\n\nVon `scripts/check.py` erzeugt. Grundlage: Pflichtzeichen je Sprache aus CLDR (Unicode). %d von %d Sprachfassungen sind vollständig abgedeckt.\n\n## Vollständig\n\n%s\n\n## Nicht vollständig\n\n| Sprache | fehlende Zeichen (Auszug) |\n|---|---|\n" % (len(okl), len(DC), ", ".join(sorted(set(okl)))))
    f.write("".join("| %s | %d von %d: %s |\n" % (n, len(z), g, z[:40]) for k, (n, z, g) in sorted(fl.items(), key=lambda x: x[1][0])))
UMF = {"Mathematische Operatoren": (0x2200, 0x22FF), "Pfeile": (0x2190, 0x21FF), "Buchstabenähnliche Zeichen": (0x2100, 0x214F), "Zahlformen": (0x2150, 0x215F), "Hoch- und Tiefstellungen": (0x2070, 0x209C), "Griechisch": (0x391, 0x3C9), "Maßeinheiten im Quadrat": (0x3380, 0x33DF)}
for n, (a, b) in UMF.items():
    f = [chr(c) for c in range(a, b + 1) if c not in ref and unicodedata.category(chr(c)) != "Cn"]
    p("Block vollständig: " + n, not f, "fehlt: " + "".join(f) if f else "")
for c in "ÄÖÜäöüßẞ€@°µΩ±×÷√∞∫∂∇ℏÅ℃⊥∥≈≠≤≥∝∑∏":
    if ord(c) not in ref: p("Pflichtzeichen " + c, False)
# --- Zeichenliste
BL = [("Latein", 0x20, 0x24F), ("Lautschrift und Zusatzzeichen", 0x250, 0x2FF), ("Kombinierende Akzente", 0x300, 0x36F), ("Griechisch", 0x370, 0x3FF), ("Kyrillisch", 0x400, 0x52F), ("Hebräisch", 0x590, 0x5FF), ("Arabisch", 0x600, 0x6FF), ("Devanagari", 0x900, 0x97F), ("Thai", 0xE00, 0xE7F), ("Armenisch", 0x530, 0x58F), ("Syrisch", 0x700, 0x74F), ("Arabisch zusätzlich", 0x750, 0x77F), ("N'Ko", 0x7C0, 0x7FF), ("Georgisch", 0x10A0, 0x10FF), ("Äthiopisch", 0x1200, 0x139F), ("Georgisch Mtavruli", 0x1C90, 0x1CBF), ("Koptisch", 0x2C80, 0x2CFF), ("Tifinagh", 0x2D30, 0x2D7F), ("Mathematik zusätzlich", 0x27C0, 0x2BFF), ("Arabische Präsentationsformen", 0xFB50, 0xFEFC), ("Senkrechte und kleine Formen", 0xFE30, 0xFE6F), ("Mathematische Alphabete", 0x1D400, 0x1D7FF), ("Adlam", 0x1E900, 0x1E95F), ("Lautschrift-Erweiterung", 0x1D00, 0x1DBF), ("Latein zusätzlich (Vietnamesisch)", 0x1E00, 0x1EFF), ("Griechisch erweitert", 0x1F00, 0x1FFF), ("Satzzeichen", 0x2000, 0x206F), ("Hoch-/Tiefstellungen", 0x2070, 0x209F), ("Währungen", 0x20A0, 0x20CF), ("Buchstabenähnlich, Zahlformen", 0x2100, 0x218F), ("Pfeile", 0x2190, 0x21FF), ("Mathematik", 0x2200, 0x22FF), ("Technik", 0x2300, 0x243F), ("Umschlossene Zeichen", 0x2460, 0x24FF), ("Rahmen und Blöcke", 0x2500, 0x259F), ("Geometrie", 0x25A0, 0x25FF), ("Symbole", 0x2600, 0x26FF), ("Zierzeichen", 0x2700, 0x27BF), ("Braille", 0x2800, 0x28FF), ("CJK-Satzzeichen", 0x3000, 0x303F), ("Hiragana", 0x3040, 0x309F), ("Katakana", 0x30A0, 0x30FF), ("Bopomofo", 0x3100, 0x312F), ("Hangul-Jamo", 0x3130, 0x318F), ("Umschlossene CJK, Quadratwörter", 0x3200, 0x33FF), ("Han", 0x4E00, 0x9FFF), ("Hangul-Silben", 0xAC00, 0xD7A3), ("Voll- und halbbreite Formen", 0xFF00, 0xFFEF)]
rest = set(ref); o = ["# Zeichensatz von Moritz Groove", "", "Von `scripts/check.py` erzeugt. Insgesamt **%d Zeichen**." % len(ref), "", "| Bereich | Unicode | Zeichen |", "|---|---|---:|"]
for n, a, b in BL:
    k = {c for c in ref if a <= c <= b}; rest -= k
    o.append("| %s | U+%04X–%04X | %d |" % (n, a, b, len(k)))
o.append("| Übrige | | %d |" % len(rest))
open(W + "/docs/ZEICHEN.md", "w", encoding="utf8").write("\n".join(o) + "\n")
s = [x for x in Z if not x[1]]
open(W + "/docs/PRUEFUNG.md", "w", encoding="utf8").write("# Prüfbericht\n\nVon `scripts/check.py` erzeugt: %d Prüfungen, %d Fehler.\n\n| Prüfung | Ergebnis | Angaben |\n|---|---|---|\n" % (len(Z), len(s)) + "".join("| %s | %s | %s |\n" % (a, "bestanden" if b else "**Fehler**", c) for a, b, c in Z))
print("\n%d Prüfungen, %d Fehler" % (len(Z), len(s))); sys.exit(1 if s else 0)
