#!/usr/bin/env python3
# Author: Moritz
# Nachbearbeitung der von fontmake gebauten Fonts: Namen, Stil-Bits, STAT, gasp,
# Überlappungs-Flags der variablen Fonts, Hinting der statischen TTF und WOFF2.
# Wird von build.py aufgerufen.
import importlib
import os
import shutil
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.normpath(os.path.join(HIER, ".."))
sys.path.insert(0, os.path.join(WURZEL, "sources"))

from fontTools.ttLib import TTFont, newTable                       # noqa: E402
from fontTools.otlLib.builder import buildStatTable                # noqa: E402

import config                                                      # noqa: E402
from baukasten import namen                                        # noqa: E402

HINTING_BERICHT = os.path.join(WURZEL, "build", "hinting.txt")


def log(*a):
    print("[nach]", *a, flush=True)


def _name(font, nid, text):
    font["name"].setName(text, nid, 3, 1, 0x409)      # nur Windows/Unicode, keine Mac-Einträge


def _name_weg(font, nid):
    font["name"].names = [n for n in font["name"].names if n.nameID != nid]


def _gemeinsam(font, ps, art):
    """Namenseinträge, die in allen Fonts gleich sind (bis auf die Versionsnummer der Familie)."""
    version = namen.version(config, art)
    font["name"].names = [n for n in font["name"].names if n.platformID == 3]
    _name(font, 0, config.COPYRIGHT)
    _name(font, 3, "%s;%s;%s" % (version, config.VENDOR_ID.strip(), ps))
    _name(font, 5, "Version %s" % version)
    _name(font, 8, config.DESIGNER)
    _name(font, 9, config.DESIGNER)
    _name(font, 13, config.LICENSE_NAME)
    if config.LICENSE_URL:
        _name(font, 14, config.LICENSE_URL)
    else:
        _name_weg(font, 14)
    font["OS/2"].achVendID = config.VENDOR_ID
    font["OS/2"].fsType = 0
    font["head"].fontRevision = float(version)


def _stilbits(font, kursiv, fett):
    os2, head = font["OS/2"], font["head"]
    fs = os2.fsSelection & ~0b1100001          # ITALIC, BOLD, REGULAR löschen
    mac = 0
    if kursiv:
        fs |= 1; mac |= 2
    if fett:
        fs |= 1 << 5; mac |= 1
    if not kursiv and not fett:
        fs |= 1 << 6
    fs |= 1 << 7                               # USE_TYPO_METRICS
    os2.fsSelection = fs
    head.macStyle = mac
    if os2.version < 4:
        os2.version = 4


def _gasp_ungehintet(font):
    g = newTable("gasp")
    g.gaspRange = {0xFFFF: 0x000A}             # Graustufen und symmetrische Glättung in allen Größen
    font["gasp"] = g


def _stat(font, art, werte):
    if namen.ist_kursiv(art):
        ital = [dict(value=1, name=config.CURSIVE_STIL)]
    elif namen.hat_kursive(art):
        ital = [dict(value=0, name="Roman", flags=0x2, linkedValue=1)]      # hat eine Kursive
    else:
        ital = [dict(value=0, name="Roman", flags=0x2)]
    if "STAT" in font:
        del font["STAT"]
    buildStatTable(font, [dict(tag="wght", name="Weight", values=werte), dict(tag="ital", name="Italic", values=ital)],
                   elidedFallbackName="Regular", macNames=False)


def _stat_wert(d):
    w = dict(value=d["gewicht"], name=d["achsname"])
    if d["gewicht"] == 400:
        w["flags"] = 0x2
        w["linkedValue"] = 700
    return w


def _statisch_tabellen(font, art, d):
    """Namen, Stilbits, Gewicht und STAT eines statischen Schnitts (TTF und OTF gleich)."""
    _gemeinsam(font, d["ps"], art)
    for nid in (1, 2, 4, 6, 16, 17, 21, 22, 25):
        _name_weg(font, nid)
    for nid, text in namen.namenstabelle(d).items():
        _name(font, nid, text)
    _stilbits(font, d["kursiv"], d["fett"])
    font["OS/2"].usWeightClass = d["gewicht"]
    _stat(font, art, [_stat_wert(d)])


def _otf_hinten(quelle, zw):
    """Hintet Latein, Griechisch und Kyrillisch (sie haben Ausrichtungszonen) mit otfautohint. Zeichen, an denen
    das Werkzeug scheitert, bleiben ungehintet. Liefert (Datei, gehintet?)."""
    import re
    import subprocess
    f = TTFont(quelle, lazy=True)
    ziel = {n for c, n in f.getBestCmap().items() if 0x20 < c < 0x530 or 0x1E00 <= c < 0x2000}
    liste = quelle[:-4] + "-hint.txt"
    for _ in range(8):
        with open(liste, "w") as o:
            o.write(",".join(sorted(ziel)))
        if os.path.exists(zw):
            os.remove(zw)
        r = subprocess.run([sys.executable, "-m", "afdko.otfautohint", quelle, "-o", zw, "-p", "1", "--glyphs-file", liste],
                           capture_output=True, text=True)
        if os.path.exists(zw):
            return zw, True
        schlecht = set(re.findall(r"\(([\w.]+)\)[^\n]*ERROR", r.stdout + r.stderr)) | set(re.findall(r"ERROR[^\n]*?\b(uni[0-9A-F]{4})", r.stdout + r.stderr))
        if not schlecht & ziel:
            log("OTF-Hinting ohne Ergebnis:", (r.stderr or r.stdout)[-300:])
            break
        log("ohne Hinting: " + ", ".join(sorted(schlecht & ziel)))
        ziel -= schlecht
    return quelle, False


def statisch_otf(art, quelle, d, ziel_otf, hinting=True):
    """OTF (CFF): dieselben Tabellen wie die TTF. Die Umrisse bleiben kubisch wie in den Quellen.
    Hinting: otfautohint (AFDKO) setzt aus den eigenen Umrissen, Zonen und Standardstämmen die
    Stamm-Hints je Glyphe; danach werden die Umrisse wieder zu Unterprogrammen verdichtet."""
    gehintet = False
    if hinting:
        zw = quelle[:-4] + "-gehintet.otf"
        try:
            quelle, gehintet = _otf_hinten(quelle, zw)
        except (Exception, SystemExit) as e:   # Hinting ist nicht bauentscheidend
            log("OTF-Hinting fehlgeschlagen für %s: %s" % (d["ps"], e))
    font = TTFont(quelle)
    if gehintet:
        import cffsubr
        cffsubr.subroutinize(font)
    _statisch_tabellen(font, art, d)
    cff = font["CFF "].cff
    top = cff.topDictIndex[0]
    cff.fontNames = [d["ps"]]
    top.FullName = d["voll"]
    top.FamilyName = d["typo_familie"]
    top.Copyright = config.COPYRIGHT
    top.version = namen.version(config, art)
    font.save(ziel_otf)
    return gehintet


def statisch(art, quelle, d, ziel_ttf, ziel_woff2, hinting=True):
    font = TTFont(quelle)
    _statisch_tabellen(font, art, d)
    _gasp_ungehintet(font)
    zw = quelle[:-4] + "-fertig.ttf"
    font.save(zw)
    gehintet = False
    if hinting:
        try:
            from ttfautohint import ttfautohint
            ttfautohint(in_file=zw, out_file=ziel_ttf, no_info=True, default_script="latn", fallback_script="none")
            gehintet = True
        except Exception as e:                 # Hinting ist nicht bauentscheidend
            log("Hinting fehlgeschlagen für %s: %s" % (d["ps"], e))
    if not gehintet:
        shutil.copyfile(zw, ziel_ttf)
    else:
        f1 = TTFont(ziel_ttf)
        f1["head"].flags |= 1 << 3             # gehintet: Größen auf ganze Pixel runden
        f1.save(ziel_ttf)
    f2 = TTFont(ziel_ttf)
    f2.flavor = "woff2"
    f2.save(ziel_woff2)
    return gehintet


def variabel(art, quelle, schn, ziel_ttf, ziel_woff2):
    font = TTFont(quelle)
    # Der variable Font trägt die Namen des Schnitts an seiner Standardlage (Moritz Beat: Light)
    standard = int(round(font["fvar"].axes[0].defaultValue))
    reg = [d for d in schn if d["gewicht"] == standard][0]
    _gemeinsam(font, reg["ps"], art)
    for nid in (1, 2, 4, 6, 16, 17, 21, 22, 25):
        _name_weg(font, nid)
    for nid, text in namen.namenstabelle(reg).items():
        _name(font, nid, text)
    _name(font, 25, "".join(c for c in namen.dateistamm(config, art) if c.isalnum()))
    _stilbits(font, reg["kursiv"], False)
    font["OS/2"].usWeightClass = reg["gewicht"]
    # fvar-Instanzen benennen
    nach_gewicht = {d["gewicht"]: d for d in schn}
    belegt = max(n.nameID for n in font["name"].names)
    nid = max(256, belegt + 1)
    for inst in font["fvar"].instances:
        d = nach_gewicht[int(round(inst.coordinates["wght"]))]
        _name(font, nid, d["typo_stil"]); inst.subfamilyNameID = nid; nid += 1
        _name(font, nid, d["ps"]); inst.postscriptNameID = nid; nid += 1
    # STAT: Gewichtsachse und Kursiv-Achse
    _stat(font, art, [_stat_wert(d) for d in schn])
    # ungehintet: gasp und Standard-prep (Aussetzer-Kontrolle)
    _gasp_ungehintet(font)
    from fontTools.ttLib.tables import ttProgram
    prep = newTable("prep")
    prep.program = ttProgram.Program()
    prep.program.fromAssembly(["PUSHW[]", "511", "SCANCTRL[]", "PUSHB[]", "4", "SCANTYPE[]"])
    font["prep"] = prep
    # Überlappungen bleiben in variablen Fonts erhalten: Flags setzen
    glyf = font["glyf"]
    for name in font.getGlyphOrder():
        g = glyf[name]
        if g.isComposite():
            g.components[0].flags |= 0x0400
        elif g.numberOfContours > 0:
            g.flags[0] |= 0x40
    font.save(ziel_ttf)
    f2 = TTFont(ziel_ttf)
    f2.flavor = "woff2"
    f2.save(ziel_woff2)


def standard_datei(art, schn):
    """Schreibt fonts/standard/<Familie>.ttf: der voreingestellte Schnitt der Familie als einzelne
    Datei ohne Stilnamen. Umrisse und Hinting sind die des Schnitts; die Namen lauten auf die
    Familie mit Stil Regular, damit die Datei allein als „die“ Schrift erscheint."""
    stil = getattr(config, "STANDARD_SCHNITT", {}).get(art)
    ordner = os.path.join(config.SCHRIFTEN, "standard")
    stamm = "".join(c for c in namen.dateistamm(config, art) if c.isalnum())
    ziel = os.path.join(ordner, stamm + ".ttf")
    if not stil:
        return None
    d = [x for x in schn if x["stil"] == stil][0]
    os.makedirs(ordner, exist_ok=True)
    font = TTFont(os.path.join(config.SCHRIFTEN, "ttf", d["datei"] + ".ttf"))
    familie = namen.anzeigename(config, art)
    _gemeinsam(font, stamm, art)
    for nid in (1, 2, 4, 6, 16, 17, 21, 22, 25):
        _name_weg(font, nid)
    for nid, text in {1: familie, 2: "Regular", 4: familie, 6: stamm}.items():
        _name(font, nid, text)
    _name(font, 10, "%s %s als einzelne Standard-Datei." % (familie, stil))
    _stilbits(font, False, False)
    font["OS/2"].usWeightClass = 400
    _stat(font, art, [dict(value=400, name="Regular", flags=0x2)])
    font.save(ziel)
    return ziel


def _auftrag(a):
    """Ein Arbeitsschritt der Nachbearbeitung (läuft in einem eigenen Prozess)."""
    was, aus, d, schn, hinting = a
    f = config.SCHRIFTEN
    if was == "ttf":
        ok = statisch("groove", os.path.join(aus, "ttf", d["ps"] + ".ttf"), d, os.path.join(f, "ttf", d["datei"] + ".ttf"),
                      os.path.join(f, "webfonts", d["datei"] + ".woff2"), hinting)
        return "%s.ttf\t%s" % (d["datei"], "ttfautohint" if ok else "ungehintet")
    if was == "otf":
        ok = statisch_otf("groove", os.path.join(aus, "otf", d["ps"] + ".otf"), d, os.path.join(f, "otf", d["datei"] + ".otf"), hinting)
        return "%s.otf\t%s" % (d["datei"], "otfautohint" if ok else "ungehintet")
    stamm = namen.dateistamm(config, "groove")
    variabel("groove", os.path.join(aus, stamm + "-VF.ttf"), schn, os.path.join(f, "variable", stamm + "[wght].ttf"),
             os.path.join(f, "webfonts", stamm + "[wght].woff2"))
    return "%s[wght]\tungehintet (variabel)" % stamm


def alles(aus, hinting_ttf=True, hinting_otf=True, prozesse=6):
    import multiprocessing as mp
    formen = importlib.import_module("groove.formen")
    schn = namen.schnitte(config, "groove", formen.INSTANZEN)
    for unter in ("ttf", "otf", "variable", "webfonts", "standard"):
        os.makedirs(os.path.join(config.SCHRIFTEN, unter), exist_ok=True)
    os.makedirs(os.path.dirname(HINTING_BERICHT), exist_ok=True)
    auf = [("var", aus, None, schn, False)] + [("otf", aus, d, schn, hinting_otf) for d in schn] + [("ttf", aus, d, schn, hinting_ttf) for d in schn]
    bericht = []
    with mp.Pool(prozesse) as pool:
        for z in pool.imap_unordered(_auftrag, auf, chunksize=1):
            bericht.append(z)
            log(z.replace("\t", ": "))
    standard_datei("groove", schn)
    with open(HINTING_BERICHT, "w") as f:
        f.write("\n".join(sorted(bericht)) + "\n")
    log("fertig: %d statische Schnitte, 1 variabler Font, WOFF2, Standard-Datei" % len(schn))
