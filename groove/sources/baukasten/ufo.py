# Author: Moritz
# Ausgabe: schreibt die Glyphen eines Masters als UFO und die .designspace-Datei
# einer Familie. Benutzt ufoLib2 und fontTools (Werkzeuge, keine Schriftdaten).
import os
import shutil

import ufoLib2
from fontTools.designspaceLib import (DesignSpaceDocument, AxisDescriptor, SourceDescriptor,
                                      InstanceDescriptor, AxisLabelDescriptor)

from . import zeichensatz

# Vertikale Metriken, in allen Schriften identisch
UPM = 1000
ZEILE_OBEN = 950
ZEILE_UNTEN = -250


def _rund(p):
    return (int(round(p[0])), int(round(p[1])))


def zeichne(glyph, konturen):
    pen = glyph.getPen()
    for k in konturen:
        segs = list(k["seg"])
        st = k["start"]
        if segs and segs[-1][0] == "L":
            e = segs[-1][1]
            if abs(e[0] - st[0]) < 1e-6 and abs(e[1] - st[1]) < 1e-6:
                segs = segs[:-1]
        pen.moveTo(_rund(st))
        for s in segs:
            if s[0] == "L":
                pen.lineTo(_rund(s[1]))
            else:
                pen.curveTo(_rund(s[1]), _rund(s[2]), _rund(s[3]))
        pen.closePath()


def schreibe_ufo(pfad, gl, reihenfolge, info, kerning=None, gruppen=None, features="", kategorien=None):
    font = ufoLib2.Font()
    for k, v in info.items():
        setattr(font.info, k, v)
    for name in reihenfolge:
        g = gl[name]
        ug = font.newGlyph(name)
        ug.width = int(round(g.breite))
        cp = zeichensatz.CODE.get(name)
        codes = getattr(g, "codes", None)
        if codes:
            ug.unicodes = list(codes)
        elif cp is not None:
            ug.unicodes = [cp]
        zeichne(ug, g.konturen)
        if g.komp:
            pen = ug.getPen()
            for n, dx, dy in g.komp:
                pen.addComponent(n, (1, 0, 0, 1, int(round(dx)), int(round(dy))))
        for an, (x, y) in sorted(g.anker.items()):
            ug.appendAnchor({"name": an, "x": int(round(x)), "y": int(round(y))})
    font.lib["public.glyphOrder"] = list(reihenfolge)
    if kategorien:
        font.lib["public.openTypeCategories"] = dict(kategorien)
    if kerning:
        font.kerning.update(kerning)
    if gruppen:
        font.groups.update(gruppen)
    font.features.text = features
    if os.path.exists(pfad):
        shutil.rmtree(pfad)
    font.save(pfad, overwrite=True)


def grundinfo(cfg, familie, stil, gewicht, P, kursivwinkel=0.0, dicktengleich=False, version=None):
    version = version or cfg.VERSION
    major, minor = version.split(".")
    info = dict(
        familyName=familie, styleName=stil,
        unitsPerEm=UPM, ascender=int(P.asc), descender=int(P.desc),
        capHeight=int(P.cap), xHeight=int(P.xh), italicAngle=kursivwinkel,
        versionMajor=int(major), versionMinor=int(minor),
        copyright=cfg.COPYRIGHT,
        openTypeNameDesigner=cfg.DESIGNER,
        openTypeNameManufacturer=cfg.DESIGNER,
        openTypeNameLicense=cfg.LICENSE_NAME,
        openTypeNameVersion="Version %s" % version,
        openTypeHeadCreated="2026/12/13 00:00:00",
        openTypeOS2VendorID=cfg.VENDOR_ID,
        openTypeOS2Type=[],
        openTypeOS2WeightClass=int(gewicht),
        openTypeOS2WidthClass=5,
        openTypeOS2Selection=[7],
        openTypeHheaAscender=ZEILE_OBEN, openTypeHheaDescender=ZEILE_UNTEN, openTypeHheaLineGap=0,
        openTypeOS2TypoAscender=ZEILE_OBEN, openTypeOS2TypoDescender=ZEILE_UNTEN, openTypeOS2TypoLineGap=0,
        openTypeOS2WinAscent=ZEILE_OBEN, openTypeOS2WinDescent=-ZEILE_UNTEN,
        # Unterstreichung und Durchstreichung in allen Schnitten gleich (mischbar in einer Zeile)
        postscriptUnderlinePosition=-110, postscriptUnderlineThickness=64,
        openTypeOS2StrikeoutPosition=290, openTypeOS2StrikeoutSize=64,
    )
    # Ausrichtungszonen und Standardstämme für die OTF (CFF): Grundlinie, x-Höhe, Versalhöhe,
    # Oberlänge jeweils mit dem Überhang der Rundungen; darunter die Unterlänge
    ueber = max(int(round(getattr(P, "os", 0.0))), 8)
    info["postscriptBlueValues"] = [-ueber, 0, int(P.xh), int(P.xh) + ueber, int(P.cap), int(P.cap) + ueber,
                                    int(P.asc), int(P.asc) + ueber]
    info["postscriptOtherBlues"] = [int(P.desc) - ueber, int(P.desc)]
    info["postscriptStemSnapH"] = [int(round(2 * P.hy))]
    info["postscriptStemSnapV"] = [int(round(2 * P.hx))]
    if dicktengleich:
        # Kennzeichen für Programme, die nach dicktengleichen Schriften fragen (Terminal, Editor)
        info["postscriptIsFixedPitch"] = True
        info["openTypeOS2Panose"] = [2, 11, 0, 9, 0, 0, 0, 0, 0, 0]     # Verhältnis 9 = dicktengleich
    if cfg.LICENSE_URL:
        info["openTypeNameLicenseURL"] = cfg.LICENSE_URL
    if kursivwinkel:
        import math
        info["openTypeHheaCaretSlopeRise"] = 1000
        info["openTypeHheaCaretSlopeRun"] = int(round(1000 * math.tan(math.radians(-kursivwinkel))))
    return info


def schreibe_designspace(pfad, familie, achse, quellen, instanzen, standard):
    """quellen: Liste (Gewicht, UFO-Dateiname, Stilname).
    instanzen: Liste dict(name, gewicht, familie, stil, sm_familie, sm_stil, datei, ps)."""
    doc = DesignSpaceDocument()
    a = AxisDescriptor()
    a.name, a.tag = "Weight", "wght"
    a.minimum, a.maximum, a.default = achse[0], achse[1], standard
    a.axisLabels = [AxisLabelDescriptor(name=i["achsname"], userValue=i["gewicht"],
                                        elidable=(i["gewicht"] == 400), linkedUserValue=700 if i["gewicht"] == 400 else None)
                    for i in instanzen]
    doc.addAxis(a)
    for gew, datei, stil in quellen:
        s = SourceDescriptor()
        s.filename = datei
        s.name = "%s %s" % (familie, stil)
        s.familyName, s.styleName = familie, stil
        s.location = {"Weight": gew}
        if gew == standard:
            s.copyLib = s.copyInfo = s.copyGroups = s.copyFeatures = True
        doc.addSource(s)
    for i in instanzen:
        d = InstanceDescriptor()
        d.familyName, d.styleName = i["familie"], i["stil"]
        d.name = "%s %s" % (i["familie"], i["stil"])
        d.filename = "instances/%s.ufo" % i["datei"]      # wird nur beim Bau im Ordner build/ benutzt
        d.postScriptFontName = i["ps"]
        d.styleMapFamilyName, d.styleMapStyleName = i["sm_familie"], i["sm_stil"]
        d.location = {"Weight": i["gewicht"]}
        doc.addInstance(d)
    doc.write(pfad)
