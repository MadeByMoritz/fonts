#!/usr/bin/env python3
# Author: Moritz
# Prüft die fertigen Fonts gegen den Auftrag und schreibt
#   docs/ZEICHEN.md    Tabelle aller Codepunkte je Familie und Schnitt (aus den Fonts gelesen)
#   docs/PRUEFUNG.md   Ergebnisse dieser Prüfung und, falls vorhanden, von fontbakery
#
#   python3 scripts/check.py                  eigene Prüfungen
#   python3 scripts/check.py --fontbakery     zusätzlich fontbakery (Profil universal), dauert länger
import glob
import importlib
import json
import os
import subprocess
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.normpath(os.path.join(HIER, ".."))
sys.path.insert(0, os.path.join(WURZEL, "sources"))

from fontTools.ttLib import TTFont                               # noqa: E402
from fontTools.pens.recordingPen import DecomposingRecordingPen  # noqa: E402
from fontTools.pens.boundsPen import BoundsPen                   # noqa: E402

import config                                                    # noqa: E402
from baukasten import zeichensatz, namen                         # noqa: E402

ARTEN = namen.ARTEN
TTF = os.path.join(WURZEL, "fonts", "ttf")
VAR = os.path.join(WURZEL, "fonts", "variable")
VF_DATEI = {art: namen.variabel_datei(config, art) for art in ARTEN}
FB_JSON = os.path.join(WURZEL, "build", "fontbakery.json")
# verdichtetes Ergebnis des letzten fontbakery-Laufs; liegt im Repo, damit PRUEFUNG.md
# auch ohne neuen fontbakery-Lauf gleich bleibt
FB_ERGEBNIS = os.path.join(WURZEL, "docs", "fontbakery-ergebnis.json")
# Paare, die sich nicht gleichen dürfen (Auftrag Abschnitt 4 und 5)
PAARE = [("I", "l"), ("I", "1"), ("l", "1"), ("I", "|"), ("l", "|"), ("O", "0"), ("O", "D"), ("O", "Q"), ("D", "0"),
         ("B", "8"), ("S", "5"), ("A", "M"), ("r", "n"), ("c", "d")]


def schnitte():
    out = {}
    for art in ARTEN:
        formen = importlib.import_module(art + ".formen")
        out[art] = namen.schnitte(config, art, formen.INSTANZEN)
    return out


def anzeigename(art):
    return namen.anzeigename(config, art)


def umriss(font, gs, name):
    pen = DecomposingRecordingPen(gs)
    gs[name].draw(pen)
    return pen.value


def hat_farbe(gs, name):
    bp = BoundsPen(gs)
    gs[name].draw(bp)
    return bp.bounds is not None


def raster(gs, name, zeilen=48, spalten=40):
    """Grobes Rasterbild (gerade-ungerade-Regel), auf die eigene Hülle normiert."""
    pen = DecomposingRecordingPen(gs)
    gs[name].draw(pen)
    polys, cur = [], []
    pos = (0, 0)
    for op, args in pen.value:
        if op == "moveTo":
            cur = [args[0]]; pos = args[0]
        elif op == "lineTo":
            cur.append(args[0]); pos = args[0]
        elif op == "qCurveTo":
            pts = list(args)
            # implizite Punkte einer TrueType-Kurvenfolge
            ende = pts[-1]
            ctrl = pts[:-1]
            start = pos
            for i, c in enumerate(ctrl):
                nxt = ende if i == len(ctrl) - 1 else ((c[0] + ctrl[i + 1][0]) / 2.0, (c[1] + ctrl[i + 1][1]) / 2.0)
                for t in (0.25, 0.5, 0.75, 1.0):
                    m = 1 - t
                    cur.append((m * m * start[0] + 2 * m * t * c[0] + t * t * nxt[0],
                                m * m * start[1] + 2 * m * t * c[1] + t * t * nxt[1]))
                start = nxt
            pos = ende
        elif op in ("closePath", "endPath"):
            if cur:
                polys.append(cur)
            cur = []
    if not polys:
        return None
    xs = [p[0] for pl in polys for p in pl]
    ys = [p[1] for pl in polys for p in pl]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    w, h = max(x1 - x0, 1.0), max(y1 - y0, 1.0)
    bild = []
    for r in range(zeilen):
        y = y0 + (r + 0.5) * h / zeilen
        schn = []
        for pl in polys:
            n = len(pl)
            for i in range(n):
                (ax, ay), (bx, by) = pl[i], pl[(i + 1) % n]
                if (ay <= y < by) or (by <= y < ay):
                    schn.append(ax + (bx - ax) * (y - ay) / (by - ay))
        schn.sort()
        zeile = [0] * spalten
        for i in range(0, len(schn) - 1, 2):
            a = int((schn[i] - x0) / w * spalten + 0.5)
            b = int((schn[i + 1] - x0) / w * spalten + 0.5)
            for c in range(max(a, 0), min(b, spalten)):
                zeile[c] = 1
        bild.append(zeile)
    return bild, w, h


def unterschied(gs, a, b):
    """Anteil unterschiedlicher Rasterpunkte zweier Zeichen (0 = gleich), dazu das
    Verhältnis der Seitenverhältnisse. Verglichen werden die auf gleiche Höhe und
    ihre jeweilige Breite normierten Formen."""
    ra, rb = raster(gs, a), raster(gs, b)
    ba, wa, ha = ra
    bb, wb, hb = rb
    gesamt = versch = 0
    for za, zb in zip(ba, bb):
        for x, y in zip(za, zb):
            if x or y:
                gesamt += 1
                if x != y:
                    versch += 1
    form = versch / float(max(gesamt, 1))
    sa, sb = wa / ha, wb / hb
    seiten = abs(sa - sb) / max(sa, sb)
    hoehe = abs(ha - hb) / max(ha, hb)
    return max(form, seiten, hoehe), form, seiten, hoehe


class Bericht:
    def __init__(self):
        self.punkte = []        # (Titel, ok, [Zeilen])

    def punkt(self, titel, ok, zeilen=()):
        self.punkte.append((titel, ok, list(zeilen)))
        print("[check] %s: %s" % ("ok  " if ok else "FAIL", titel), flush=True)
        if not ok:
            for z in zeilen[:12]:
                print("         " + z)

    @property
    def ok(self):
        return all(p[1] for p in self.punkte)


def pruefe(bericht):
    schn = schnitte()
    fonts = {}
    for art in ARTEN:
        for d in schn[art]:
            fonts[(art, d["stil"])] = TTFont(os.path.join(TTF, d["datei"] + ".ttf"))
        fonts[(art, "variabel")] = TTFont(os.path.join(VAR, VF_DATEI[art] + ".ttf"))

    # 1. Zeichensatz vollständig, keine leeren Umrisse außer bei Leerzeichen
    fehler = []
    for (art, stil), f in fonts.items():
        cmap = f.getBestCmap()
        gs = f.getGlyphSet()
        for cp in zeichensatz.ALLE:
            if cp not in cmap:
                fehler.append("%s %s: U+%04X fehlt" % (art, stil, cp))
                continue
            leer = not hat_farbe(gs, cmap[cp])
            if leer != (cp in zeichensatz.OHNE_UMRISS):
                fehler.append("%s %s: U+%04X %s" % (art, stil, cp, "ist leer" if leer else "sollte leer sein"))
        if ".notdef" not in f.getGlyphOrder() or not hat_farbe(gs, ".notdef"):
            fehler.append("%s %s: .notdef fehlt oder ist leer" % (art, stil))
    bericht.punkt("Zeichensatz: alle %d Codepunkte in jedem Schnitt, ohne Umriss nur die Leerzeichen" % len(zeichensatz.ALLE),
                  not fehler, fehler)

    # 2. Kursiven: jede Glyphe hat die Dickte ihrer aufrechten Schrift und ist geneigt
    fehler = []
    gezaehlt = 0

    def grenzen(gs, name):
        bp = BoundsPen(gs)
        gs[name].draw(bp)
        return bp.bounds

    paare = []
    for kursiv, aufrecht in sorted(namen.KURSIV_VON.items()):
        name = anzeigename(kursiv)
        paare += [("%s %s" % (name, d["stil"]), fonts[(kursiv, d["stil"])], fonts[(aufrecht, d["stil"])], aufrecht) for d in schn[kursiv]]
        paare.append(("%s variabel" % name, fonts[(kursiv, "variabel")], fonts[(aufrecht, "variabel")], aufrecht))
    for stil, fc, ft, aufrecht in paare:
        gc, gt = fc.getGlyphSet(), ft.getGlyphSet()
        if fc.getBestCmap() != ft.getBestCmap():
            fehler.append("%s: Zeichenzuordnung weicht von %s ab" % (stil, anzeigename(aufrecht)))
        for name in ft.getGlyphOrder():
            if name not in gc:
                fehler.append("%s: %s fehlt" % (stil, name))
                continue
            gezaehlt += 1
            if fc["hmtx"][name][0] != ft["hmtx"][name][0]:
                fehler.append("%s %s: Dickte %d statt %d" % (stil, name, fc["hmtx"][name][0], ft["hmtx"][name][0]))
            bc, bt = grenzen(gc, name), grenzen(gt, name)
            if (bc is None) != (bt is None):
                fehler.append("%s %s: Umriss fehlt oder ist überzählig" % (stil, name))
            elif bc is not None:
                if abs(bc[1] - bt[1]) > 4 or abs(bc[3] - bt[3]) > 4:
                    fehler.append("%s %s: Höhe weicht ab" % (stil, name))
                if not stil.endswith("variabel") and umriss(fc, gc, name) == umriss(ft, gt, name):
                    fehler.append("%s %s: nicht geneigt" % (stil, name))
    bericht.punkt("Kursiven: jede Glyphe geneigt, Dickten und Höhen identisch mit der aufrechten Schrift (%s; %d Vergleiche)"
                  % ("; ".join("%s zu %s" % (anzeigename(k), anzeigename(a)) for k, a in sorted(namen.KURSIV_VON.items())), gezaehlt),
                  not fehler, fehler[:40])

    # 3. Master kompatibel, variable Fonts gebaut
    fehler = []
    import ufoLib2
    for art in ARTEN:
        pfade = sorted(glob.glob(os.path.join(WURZEL, "sources", art, "masters", "*.ufo")))
        if len(pfade) < 2:
            fehler.append("%s: weniger als zwei Master" % art)
            continue
        ufos = [ufoLib2.Font.open(p) for p in pfade]
        for g0 in ufos[0]:
            s0 = [[(pt.type) for pt in c.points] for c in g0.contours], [c.baseGlyph for c in g0.components]
            for u in ufos[1:]:
                if g0.name not in u:
                    fehler.append("%s: %s fehlt in einem Master" % (art, g0.name)); continue
                g = u[g0.name]
                s = [[(pt.type) for pt in c.points] for c in g.contours], [c.baseGlyph for c in g.components]
                if s != s0:
                    fehler.append("%s: %s ist nicht punktkompatibel" % (art, g0.name))
        f = fonts[(art, "variabel")]
        if "fvar" not in f or "gvar" not in f:
            fehler.append("%s: variabler Font ohne fvar/gvar" % art)
        else:
            achse = f["fvar"].axes[0]
            soll = {"display": (200, 900)}.get(art, (200, 700))
            if (achse.axisTag, achse.minValue, achse.maxValue) != ("wght",) + soll:
                fehler.append("%s: Achse %s %s–%s" % (art, achse.axisTag, achse.minValue, achse.maxValue))
            if len(f["fvar"].instances) != len(schn[art]):
                fehler.append("%s: %d benannte Instanzen" % (art, len(f["fvar"].instances)))
            soll_std = importlib.import_module(art + ".formen")
            soll_std = getattr(soll_std, "STANDARD", 400)
            if achse.defaultValue != soll_std or f["OS/2"].usWeightClass != soll_std:
                fehler.append("%s: Standardlage %s, usWeightClass %s statt %s" % (art, achse.defaultValue, f["OS/2"].usWeightClass, soll_std))
    bericht.punkt("Master punktkompatibel, variable Fonts mit Achse wght, allen benannten Instanzen und der vorgesehenen Standardlage", not fehler, fehler)

    # 4. Vertikale Metriken identisch, Zeilenabstand 0, USE_TYPO_METRICS, Umrisse innerhalb
    fehler = []
    werte = set()
    for (art, stil), f in fonts.items():
        o, h = f["OS/2"], f["hhea"]
        w = (h.ascent, h.descent, h.lineGap, o.sTypoAscender, o.sTypoDescender, o.sTypoLineGap, o.usWinAscent, o.usWinDescent,
             f["head"].unitsPerEm)
        werte.add(w)
        if not (h.ascent == o.sTypoAscender == o.usWinAscent and h.descent == o.sTypoDescender == -o.usWinDescent):
            fehler.append("%s %s: hhea/typo/win stimmen nicht überein: %s" % (art, stil, w))
        if h.lineGap or o.sTypoLineGap:
            fehler.append("%s %s: lineGap nicht 0" % (art, stil))
        if not o.fsSelection & 0x80:
            fehler.append("%s %s: USE_TYPO_METRICS fehlt" % (art, stil))
        if f["head"].yMax > o.usWinAscent or f["head"].yMin < -o.usWinDescent:
            fehler.append("%s %s: Umriss ragt über die Zeile hinaus (%d..%d)" % (art, stil, f["head"].yMin, f["head"].yMax))
    if len(werte) != 1:
        fehler.append("unterschiedliche vertikale Metriken: %s" % sorted(werte))
    bericht.punkt("Vertikale Metriken in allen Fonts identisch (%s)" % (sorted(werte)[0][:3] if werte else "-",), not fehler, fehler)

    # 5. Metadaten
    fehler = []
    for art in ARTEN:
        for d in schn[art]:
            f = fonts[(art, d["stil"])]
            n = f["name"]
            soll = namen.namenstabelle(d)
            for nid, text in soll.items():
                if n.getDebugName(nid) != text:
                    fehler.append("%s: Name %d ist „%s“ statt „%s“" % (d["datei"], nid, n.getDebugName(nid), text))
            if n.getDebugName(0) != config.COPYRIGHT:
                fehler.append("%s: Copyright" % d["datei"])
            if n.getDebugName(13) != config.LICENSE_NAME:
                fehler.append("%s: Lizenzname" % d["datei"])
            if (n.getDebugName(14) or "") != config.LICENSE_URL:
                fehler.append("%s: Lizenz-URL" % d["datei"])
            o = f["OS/2"]
            if o.fsType != 0:
                fehler.append("%s: fsType %d" % (d["datei"], o.fsType))
            if o.usWeightClass != d["gewicht"]:
                fehler.append("%s: usWeightClass %d" % (d["datei"], o.usWeightClass))
            if o.achVendID != config.VENDOR_ID:
                fehler.append("%s: Vendor-ID „%s“" % (d["datei"], o.achVendID))
            kursiv, fett = bool(o.fsSelection & 1), bool(o.fsSelection & 0x20)
            if kursiv != d["kursiv"] or fett != d["fett"]:
                fehler.append("%s: Stil-Bits kursiv=%s fett=%s" % (d["datei"], kursiv, fett))
            if namen.ist_kursiv(art) and abs(f["post"].italicAngle) < 1:
                fehler.append("%s: italicAngle fehlt" % d["datei"])
            if any(n_.nameID in (1, 4) and "Reserved" in n_.toUnicode() for n_ in n.names):
                fehler.append("%s: unerwarteter Namenseintrag" % d["datei"])
    bericht.punkt("Font-Metadaten aus config.py: Namen, Stilverknüpfung, usWeightClass, fsType 0, Vendor-ID", not fehler, fehler)

    # 6. Features
    fehler = []
    soll_gsub = {"ccmp", "case", "lnum", "onum", "pnum", "tnum", "zero", "frac", "sups", "subs", "ordn"}
    for (art, stil), f in fonts.items():
        gsub = set(r.FeatureTag for r in f["GSUB"].table.FeatureList.FeatureRecord)
        gpos = set(r.FeatureTag for r in f["GPOS"].table.FeatureList.FeatureRecord)
        fehlt = (soll_gsub - gsub) | (({"mark", "mkmk"} if art == "mono" else {"kern", "mark", "mkmk"}) - gpos)
        if art == "mono" and "kern" in gpos:
            fehler.append("%s %s: Kerning in der dicktengleichen Schrift" % (art, stil))
        if art == "display" and "ss01" not in gsub:
            fehlt.add("ss01")
        if art != "display" and "ss01" in gsub:
            fehler.append("%s %s: ss01 gehört nur in die Display" % (art, stil))
        if fehlt:
            fehler.append("%s %s: Features fehlen: %s" % (art, stil, " ".join(sorted(fehlt))))
    bericht.punkt("OpenType-Features vorhanden (kern außer Monospace, mark, mkmk, ccmp, case, lnum/onum, pnum/tnum, zero, frac, sups, subs, ordn; ss01 nur Display)",
                  not fehler, fehler)

    # 6b. Features wirken: mit HarfBuzz gesetzt, Ergebnis geprüft
    fehler = []
    import uharfbuzz as hb

    def setze(pfad, text, merkmale=None):
        with open(pfad, "rb") as fh:
            font = hb.Font(hb.Face(fh.read()))
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(font, buf, merkmale or {})
        return buf.glyph_infos, buf.glyph_positions

    for (art, stil), f in fonts.items():
        pfad = f.reader.file.name
        folge = f.getGlyphOrder()
        cmap = f.getBestCmap()
        wer = "%s %s" % (art, stil)

        def namen_von(text, merkmale=None):
            return [folge[i.codepoint] for i in setze(pfad, text, merkmale)[0]]

        erwartet = [
            ("zero", "0", {"zero": True}, ["zero.zero"]),
            ("onum", "0123456789", {"onum": True}, [z_ + ".osf" for z_ in ("zero one two three four five six seven eight nine").split()]),
            ("tnum", "1", {"tnum": True}, ["one.tf"]),
            ("onum+tnum", "3", {"onum": True, "tnum": True}, ["three.osf.tf"]),
            ("onum+tnum+zero", "0", {"onum": True, "tnum": True, "zero": True}, ["zero.zero.osf.tf"]),
            ("frac", "1/2", {"frac": True}, ["one.numr", "fraction", "two.dnom"]),
            ("frac", "3/45", {"frac": True}, ["three.numr", "fraction", "four.dnom", "five.dnom"]),
            ("sups", "2", {"sups": True}, [cmap[0xB2]]),
            ("subs", "2", {"subs": True}, [cmap[0x2082]]),
            ("case", "(-)", {"case": True}, ["parenleft.case", "hyphen.case", "parenright.case"]),
            ("ordn", "1a 2o", {"ordn": True}, ["one", "ordfeminine", "space", "two", "ordmasculine"]),
            ("ordn", "No.", {"ordn": True}, [cmap[0x2116]]),
            # Buchstaben ohne fertiges Akzentzeichen, damit HarfBuzz nicht vorab zusammensetzt
            ("ccmp", "j\u0301", None, ["uni0237", "acutecomb"]),
            ("ccmp", "X\u0301", None, ["X", "acutecomb.case"]),
        ]
        if art == "display":
            erwartet.append(("ss01", "OÖ", {"ss01": True}, ["O.ss01", "Odieresis.ss01"]))
        for feat, text, merkmale, soll in erwartet:
            ist = namen_von(text, merkmale)
            if ist != soll:
                fehler.append("%s: %s auf „%s“ ergibt %s statt %s" % (wer, feat, text, ist, soll))
        # Tabellenziffern: alle gleich breit
        _, pos = setze(pfad, "0123456789", {"tnum": True})
        if len(set(p_.x_advance for p_ in pos)) != 1:
            fehler.append("%s: Tabellenziffern sind nicht gleich breit" % wer)
        # Kerning: Paare, die in jeder Schrift mit Kerning ausgeglichen sein müssen.
        # (AV gehört nicht dazu: Die Schrägen stehen schon über ihre Vor- und Nachbreiten eng.)
        for paar in (() if art == "mono" else ("To", "T.", "r,")):
            _, pos = setze(pfad, paar)
            ohne = sum(f["hmtx"][cmap[ord(c)]][0] for c in paar)
            if sum(p_.x_advance for p_ in pos) >= ohne:
                fehler.append("%s: kein Kerning bei %s" % (wer, paar))
        # Akzentpositionierung: der Akzent sitzt über dem Buchstaben, nicht dahinter
        _, pos = setze(pfad, "x\u0301")
        if not (len(pos) == 2 and pos[1].x_advance == 0 and pos[1].x_offset < 0):
            fehler.append("%s: kombinierender Akzent wird nicht positioniert" % wer)
    bericht.punkt("Features wirken (mit HarfBuzz gesetzt): Ziffernvarianten, Brüche, Hoch-/Tiefstellung, case, ordn, ccmp, ss01, Kerning, Akzente",
                  not fehler, fehler)

    # 6c. Variable Fonts stimmen an den benannten Instanzen mit den statischen Schnitten überein
    fehler = []
    from fontTools.varLib import instancer
    for art in ARTEN:
        for d in schn[art]:
            vf = TTFont(os.path.join(VAR, VF_DATEI[art] + ".ttf"))
            inst = instancer.instantiateVariableFont(vf, {"wght": d["gewicht"]})
            st = fonts[(art, d["stil"])]
            if inst.getGlyphOrder() != st.getGlyphOrder():
                fehler.append("%s: Glyphenfolge weicht ab" % d["datei"])
                continue
            ab = [g for g in st.getGlyphOrder() if abs(inst["hmtx"][g][0] - st["hmtx"][g][0]) > 1]
            if ab:
                fehler.append("%s: Dickten weichen ab bei %s" % (d["datei"], ", ".join(ab[:8])))
            if inst.getBestCmap() != st.getBestCmap():
                fehler.append("%s: Zeichenzuordnung weicht ab" % d["datei"])
    bericht.punkt("Variable Fonts ergeben an allen benannten Instanzen dieselben Dickten und Zuordnungen wie die statischen Schnitte",
                  not fehler, fehler)

    # 6c2. Monospace: eine Dickte für alles, Kennzeichen gesetzt – in TTF, variablem Font, OTF
    #      und Standard-Datei. (fontbakery prüft dasselbe mit opentype/monospace, stürzt bei OTF
    #      aber ab, weil es die Tabelle glyf liest; für die OTF gilt deshalb allein diese Prüfung.)
    fehler = []
    from mono import formen as monoformen
    zelle = int(monoformen.DICKTE)
    kandidaten = [("mono %s" % stil, f) for (art, stil), f in fonts.items() if art == "mono"]
    for d in schn["mono"]:
        po = os.path.join(WURZEL, "fonts", "otf", d["datei"] + ".otf")
        if os.path.exists(po):
            kandidaten.append(("mono %s OTF" % d["stil"], TTFont(po)))
    ps = os.path.join(WURZEL, "fonts", "standard", "".join(c for c in namen.dateistamm(config, "mono") if c.isalnum()) + ".ttf")
    if os.path.exists(ps):
        kandidaten.append(("mono Standard-Datei", TTFont(ps)))
    for wer, f in kandidaten:
        breiten = set(b for b, _ in f["hmtx"].metrics.values())
        if not breiten <= {0, zelle}:
            fehler.append("%s: Dickten %s" % (wer, sorted(breiten)))
        nullbreit = [g for g in f.getGlyphOrder() if f["hmtx"][g][0] == 0]
        erlaubt = set(n for n in nullbreit if n == "uni200B" or "comb" in n or n.startswith(("uni03", "caron")))
        if set(nullbreit) - erlaubt:
            fehler.append("%s: Dickte null bei %s" % (wer, ", ".join(sorted(set(nullbreit) - erlaubt)[:8])))
        if not f["post"].isFixedPitch:
            fehler.append("%s: post.isFixedPitch nicht gesetzt" % wer)
        if "CFF " in f and not getattr(f["CFF "].cff.topDictIndex[0], "isFixedPitch", 0):
            fehler.append("%s: isFixedPitch fehlt in den CFF-Daten" % wer)
        if f["OS/2"].panose.bFamilyType != 2 or f["OS/2"].panose.bProportion != 9:
            fehler.append("%s: Panose %d/%d statt 2/9" % (wer, f["OS/2"].panose.bFamilyType, f["OS/2"].panose.bProportion))
        if f["hhea"].advanceWidthMax != zelle:
            fehler.append("%s: größte Dickte %d" % (wer, f["hhea"].advanceWidthMax))
        if f["OS/2"].xAvgCharWidth != zelle:
            fehler.append("%s: mittlere Dickte %d" % (wer, f["OS/2"].xAvgCharWidth))
    for (art, stil), f in fonts.items():
        if art != "mono" and f["post"].isFixedPitch:
            fehler.append("%s %s: fälschlich als dicktengleich gekennzeichnet" % (art, stil))
    bericht.punkt("Monospace: jede Glyphe %d breit (kombinierende Akzente und U+200B: 0), als dicktengleich gekennzeichnet "
                  "– %d Dateien: TTF, variabel, OTF, Standard-Datei" % (zelle, len(kandidaten)), not fehler, fehler)

    # 6d. Webfonts: jede WOFF2-Datei lässt sich lesen und entspricht ihrer TTF
    fehler = []
    web = os.path.join(WURZEL, "fonts", "webfonts")
    for (art, stil), f in fonts.items():
        name = os.path.splitext(os.path.basename(f.reader.file.name))[0]
        pw = os.path.join(web, name + ".woff2")
        if not os.path.exists(pw):
            fehler.append("%s.woff2 fehlt" % name)
            continue
        w = TTFont(pw)
        if w.getBestCmap() != f.getBestCmap() or w.getGlyphOrder() != f.getGlyphOrder():
            fehler.append("%s.woff2 weicht von der TTF ab" % name)
    bericht.punkt("Webfonts: zu jeder TTF gibt es eine lesbare WOFF2 mit gleichem Inhalt", not fehler, fehler)

    # 6e. OTF: zu jedem statischen Schnitt eine OTF mit demselben Inhalt wie die TTF
    fehler = []
    otf = os.path.join(WURZEL, "fonts", "otf")
    merkmale = lambda f, t: sorted(set(r.FeatureTag for r in f[t].table.FeatureList.FeatureRecord)) if t in f else []
    for art in ARTEN:
        for d in schn[art]:
            t = fonts[(art, d["stil"])]
            po = os.path.join(otf, d["datei"] + ".otf")
            if not os.path.exists(po):
                fehler.append("%s.otf fehlt" % d["datei"])
                continue
            o = TTFont(po)
            if "CFF " not in o:
                fehler.append("%s.otf: keine CFF-Umrisse" % d["datei"])
                continue
            flach = TTFont(po)
            flach["CFF "].cff.desubroutinize()               # Hints können in Unterprogrammen stehen
            cs = flach["CFF "].cff.topDictIndex[0].CharStrings
            ohne = []
            for g in ("H", "n", "o", "zero"):
                c = cs[g]
                c.decompile()
                if not any(isinstance(x, str) and ("stem" in x) for x in c.program):
                    ohne.append(g)
            if ohne:
                fehler.append("%s.otf: keine Stamm-Hints in %s" % (d["datei"], ", ".join(ohne)))
            if o.getBestCmap() != t.getBestCmap() or o.getGlyphOrder() != t.getGlyphOrder():
                fehler.append("%s.otf: Zeichenzuordnung weicht von der TTF ab" % d["datei"])
                continue
            ab = [g for g in t.getGlyphOrder() if o["hmtx"][g][0] != t["hmtx"][g][0]]
            if ab:
                fehler.append("%s.otf: Dickten weichen ab bei %s" % (d["datei"], ", ".join(ab[:8])))
            for nid in (0, 1, 2, 4, 5, 6, 13, 14, 16, 17):
                if o["name"].getDebugName(nid) != t["name"].getDebugName(nid):
                    fehler.append("%s.otf: Name %d weicht ab" % (d["datei"], nid))
            if merkmale(o, "GSUB") != merkmale(t, "GSUB") or merkmale(o, "GPOS") != merkmale(t, "GPOS"):
                fehler.append("%s.otf: Features weichen ab" % d["datei"])
            for feld in ("usWeightClass", "fsSelection", "sTypoAscender", "sTypoDescender", "usWinAscent", "usWinDescent"):
                if getattr(o["OS/2"], feld) != getattr(t["OS/2"], feld):
                    fehler.append("%s.otf: OS/2 %s weicht ab" % (d["datei"], feld))
            # Umrisse: gleiche Ausdehnung wie in der TTF (dort sind die Kurven quadratisch angenähert)
            go, gt = o.getGlyphSet(), t.getGlyphSet()
            for g in t.getGlyphOrder():
                bo, bt = BoundsPen(go), BoundsPen(gt)
                go[g].draw(bo); gt[g].draw(bt)
                if (bo.bounds is None) != (bt.bounds is None) or (bo.bounds and max(abs(a - b) for a, b in zip(bo.bounds, bt.bounds)) > 3):
                    fehler.append("%s.otf: Umriss von %s weicht von der TTF ab" % (d["datei"], g))
                    break
    bericht.punkt("OTF: zu jeder statischen TTF gibt es eine gehintete OTF mit gleichen Zeichen, Dickten, Namen, Features und Umrissen",
                  not fehler, fehler)

    # 6e2. Standard-Dateien: je Familie der voreingestellte Schnitt als Datei ohne Stilnamen
    fehler = []
    for art, stil in sorted(getattr(config, "STANDARD_SCHNITT", {}).items()):
        stamm = "".join(c for c in namen.dateistamm(config, art) if c.isalnum())
        ps = os.path.join(WURZEL, "fonts", "standard", stamm + ".ttf")
        if not os.path.exists(ps):
            fehler.append("%s.ttf fehlt" % stamm)
            continue
        s_, q = TTFont(ps), fonts[(art, stil)]
        n = s_["name"]
        if (n.getDebugName(1), n.getDebugName(2), n.getDebugName(4), n.getDebugName(6)) != (anzeigename(art), "Regular", anzeigename(art), stamm):
            fehler.append("%s.ttf: Namen %s" % (stamm, [n.getDebugName(i) for i in (1, 2, 4, 6)]))
        if n.getDebugName(16) or n.getDebugName(17):
            fehler.append("%s.ttf: trägt noch einen Stilnamen" % stamm)
        if s_.getGlyphOrder() != q.getGlyphOrder() or s_["hmtx"].metrics != q["hmtx"].metrics:
            fehler.append("%s.ttf: Glyphen oder Dickten weichen von %s ab" % (stamm, stil))
        elif any(s_["glyf"][g] != q["glyf"][g] for g in q.getGlyphOrder()):
            fehler.append("%s.ttf: Umrisse weichen von %s ab" % (stamm, stil))
        if s_["OS/2"].fsSelection & 0x21 or not s_["OS/2"].fsSelection & 0x40:
            fehler.append("%s.ttf: Stil-Bits" % stamm)
    bericht.punkt("Standard-Dateien: %s" % ", ".join(
        "%s in %s" % (anzeigename(a), st_) for a, st_ in sorted(getattr(config, "STANDARD_SCHNITT", {}).items())), not fehler, fehler)

    # 6f. Dateigrößen: jede Font-Datei bleibt weit unter 64 MB
    fehler = []
    groessen = []
    for unter in ("ttf", "otf", "variable", "webfonts", "standard"):
        ordner = os.path.join(WURZEL, "fonts", unter)
        for datei in sorted(os.listdir(ordner)) if os.path.isdir(ordner) else []:
            n = os.path.getsize(os.path.join(ordner, datei))
            groessen.append((n, "fonts/%s/%s" % (unter, datei)))
            if n >= 64 * 1024 * 1024:
                fehler.append("%s ist %d MB groß" % (datei, n // (1024 * 1024)))
    bericht.groessen = sorted(groessen, reverse=True)
    gr = bericht.groessen[0] if groessen else (0, "–")
    bericht.punkt("Dateigrößen: alle %d Font-Dateien unter 64 MB (größte: %s mit %d KB)"
                  % (len(groessen), gr[1], round(gr[0] / 1024.0)), not fehler and bool(groessen), fehler)

    # 7. Unterscheidungspaare
    fehler = []
    tabelle = []
    for (art, stil), f in fonts.items():
        if stil == "variabel":
            continue
        cmap, gs = f.getBestCmap(), f.getGlyphSet()
        zeile = []
        for a, b in PAARE:
            u, form, seiten, hoehe = unterschied(gs, cmap[ord(a)], cmap[ord(b)])
            zeile.append(u)
            if u < 0.12:
                fehler.append("%s %s: %s und %s sind sich zu ähnlich (%.2f)" % (art, stil, a, b, u))
        tabelle.append((anzeigename(art), stil, zeile))
    bericht.unterschiede = tabelle
    bericht.punkt("Unterscheidungspaare eindeutig (Maß ≥ 0,12 in jedem Schnitt)", not fehler, fehler)

    # 8. Keine fremden Schriftdateien, kein OFL-Text
    fehler = []
    erlaubt = os.path.join(WURZEL, "fonts") + os.sep
    marker = ["SIL OPEN " + "FONT LICENSE", "Reserved " + "Font Name", "SIL Open " + "Font License"]
    for wurzel, ordner, dateien in os.walk(WURZEL):
        # dist/ enthält die gepackten Pakete und Kopien der eigenen Standard-Dateien (nicht im Repo)
        ordner[:] = [o for o in ordner if o not in (".git", ".venv", "build", "dist", "__pycache__", "node_modules")]
        for datei in dateien:
            pfad = os.path.join(wurzel, datei)
            end = os.path.splitext(datei)[1].lower()
            if end in (".ttf", ".otf", ".woff", ".woff2", ".ttc", ".pfb", ".glyphs", ".sfd", ".vfb") and not pfad.startswith(erlaubt):
                fehler.append("fremde Schriftdatei: %s" % os.path.relpath(pfad, WURZEL))
            if end in (".md", ".txt", ".py", ".css", ".html", ".fea", ".yml", ".yaml", ".conf", ".sh", ".prop", ""):
                try:
                    with open(pfad, encoding="utf-8", errors="ignore") as fh:
                        text = fh.read()
                except OSError:
                    continue
                for m in marker:
                    if m in text and os.path.relpath(pfad, WURZEL) != os.path.join("docs", "HERKUNFT.md"):
                        fehler.append("OFL-Text in %s" % os.path.relpath(pfad, WURZEL))
    for (art, stil), f in fonts.items():
        for n_ in f["name"].names:
            t = n_.toUnicode()
            if "OFL" in t or "Open Font License" in t or "Reserved" in t:
                fehler.append("%s %s: OFL-Hinweis im Font" % (art, stil))
    bericht.punkt("Keine fremde Schriftdatei und kein OFL-Text im Repo oder in den Fonts", not fehler, fehler)
    return fonts, schn


# ------------------------------------------------------------------ docs/ZEICHEN.md
def zeichen_md(fonts, schn):
    kursivbau = {k: importlib.import_module(k + ".bau") for k in namen.KURSIV_VON}
    wege = {k: b.wege() for k, b in kursivbau.items()}
    z = []
    z.append("# Zeichentabelle")
    z.append("")
    z.append("Automatisch erzeugt von `scripts/check.py` aus den fertigen Dateien in `fonts/ttf` und `fonts/variable`. Die OTF in `fonts/otf` haben denselben Zeichensatz wie die TTF.")
    z.append("")
    z.append("## Übersicht")
    z.append("")
    z.append("| Datei | Codepunkte | Glyphen | Skelett geneigt | Umriss geneigt | Komponenten |")
    z.append("|---|---:|---:|---:|---:|---:|")
    geschert = {k: set(n for n, g in b._paar(400)[0].items() if g.konturen and not wege[k].get(n)) for k, b in kursivbau.items()}
    for art in ARTEN:
        eintraege = [(d["datei"], fonts[(art, d["stil"])]) for d in schn[art]] + [(VF_DATEI[art], fonts[(art, "variabel")])]
        for datei, f in eintraege:
            cmap = f.getBestCmap()
            folge = [g for g in f.getGlyphOrder()]
            if namen.ist_kursiv(art):
                ske = sum(1 for g in folge if wege[art].get(g))
                umr = sum(1 for g in folge if g in geschert[art])
                z.append("| `%s.ttf` | %d | %d | %d | %d | %d |" % (datei, len(cmap), len(folge), ske, umr, len(folge) - ske - umr))
            else:
                z.append("| `%s.ttf` | %d | %d | – | – | – |" % (datei, len(cmap), len(folge)))
    z.append("")
    z.append("Jede Kursive ist ihre aufrechte Schrift eins zu eins, nur geneigt; jede Glyphe hat dieselbe Dickte. „Skelett geneigt“: "
             "Die Mittellinie der Striche wird geneigt, dann zieht der Stift aus. „Umriss geneigt“: Der fertige Umriss der "
             "aufrechten Schrift wird geneigt. „Komponenten“: zusammengesetzt aus anderen Glyphen oder leer.")
    for k, a in sorted(namen.KURSIV_VON.items(), key=lambda x: ARTEN.index(x[0])):
        z.append("")
        z.append("Umriss geneigt in %s: %s." % (anzeigename(k), ", ".join("`%s`" % n for n in sorted(geschert[k]))))
    z.append("")
    z.append("## Codepunkte je Familie und Schnitt")
    z.append("")
    z.append("Spalten: P = %s, S = %s, C = %s, M = %s, R = %s, RI = %s; dahinter das Gewicht. `x` = vorhanden, `–` = fehlt."
             % (config.DISPLAY_NAME, config.TEXT_NAME, config.CURSIVE_NAME, config.MONO_NAME, config.SERIF_NAME, config.SERIF_KURSIV_NAME))
    z.append("")
    spalten = []
    for art, kz in (("display", "P"), ("text", "S"), ("cursive", "C"), ("mono", "M"), ("serif", "R"), ("serifcursive", "RI")):
        for d in schn[art]:
            spalten.append((art, d["stil"], "%s%d" % (kz, d["gewicht"])))
    z.append("| Codepunkt | Zeichen | Glyphe | " + " | ".join(s[2] for s in spalten) + " |")
    z.append("|---|---|---|" + "---|" * len(spalten))
    alle = set()
    for f in fonts.values():
        alle |= set(f.getBestCmap())
    zusatz = sorted(alle - set(zeichensatz.ALLE))
    for gname, codes in zeichensatz.GRUPPEN + ([("Zusätzlich kodiert", zusatz)] if zusatz else []):
        z.append("| **%s** | | |%s" % (gname, " |" * len(spalten)))
        for cp in codes:
            zellen = []
            name = "–"
            for art, stil, _ in spalten:
                cmap = fonts[(art, stil)].getBestCmap()
                if cp in cmap:
                    name = cmap[cp]
                    zellen.append("x")
                else:
                    zellen.append("–")
            ch = chr(cp)
            if cp in zeichensatz.LEERZEICHEN:
                ch = "(leer)"
            elif 0x300 <= cp < 0x370:
                ch = "◌" + ch
            elif ch in "|`*_\\":
                ch = "\\" + ch
            z.append("| U+%04X | %s | `%s` | %s |" % (cp, ch, name, " | ".join(zellen)))
    z.append("")
    z.append("## Nicht kodierte Glyphen")
    z.append("")
    z.append("Varianten, die über OpenType-Features erreichbar sind (aus dem Regular-Schnitt gelesen):")
    z.append("")
    for art in ARTEN:
        f = fonts[(art, "Regular")]
        kodiert = set(f.getBestCmap().values())
        rest = [g for g in f.getGlyphOrder() if g not in kodiert]
        z.append("- **%s** (%d): %s" % (anzeigename(art), len(rest), ", ".join("`%s`" % g for g in rest)))
    z.append("")
    with open(os.path.join(WURZEL, "docs", "ZEICHEN.md"), "w") as fh:
        fh.write("\n".join(z))


# ------------------------------------------------------------------ fontbakery
def fontbakery_gruppen():
    """Jede Gruppe ist für fontbakery eine Familie: statische und variable Fonts getrennt."""
    schn = schnitte()
    st = lambda art: [os.path.join(TTF, d["datei"] + ".ttf") for d in schn[art]]
    va = lambda art: [os.path.join(VAR, VF_DATEI[art] + ".ttf")]
    D, T, C, M = config.DISPLAY_NAME, config.TEXT_NAME, config.CURSIVE_NAME, config.MONO_NAME
    gruppen = [("%s, statisch" % D, st("display")), ("%s, variabel" % D, va("display"))]
    gruppen += [("%s mit %s, statisch" % (T, config.CURSIVE_STIL), sorted(st("text") + st("cursive")))]
    gruppen += [("%s mit %s, variabel" % (T, config.CURSIVE_STIL), va("text") + va("cursive"))]
    gruppen += [("%s, statisch" % M, st("mono")), ("%s, variabel" % M, va("mono"))]
    S = config.SERIF_NAME
    gruppen += [("%s mit %s, statisch" % (S, config.CURSIVE_STIL), sorted(st("serif") + st("serifcursive")))]
    gruppen += [("%s mit %s, variabel" % (S, config.CURSIVE_STIL), va("serif") + va("serifcursive"))]
    # OTF: dieselben statischen Schnitte mit CFF-Umrissen
    otf = lambda art: [os.path.join(WURZEL, "fonts", "otf", d["datei"] + ".otf") for d in schn[art]]
    gruppen.append(("%s, OTF" % D, otf("display")))
    gruppen.append(("%s mit %s, OTF" % (T, config.CURSIVE_STIL), sorted(otf("text") + otf("cursive"))))
    gruppen.append(("%s, OTF" % M, otf("mono")))
    gruppen.append(("%s mit %s, OTF" % (S, config.CURSIVE_STIL), sorted(otf("serif") + otf("serifcursive"))))
    return gruppen


def fontbakery():
    os.makedirs(os.path.dirname(FB_JSON), exist_ok=True)
    gesamt = []
    for i, (titel, dateien) in enumerate(fontbakery_gruppen()):
        ziel = FB_JSON[:-5] + "-%d.json" % i
        if os.path.exists(ziel):
            os.remove(ziel)
        # fontdata_namecheck fragt den Schriftnamen bei einem Online-Dienst ab: ausgeschlossen,
        # damit der Lauf nichts nach außen schickt und ohne Netz dasselbe Ergebnis liefert
        cmd = [sys.executable, "-m", "fontbakery", "check-universal", "--json", ziel, "-l", "WARN", "--no-progress", "-q",
               "-x", "fontdata_namecheck"]
        # opentype/monospace stürzt bei dicktengleichen OTF ab (liest die Tabelle glyf, die es in
        # CFF-Fonts nicht gibt). Für diese Gruppe ausgelassen; check.py prüft dasselbe selbst.
        if titel == "%s, OTF" % config.MONO_NAME:
            cmd += ["-x", "opentype/monospace"]
        cmd += dateien
        print("[check] fontbakery: %s (%d Dateien) …" % (titel, len(dateien)), flush=True)
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if os.path.exists(ziel):
            with open(ziel) as fh:
                gesamt.append(dict(gruppe=titel, daten=json.load(fh)))
    with open(FB_JSON, "w") as fh:
        json.dump(gesamt, fh)
    summe, funde = _fontbakery_verdichten(gesamt)
    with open(FB_ERGEBNIS, "w") as fh:
        json.dump(dict(zusammenfassung=summe, funde=funde), fh, ensure_ascii=False, indent=1, sort_keys=True)
        fh.write("\n")


def fontbakery_auswertung():
    """Liest das letzte fontbakery-Ergebnis. Liefert (Zusammenfassung, {Status: [(Prüfung, Datei, Meldung)]})."""
    if not os.path.exists(FB_ERGEBNIS):
        return None, {}
    with open(FB_ERGEBNIS) as fh:
        d = json.load(fh)
    return d["zusammenfassung"], d["funde"]


def _fontbakery_verdichten(gesamt):
    funde = {}
    summe = {}
    for teil in gesamt:
        for k, v in teil["daten"].get("result", {}).items():
            summe[k] = summe.get(k, 0) + v
        for abschnitt in teil["daten"].get("sections", []):
            for chk in abschnitt.get("checks", []):
                st = chk.get("result")
                if st not in ("FAIL", "ERROR", "WARN", "FATAL"):
                    continue
                key = chk.get("key")
                key = key[1] if isinstance(key, list) else str(key)
                key = key.replace("<FontBakeryCheck:", "").rstrip(">")
                datei = os.path.basename(chk.get("filename") or "") or "(Familie: %s)" % teil["gruppe"]
                texte = []
                for l in chk.get("logs", []):
                    if l.get("status") in ("FAIL", "ERROR", "WARN", "FATAL"):
                        m = l.get("message")
                        if isinstance(m, dict):
                            m = m.get("message", "")
                        texte.append(" ".join(str(m).split())[:260])
                m = texte[0] if texte else ""
                m = m.replace(WURZEL + os.sep, "")
                funde.setdefault(st, []).append((key, datei, m))
    for st in funde:
        funde[st].sort()
    return summe, funde


# ------------------------------------------------------------------ docs/PRUEFUNG.md
ERKLAERUNGEN_DATEI = os.path.join(WURZEL, "docs", "pruefung-erklaerungen.json")


def pruefung_md(bericht):
    z = []
    z.append("# Prüfung")
    z.append("")
    z.append("Automatisch erzeugt von `scripts/check.py`. Handgeschrieben sind nur die Erklärungen in "
             "`docs/pruefung-erklaerungen.json`, die hier eingefügt werden.")
    z.append("")
    z.append("## Eigene Prüfungen (check.py)")
    z.append("")
    z.append("| Ergebnis | Prüfung |")
    z.append("|---|---|")
    for titel, ok, zeilen in bericht.punkte:
        z.append("| %s | %s |" % ("ok" if ok else "**FAIL**", titel))
    for titel, ok, zeilen in bericht.punkte:
        if not ok:
            z.append("")
            z.append("### FAIL: %s" % titel)
            z.append("")
            for zl in zeilen[:60]:
                z.append("- %s" % zl)
    z.append("")
    z.append("### Unterscheidungspaare")
    z.append("")
    z.append("Maß für die Verschiedenheit zweier Zeichen: der größte Wert aus Formabweichung (Anteil unterschiedlicher "
             "Rasterpunkte der auf ihre Hülle normierten Formen), Abweichung des Seitenverhältnisses und Abweichung der Höhe. "
             "0 = gleich, 1 = völlig verschieden. Grenze: 0,12.")
    z.append("")
    z.append("| Schnitt | " + " | ".join("%s %s" % (a, b if b != "|" else "\\|") for a, b in PAARE) + " |")
    z.append("|---|" + "---:|" * len(PAARE))
    for fam, stil, zeile in getattr(bericht, "unterschiede", []):
        z.append("| %s %s | %s |" % (fam, stil, " | ".join(("%.2f" % v).replace(".", ",") for v in zeile)))
    z.append("")
    z.append("## Hinting")
    z.append("")
    hb = os.path.join(WURZEL, "build", "hinting.txt")
    if os.path.exists(hb):
        z.append("| Datei | Hinting |")
        z.append("|---|---|")
        with open(hb) as fh:
            for zl in fh:
                if "\t" in zl:
                    a, b = zl.rstrip("\n").split("\t")
                    z.append("| `%s` | %s |" % (a, b))
    else:
        z.append("Kein Hinting-Bericht vorhanden (build.py noch nicht gelaufen).")
    z.append("")
    z.append("TTF: ttfautohint (TrueType-Anweisungen). OTF: otfautohint aus dem AFDKO (Stamm-Hints je Glyphe, dazu "
             "Ausrichtungszonen und Standardstämme im Font). Beide rechnen nur aus den eigenen Umrissen.")
    z.append("")
    z.append("## Dateigrößen")
    z.append("")
    z.append("| Ordner | Dateien | zusammen | größte Datei |")
    z.append("|---|---:|---:|---|")
    kb = lambda n: ("%d KB" % round(n / 1024.0))
    for unter in ("ttf", "otf", "variable", "webfonts", "standard"):
        teil = [(n, p) for n, p in getattr(bericht, "groessen", []) if p.startswith("fonts/%s/" % unter)]
        if teil:
            z.append("| `fonts/%s` | %d | %s | `%s` (%s) |" % (unter, len(teil), kb(sum(n for n, _ in teil)),
                                                             os.path.basename(teil[0][1]), kb(teil[0][0])))
    z.append("")
    z.append("Die Grenze von 64 MB je Datei wird in keinem Format auch nur annähernd erreicht. Platz gespart wird nur "
             "ohne Verlust an Form: TTF mit Komponenten für Akzentbuchstaben, OTF mit Unterprogrammen (cffsubr), WOFF2 mit Brotli.")
    z.append("")
    z.append("## fontbakery (Profil universal)")
    z.append("")
    z.append("Ohne die Prüfung `fontdata_namecheck`: Sie fragt den Schriftnamen bei einem Online-Dienst ab. "
             "Bei den OTF von %s ohne `opentype/monospace`: Diese Prüfung von fontbakery stürzt bei dicktengleichen OTF ab, "
             "weil sie die Tabelle `glyf` liest, die es in OTF mit CFF-Umrissen nicht gibt. Was sie prüfen würde "
             "(eine Dickte für alle Zeichen, Kennzeichen als dicktengleich), prüft `scripts/check.py` für TTF und OTF selbst."
             % config.MONO_NAME)
    z.append("")
    erkl = {}
    if os.path.exists(ERKLAERUNGEN_DATEI):
        with open(ERKLAERUNGEN_DATEI) as fh:
            erkl = json.load(fh)
    summe, funde = fontbakery_auswertung()
    if summe is None:
        z.append("Noch nicht gelaufen. Aufruf: `python3 scripts/check.py --fontbakery`.")
    else:
        z.append("Zusammenfassung: " + ", ".join("%s %s" % (v, k) for k, v in sorted(summe.items())) + ".")
        z.append("")
        for st in ("FATAL", "ERROR", "FAIL", "WARN"):
            eintraege = funde.get(st, [])
            if not eintraege:
                z.append("Kein %s." % st)
                z.append("")
                continue
            z.append("### %s" % st)
            z.append("")
            nach = {}
            for chk, datei, meldung in eintraege:
                nach.setdefault(chk, []).append((datei, meldung))
            for chk, liste in sorted(nach.items()):
                dateien = sorted(set(d for d, _ in liste))
                z.append("- **%s** – %d Datei(en): %s" % (chk, len(dateien), ", ".join("`%s`" % d for d in dateien[:4])
                                                             + (" …" if len(dateien) > 4 else "")))
                z.append("  - Meldung: %s" % liste[0][1])
                if chk in erkl:
                    z.append("  - Erklärung: %s" % erkl[chk])
                elif st != "WARN":
                    z.append("  - Erklärung: **fehlt**")
            z.append("")
    z.append("## Ungeprüft")
    z.append("")
    unp = os.path.join(WURZEL, "docs", "ungeprueft.md")
    if os.path.exists(unp):
        with open(unp) as fh:
            z.append(fh.read().strip())
    z.append("")
    with open(os.path.join(WURZEL, "docs", "PRUEFUNG.md"), "w") as fh:
        fh.write("\n".join(z))


def main(args):
    os.makedirs(os.path.join(WURZEL, "docs"), exist_ok=True)
    bericht = Bericht()
    fonts, schn = pruefe(bericht)
    zeichen_md(fonts, schn)
    if "--fontbakery" in args:
        fontbakery()
    pruefung_md(bericht)
    print("[check] %s – docs/ZEICHEN.md und docs/PRUEFUNG.md geschrieben" % ("alles ok" if bericht.ok else "FEHLER"))
    return bericht.ok


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1:]) else 1)
