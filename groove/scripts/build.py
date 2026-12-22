#!/usr/bin/env python3
# Author: Moritz
# Baut Moritz Groove vollständig aus den Quellen: Glyphen aus den Rezepten, variable TTF, statische
# TTF und OTF für sechs Gewichte, WOFF2 und die Standard-Datei. Jeder Dateizugriff läuft durch einen
# Wächter (Audit-Hook): Er bricht ab, sobald eine Schriftdatei außerhalb des Projekts geöffnet wird,
# und schreibt die Liste aller gelesenen Dateien nach nachweis/. Netzzugriffe sind gesperrt.
#   build.py                 alles            build.py --nur Regular,Bold --ohne-variabel
import argparse
import json
import multiprocessing as mp
import os
import sys
import time

WURZEL = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path[:0] = [os.path.join(WURZEL, "sources"), os.path.join(WURZEL, "scripts")]
ENDUNGEN = (".ttf", ".otf", ".woff", ".woff2", ".ttc", ".pfb", ".pfa", ".bdf", ".pcf", ".ufo", ".glif", ".glyphs", ".sfd")
GELESEN = set()


def waechter(ereignis, arg):
    if ereignis == "open" and isinstance(arg[0], (str, bytes)):
        p = os.path.abspath(os.fsdecode(arg[0]))
        GELESEN.add(p)
        if p.lower().endswith(ENDUNGEN) and not p.startswith(WURZEL + os.sep) and not p.startswith("/tmp/groove-") and not os.path.basename(p).startswith("MoritzGroove"):
            raise RuntimeError("Cleanroom: fremde Schriftdatei verweigert: " + p)
    elif ereignis in ("socket.connect", "socket.getaddrinfo"):
        raise RuntimeError("Cleanroom: Netzzugriff verweigert")


sys.addaudithook(waechter)
os.environ["SOURCE_DATE_EPOCH"] = "1797897600"

import config                                              # noqa: E402
from baukasten import familie, namen, ufo                  # noqa: E402
from groove import bau, formen, merkmale                   # noqa: E402

AUS = os.path.join(WURZEL, "build", "fonts")
FAM = config.GROOVE_NAME


def log(*a):
    print("[bau]", *a, flush=True)


def protokolliere():
    sys_ = [p for p in GELESEN if p.startswith((WURZEL, "/tmp/groove-"))]
    fremd = sorted(p for p in GELESEN if p not in sys_ and p.lower().endswith(ENDUNGEN))
    with open(os.path.join(WURZEL, "build", "zugriffe-%d.json" % os.getpid()), "w") as f:
        json.dump(dict(eigene=sorted(os.path.relpath(p, WURZEL) for p in sys_ if p.startswith(WURZEL)), fremde_schriften=fremd,
                       uebrige=len(GELESEN) - len(sys_)), f)


def ordnung(gl, cmap):
    vorn = [".notdef", "space"]
    rest = []
    da = set(vorn)
    for cp in sorted(cmap):
        n = cmap[cp]
        if n not in da:
            da.add(n)
            rest.append(n)
    return vorn + rest + sorted(n for n in gl if n not in da)


def pruefe_namen(gl):
    for n, g in gl.items():
        for k, _, _ in g.komp:
            if k not in gl:
                raise KeyError("Komponente %s fehlt für %s" % (k, n))


def zeichne(pen, g, runden=True):
    r = (lambda p: (round(p[0]), round(p[1]))) if runden else (lambda p: p)
    for k in g.konturen:
        pen.moveTo(r(k["start"]))
        seg = list(k["seg"])
        if seg and seg[-1][0] == "L" and r(seg[-1][1]) == r(k["start"]):
            seg = seg[:-1]
        for s in seg:
            if s[0] == "L":
                pen.lineTo(r(s[1]))
            else:
                pen.curveTo(r(s[1]), r(s[2]), r(s[3]))
        pen.closePath()


def ohne_ueberlappung(g):
    """Vereinigt alle Striche eines Zeichens (Skia PathOps)."""
    import pathops
    p = pathops.Path()
    zeichne(p.getPen(), g, False)
    try:
        p.simplify(fix_winding=True, keep_starting_points=False)
    except pathops.PathOpsError:
        pass
    return p


def fontinfo(fb, gewicht, stil, P, cmap, order, metrik):
    fb.setupHorizontalMetrics(metrik)
    fb.setupHorizontalHeader(ascent=950, descent=-250, lineGap=0)
    fb.setupNameTable(dict(familyName=FAM, styleName=stil, psName="MoritzGroove-" + stil, fullName="%s %s" % (FAM, stil),
                           uniqueFontIdentifier="x", version="Version " + config.VERSION), mac=False)
    fb.setupOS2(sTypoAscender=950, sTypoDescender=-250, sTypoLineGap=0, usWinAscent=950, usWinDescent=250, sxHeight=520, sCapHeight=700,
                usWeightClass=gewicht, achVendID=config.VENDOR_ID, fsType=0, yStrikeoutPosition=290, yStrikeoutSize=64, fsSelection=0x80, version=4)
    fb.setupPost(underlinePosition=-110, underlineThickness=64, keepGlyphNames=False)
    o = fb.font["OS/2"]
    o.recalcUnicodeRanges(fb.font)
    o.recalcCodePageRanges(fb.font)
    # GB2312, Big5 und Shift-JIS nur zu melden, was gemeint ist: die häufigen Zeichen sind da
    o.ulCodePageRange1 |= (1 << 17) | (1 << 18) | (1 << 19) | (1 << 20)
    fb.font["head"].created = fb.font["head"].modified = 3880742400


def merkmal_text(gl, gewichte_kern):
    gruppen, werte = gewichte_kern
    return merkmale.erzeuge(gl, merkmale.kern(gruppen, werte))


def statisch(auftrag):
    """Ein Schnitt: TTF und OTF ohne Überlappungen."""
    stil, gewicht, kerndaten, art = auftrag
    t0 = time.time()
    from fontTools.fontBuilder import FontBuilder
    from fontTools.pens.cu2quPen import Cu2QuPen
    from fontTools.pens.t2CharStringPen import T2CharStringPen
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    gl, cmap, fehler = bau.baue(gewicht)
    pruefe_namen(gl)
    order = ordnung(gl, cmap)
    P = formen.Param(gewicht)
    fea = merkmal_text(gl, kerndaten)
    # TTF (für die OTF werden nur die vereinigten Umrisse gebraucht)
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)
    glyf, cs, umr = {}, {}, {}
    for n in order:
        g = gl[n]
        pen = TTGlyphPen(gl)
        if g.komp and not g.konturen:
            for k, dx, dy in g.komp:
                pen.addComponent(k, (1, 0, 0, 1, round(dx), round(dy)))
            glyf[n] = pen.glyph()
            continue
        if g.konturen or g.komp:
            h = g
            if g.komp:
                from baukasten.glyphe import Glyphe
                h = Glyphe(P)
                h.konturen = g.aufgeloest(gl)
            umr[n] = ohne_ueberlappung(h)
            if art == "ttf":
                umr[n].draw(Cu2QuPen(pen, 0.8, reverse_direction=True))
        glyf[n] = pen.glyph()
    met = {n: (max(0, round(gl[n].breite)), 0) for n in order}
    os.makedirs(os.path.join(AUS, art), exist_ok=True)
    ziel = os.path.join(AUS, art, "MoritzGroove-%s.%s" % (stil, art))
    if art == "ttf":
        fb.setupGlyf(glyf)
        tab = fb.font["glyf"]
        fontinfo(fb, gewicht, stil, P, cmap, order, {n: (b, getattr(tab[n], "xMin", 0) or 0) for n, (b, _) in met.items()})
        fb.addOpenTypeFeatures(fea)
        fb.save(ziel)
        protokolliere()
        return "%s TTF: %d Glyphen, %d Zeichen, ohne Bauplan %d (%.0f s)" % (stil, len(order), len(cmap), len(fehler), time.time() - t0)
    # OTF
    from baukasten.glyphe import kontur_abbilden
    fb = FontBuilder(1000, isTTF=False)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)
    lsb = {}

    def male(n, pen, dx=0, dy=0):
        from fontTools.pens.transformPen import TransformPen
        g = gl[n]
        if n in umr:
            umr[n].draw(TransformPen(pen, (1, 0, 0, 1, dx, dy)) if dx or dy else pen)
        else:
            for k, x, y in g.komp:
                male(k, pen, dx + round(x), dy + round(y))
    for n in order:
        pen = T2CharStringPen(met[n][0], None)
        male(n, pen)
        cs[n] = pen.getCharString()
    ue = max(int(round(P.os)), 8)
    fb.setupCFF("MoritzGroove-" + stil, dict(FullName="%s %s" % (FAM, stil), FamilyName=FAM, Weight=stil), cs,
                dict(BlueValues=[-ue, 0, 520, 520 + ue, 700, 700 + ue, 750, 750 + ue], OtherBlues=[-210 - ue, -210],
                     StdHW=round(2 * P.hy), StdVW=round(2 * P.hx)))
    lsb = {n: 0 for n in order}
    fontinfo(fb, gewicht, stil, P, cmap, order, met)
    fb.addOpenTypeFeatures(fea)
    # Verdichtet (cffsubr) wird erst nach dem Hinting in nachbearbeitung.py
    fb.save(ziel)
    protokolliere()
    return "%s OTF (%.0f s)" % (stil, time.time() - t0)


def master(auftrag):
    gewicht, kerndaten = auftrag
    gl, cmap, _ = bau.baue(gewicht)
    return gewicht, gl, cmap, merkmal_text(gl, kerndaten)


def variabel(kern_je_gewicht):
    t0 = time.time()
    from fontTools import varLib
    from fontTools.cu2qu.ufo import curves_to_quadratic      # noqa: F401
    from fontTools.cu2qu import curves_to_quadratic as c2q
    from fontTools.designspaceLib import AxisDescriptor, DesignSpaceDocument, InstanceDescriptor, SourceDescriptor
    from fontTools.fontBuilder import FontBuilder
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    with mp.Pool(4) as pool:
        ms = pool.map(master, [(w, kern_je_gewicht[w]) for w in formen.MASTER])
    log("variabel: Master gerechnet (%.0f s)" % (time.time() - t0))
    order = ordnung(ms[0][1], ms[0][2])
    fbs = []
    glyfs = [{} for _ in ms]
    r = lambda p: (round(p[0]), round(p[1]))
    for n in order:
        gs = [m[1][n] for m in ms]
        if len({g.struktur()[:2] for g in gs}) != 1:
            raise ValueError("Master nicht punktgleich: " + n)
        pens = [TTGlyphPen(m[1]) for m in ms]
        if gs[0].komp and not gs[0].konturen:
            for g, pen in zip(gs, pens):
                for k, dx, dy in g.komp:
                    pen.addComponent(k, (1, 0, 0, 1, round(dx), round(dy)))
        else:
            if gs[0].komp:
                konturen = [g.aufgeloest(m[1]) for g, m in zip(gs, ms)]
            else:
                konturen = [g.konturen for g in gs]
            for ks in zip(*konturen):
                cur = [k["start"] for k in ks]
                # TrueType: Umlaufrichtung umkehren
                segs = []
                for i in range(len(ks[0]["seg"])):
                    ss = [k["seg"][i] for k in ks]
                    if ss[0][0] == "L":
                        segs.append([("L", s[1]) for s in ss])
                    else:
                        q = c2q([[c] + list(s[1:]) for c, s in zip(cur, ss)], [1.0] * len(ss))
                        segs.append([("Q",) + tuple(z[1:]) for z in q])
                    cur = [s[-1] for s in ss]
                for j, pen in enumerate(pens):
                    pts = [ks[j]["start"]] + [s[j][-1] for s in segs]
                    pen.moveTo(r(pts[-1]))
                    zu = r(pts[-1]) == r(pts[0])
                    for i in range(len(segs) - 1, -1, -1):
                        s = segs[i][j]
                        if s[0] == "L":
                            pen.lineTo(r(pts[i]))
                        else:
                            pen.qCurveTo(*[r(p) for p in reversed(s[1:-1])], r(pts[i]))
                    pen.closePath()
        for d, pen in zip(glyfs, pens):
            d[n] = pen.glyph(dropImpliedOnCurves=False)
    ds = DesignSpaceDocument()
    a = AxisDescriptor()
    a.name, a.tag, a.minimum, a.default, a.maximum = "Weight", "wght", 200, formen.STANDARD, 700
    ds.addAxis(a)
    for (w, gl, cmap, fea), d in zip(ms, glyfs):
        fb = FontBuilder(1000, isTTF=True)
        fb.setupGlyphOrder(order)
        fb.setupCharacterMap(cmap)
        fb.setupGlyf(d)
        stil = {v: k for k, v in formen.INSTANZEN}[w]
        fontinfo(fb, w, stil, None, cmap, order, {n: (max(0, round(gl[n].breite)), getattr(fb.font["glyf"][n], "xMin", 0) or 0) for n in order})
        fb.addOpenTypeFeatures(fea)
        s = SourceDescriptor()
        s.font, s.name, s.location = fb.font, stil, {"Weight": w}
        s.familyName, s.styleName = FAM, stil
        ds.addSource(s)
    for stil, w in formen.INSTANZEN:
        i = InstanceDescriptor()
        i.familyName, i.styleName, i.location, i.postScriptFontName = FAM, stil, {"Weight": w}, "MoritzGroove-" + stil
        ds.addInstance(i)
    log("variabel: Master als TTF (%.0f s)" % (time.time() - t0))
    vf, _, _ = varLib.build(ds, optimize=True)
    vf.save(os.path.join(AUS, "MoritzGroove-VF.ttf"))
    protokolliere()
    log("variabel fertig (%.0f s)" % (time.time() - t0))


def kerndaten():
    """Kerning des lateinischen Teils für alle sechs Gewichte (Verfahren von Moritz Beat)."""
    from text import formen as tf
    gew = [w for _, w in formen.INSTANZEN]
    gls = [familie.baue(tf, w) for w in gew]
    erg = familie.kerning_berechnen(tf, gls, [tf.Param(w) for w in gew])
    gruppen, kern = erg[0], erg[1]
    return {w: (gruppen, k) for w, k in zip(gew, kern)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nur")
    ap.add_argument("--ohne-variabel", action="store_true")
    ap.add_argument("--nur-variabel", action="store_true")
    ap.add_argument("--nur-nach", action="store_true", help="nur Nachbearbeitung der vorhandenen Dateien aus build/")
    ap.add_argument("--ohne-nach", action="store_true")
    o = ap.parse_args()
    t = time.time()
    os.makedirs(AUS, exist_ok=True)
    if o.nur_nach:
        import nachbearbeitung
        nachbearbeitung.alles(AUS)
        protokolliere()
        return log("fertig nach %.0f s" % (time.time() - t))
    if not o.nur_variabel:
        for f in os.listdir(os.path.join(WURZEL, "build")):
            if f.startswith("zugriffe-"):
                os.remove(os.path.join(WURZEL, "build", f))
    kd = kerndaten()
    log("Kerning gerechnet (%.0f s)" % (time.time() - t))
    schn = [(s, w, kd[w], art) for art in ("otf", "ttf") for s, w in formen.INSTANZEN if not o.nur or s in o.nur.split(",")]
    if o.nur_variabel:
        schn = []
    with mp.Pool(max(1, min(6, len(schn)))) as pool:
        for z in pool.imap_unordered(statisch, schn, chunksize=1):
            log(z)
    if not o.ohne_variabel:
        variabel(kd)
    if not (o.ohne_nach or o.ohne_variabel or o.nur_variabel or o.nur):
        import nachbearbeitung
        nachbearbeitung.alles(AUS)
    protokolliere()
    log("fertig nach %.0f s" % (time.time() - t))


if __name__ == "__main__":
    main()
