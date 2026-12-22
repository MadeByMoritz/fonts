#!/usr/bin/env python3
# Author: Moritz
# Prüfblatt: zeichnet Zeichen direkt aus den Rezepten als SVG (und PNG). Es werden nur eigene
# Umrisse gezeichnet; Beschriftungen sind Moritz-Beat-Ziffern aus demselben Baukasten.
#   python3 scripts/blatt.py zeichen kyrillisch           alle Zeichen einer Datei
#   python3 scripts/blatt.py teile teile_1                Bauteile einer Datei
#   python3 scripts/blatt.py han 語漢字                    fertige Han-Zeichen
import os
import sys

WURZEL = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(WURZEL, "sources"))
AUS = os.path.join(WURZEL, "specimen", "pruefblaetter")

from baukasten.glyphe import Glyphe, svg_pfad          # noqa: E402
from groove import dsl, buchstaben                      # noqa: E402
from text import formen                                 # noqa: E402

_ziff = {}


def beschriftung(text, x, y, gr):
    P = formen.Param(400)
    N = dict(zip("0123456789", "zero one two three four five six seven eight nine".split()))
    out = ""
    for c in text:
        n = N.get(c, c)
        if n not in _ziff:
            _ziff[n] = formen.R[n](P) if n in formen.R else None
        g = _ziff[n]
        if g is None:
            x += gr * 0.4
            continue
        out += svg_pfad(g.konturen, x, y, gr / 1000.0)
        x += g.breite * gr / 1000.0
    return out


def blatt(eintraege, ziel, spalten=12, zelle=110, gewichte=(400,), oben=950, unten=-250):
    """eintraege: Liste (Beschriftung, Funktion(P) -> Glyphe)."""
    n = len(eintraege)
    zeilen = -(-n // spalten)
    gw = len(gewichte)
    hz = zelle * gw + 16
    B, H = spalten * zelle, zeilen * hz
    s = zelle / 1320.0
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">' % (B, H, B, H),
         '<rect width="100%" height="100%" fill="#fff"/>']
    raster, form, text = [], [], []
    for i, (lab, fn) in enumerate(eintraege):
        x, y = (i % spalten) * zelle, (i // spalten) * hz
        text.append(beschriftung(lab, x + 4, y + 11, 11))
        for j, w in enumerate(gewichte):
            g = fn(formen.Param(w))
            yb = y + 16 + j * zelle + oben * s
            dx = x + (zelle - g.breite * s) / 2
            raster.append("M%.1f %.1fH%.1f" % (x + 3, yb, x + zelle - 3))
            form.append(svg_pfad(g.konturen, dx, yb, s))
        raster.append("M%.1f %.1fV%.1f" % (x + zelle, y, y + hz))
    o.append('<path d="%s" stroke="#9cf" stroke-width="0.6" fill="none"/>' % "".join(raster))
    o.append('<path d="%s" fill="#c33"/>' % "".join(text))
    o.extend('<path d="%s" fill="#111"/>' % f for f in form)
    o.append("</svg>")
    os.makedirs(os.path.dirname(ziel), exist_ok=True)
    with open(ziel, "w") as f:
        f.write("\n".join(o))
    return ziel


def png(svg):
    import resvg_py
    z = svg[:-4] + ".png"
    with open(z, "wb") as f:
        f.write(bytes(resvg_py.svg_to_bytes(svg_path=svg, skip_system_fonts=True)))
    return z


def main(a):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("art", choices=["zeichen", "teile", "han"])
    ap.add_argument("was")
    ap.add_argument("--fett", action="store_true", help="zusätzlich Bold")
    ap.add_argument("--spalten", type=int, default=12)
    ap.add_argument("--zelle", type=int, default=110)
    ap.add_argument("--von", type=int, default=0)
    ap.add_argument("--anzahl", type=int, default=10000)
    ap.add_argument("--png", action="store_true")
    o = ap.parse_args(a)
    gew = (400, 700) if o.fett else (400,)
    ein, fehler = [], []

    def dazu(lab, fn):
        try:
            for w in (200, 400, 700):
                fn(formen.Param(w))
            a, b = fn(formen.Param(200)).struktur(), fn(formen.Param(700)).struktur()
            if a != b:
                raise ValueError("Master nicht punktgleich")
            ein.append((lab, fn))
        except Exception as e:
            fehler.append("%s: %s: %s" % (lab, type(e).__name__, e))
    if o.art == "zeichen":
        s = buchstaben.module([o.was])[0]
        for k in list(s.Z)[o.von:o.von + o.anzahl]:
            dazu(k.replace("U+", ""), lambda P, k=k: s.glyphe(P, k))
    else:
        from groove.han import satz
        S = satz.Satz()
        fehler += S.fehler
        if o.art == "teile":
            import importlib
            m = importlib.import_module("groove.han." + o.was)
            for k in list(m.T)[o.von:o.von + o.anzahl]:
                if o.was == "teile_kana":
                    k += ":K"
                if k in S.teile:
                    S.plaene.pop(k[0], None)
                    dazu("%04X" % ord(k[0]), lambda P, k=k: S.glyphe(P, k))
        else:
            for k in o.was[o.von:o.von + o.anzahl]:
                dazu("%04X" % ord(k), lambda P, k=k: S.glyphe(P, k))
    name = o.was if o.art != "han" else "han"
    ziel = os.path.join(AUS, name + ("-%d" % o.von if o.von else "") + ".svg")
    blatt(ein, ziel, o.spalten, o.zelle, gew)
    print("%d Zeichen gezeichnet -> %s" % (len(ein), ziel))
    if o.png:
        print(png(ziel))
    for f in fehler:
        print("FEHLER", f)
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
