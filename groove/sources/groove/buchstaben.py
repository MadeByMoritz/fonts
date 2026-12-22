# Author: Moritz
# Buchstaben und Zeichen aller Schriftsysteme außer Han und Hangul: Entwurf (Zeichensprache) -> Glyphe.
# Entwurfsmaße sind Außenkanten im Regular: Grundlinie 0, x-Höhe 520, Versalhöhe 700, Oberlänge 750,
# Unterlänge -210; x läuft von 0 bis zur Zeichenbreite. Der Kern rückt die Mittellinien so weit nach
# innen, dass die Außenkanten in jedem Gewicht auf diesen Maßen liegen.
import importlib
import os
import pkgutil

from baukasten.geometrie import ellipse, vieleck, kontur_flach, kontur_flaeche, kontur_umkehren
from baukasten.glyphe import Glyphe
from . import dsl

OBEN = (520.0, 700.0, 750.0)
UNTEN = (0.0, -210.0)


def bedarf(striche, flaechen, achse, box, n=24):
    """Wie viele Striche liegen nebeneinander? achse 0: waagerecht gezählt, 1: senkrecht.
    Mittel der dichtesten Viertel aller Schnittlinien."""
    a, b = (1, 0) if achse == 0 else (0, 1)
    lo, hi = box[a], box[a + 2]
    if hi - lo < 1e-6:
        return 1.0
    zaehl = []
    fl = [dsl._flach(s) for s in striche]
    for i in range(n):
        v = lo + (hi - lo) * (i + 0.5) / n
        tr = []
        for p in fl:
            for q, r in zip(p, p[1:]):
                if (q[a] <= v) != (r[a] <= v):
                    if abs(r[a] - q[a]) < 0.35 * abs(r[b] - q[b]):
                        continue                      # läuft fast in Schnittrichtung
                    tr.append(q[b] + (r[b] - q[b]) * (v - q[a]) / (r[a] - q[a]))
        tr += [f[1 + b] for f in flaechen if f[0] == "P" and abs(f[1 + a] - v) < 0.06 * (hi - lo)]
        tr.sort()
        k, letzt = 0, None
        for x in tr:
            if letzt is None or x - letzt > 0.05 * max(box[b + 2] - box[b], 1e-6):
                k += 1
                letzt = x
        zaehl.append(k)
    zaehl.sort(reverse=True)
    m = max(1, n // 4)
    return max(1.0, sum(zaehl[:m]) / m)


def _rund(s, y):
    """Hat der Strich auf der Höhe y einen runden Scheitel?"""
    kn = s.knoten()
    n = len(s.seg)
    for i in range(n if s.zu else n - 1):
        a, b = s.seg[i], s.seg[(i + 1) % n]
        p = kn[i + 1]
        if abs(p[1] - y) < 1.5 and a[0] == "C" and b[0] == "C" \
                and abs(a[2][1] - p[1]) < 1 and abs(b[1][1] - p[1]) < 1:
            return True
    return False


def _seite(striche, flaechen, box, rechts):
    """Form der Seite: (Anteil gerader Stamm, rund?)."""
    x0, y0, x1, y1 = box
    kante = x1 if rechts else x0
    h = max(y1 - y0, 1.0)
    tol = max(12.0, 0.03 * (x1 - x0))
    gerade, rund = 0.0, False
    for s in striche:
        kn = s.knoten()
        for i, g in enumerate(s.seg):
            p, q = kn[i], kn[i + 1]
            if g[0] == "L" and abs(p[0] - kante) < tol and abs(q[0] - kante) < tol:
                gerade += abs(q[1] - p[1])
            elif g[0] == "C" and (abs(p[0] - kante) < tol or abs(q[0] - kante) < tol):
                rund = True
    return min(1.0, gerade / h), rund


class Schrift:
    """Eine Zeichendatei: SCHRIFT (Angaben) und Z (Zeichen)."""

    def __init__(self, modul):
        self.name = modul.__name__.split(".")[-1]
        self.info = getattr(modul, "SCHRIFT", {})
        self.Z = modul.Z
        self.cache = {}

    def entwurf(self, name):
        if name not in self.cache:
            e = self.Z[name]
            breite, text = e[0], e[1]
            opt = e[2] if len(e) > 2 else {}
            st, fl = dsl.lese(text)
            st = dsl.zerlege(st, opt.get("spitz", True), opt.get("scharf", True))
            info = dsl.enden(st, opt.get("tol", 9.0))
            box = dsl.grenzen(st, fl) or (0, 0, breite, 0)
            nx = bedarf(st, fl, 0, box)
            ny = bedarf(st, fl, 1, box)
            ys = [k[1] for s in st for k in s.knoten()]
            obere = sorted(self.info.get("oben", OBEN))
            oben = next((z for z in obere if any(abs(y - z) < 2 for y in ys)), max(box[3], 300.0))
            self.cache[name] = (float(breite), st, fl, opt, info, box, nx, ny, oben)
        return self.cache[name]

    def glyphe(self, P, name):
        breite, st, fl, opt, info, box, nx, ny, oben = self.entwurf(name)
        marke, fix = opt.get("marke", False), opt.get("fix", False)
        g = Glyphe(P)
        W = breite * (1.0 if fix or marke else P.wd)
        fx = W / breite if breite else 1.0
        # dichte Zeichen: Strich so weit verdünnen, dass Innenräume offen bleiben
        sx = min(1.0, max(W, 1) / ((nx * 2 + (nx - 1) * 1.25) * P.hx)) if nx > 1 and not marke and W > 280 else 1.0
        hoehe = max(box[3] - box[1], 1.0)
        sy = min(1.0, hoehe / ((ny * 2 + (ny - 1) * 1.25) * P.hy)) if ny > 1 and not marke and hoehe > 280 else 1.0
        f0 = max(min(sx, sy), 0.62 if fix else 0.86)              # Buchstaben einer Schrift bleiben gleich kräftig
        f0 *= opt.get("staerke", 1.0) * self.info.get("staerke", 1.0)
        f0 *= min(1.0, self.info.get("grenze", 999.0) / P.hx)     # Obergrenze der halben Strichstärke
        if marke:
            f0 *= 0.86
        stift = P.stift.mal(f0)
        hx, hy = stift.hx, stift.hy
        unten = self.info.get("unten", UNTEN)
        zonen = tuple(self.info.get("oben", OBEN)) + tuple(unten)

        def fy(y):
            if fix or marke:
                return y
            if y <= 0:
                return y + hy
            if y >= oben:
                return y - hy
            return y + hy - 2 * hy * y / oben

        def fxx(x):
            x = x * fx
            if fix or marke or W <= 2 * hx:
                return x
            return hx + x * (W - 2 * hx) / W

        fs = []
        for s in st:
            ver = []
            if not fix and not marke:
                ver = [(z, +P.os) for z in self.info.get("oben", OBEN) if _rund(s, z)] + \
                      [(z, -P.os) for z in unten if _rund(s, z)]

            def f(p, ver=ver):
                d = 0.0
                for z, o in ver:
                    if abs(p[1] - z) < 1.5:
                        d = o
                return (fxx(p[0]), fy(p[1]) + d)
            fs.append(f)
        for i, s in enumerate(st):
            g.konturen.extend(dsl.ziehe([s], [info[i]], fs[i], stift, P.jt, P.rho * min(1.0, f0 + 0.1), True,
                                        None if fix else zonen))
        for q in fl:
            if q[0] == "P":
                d = (P.pg if q[3] < 1.6 else 104.0) * q[3] * (0.9 if marke else 1.0)   # große Scheiben sind Flächen, keine Punkte
                g.flaeche(ellipse(fxx(q[1]), q[2], d / 2, d / 2, 0.62))
            else:
                k = vieleck([(q1[0] * fx, q1[1]) for q1 in q[1]])
                g.flaeche(k if kontur_flaeche(k) > 0 else kontur_umkehren(k))
        if marke:
            g.breite = 0.0
            g.marke = True
        elif fix:
            g.breite = breite
            g.koerper = (0.0, breite)
        elif not g.konturen:
            g.breite = W
            g.koerper = (0.0, W)
        else:
            sb = []
            for re in (False, True):
                gerade, rund = _seite(st, fl, box, re)
                v = P.sd + (P.sg - P.sd) * min(1.0, gerade / 0.5)
                if rund:
                    v = max(v, P.sr)
                if not st:
                    v = P.sr
                v = opt.get("rsb" if re else "lsb", None) if opt.get("rsb" if re else "lsb", None) is not None else v
                sb.append(v)
            g.fertig(sb[0], W, sb[1])
        if not marke and not fix and self.info.get("anker") and g.konturen:
            gr = g.grenzen()
            m = (g.koerper[0] + g.koerper[1]) / 2.0
            if "rechts" in self.info:                                # Thai: Zeichen oben und unten stehen am rechten Stamm
                m = g.koerper[1] - self.info["rechts"]
            g.anker = dict(top=(m, max(gr[3], self.info["anker"])), bottom=(m, min(gr[1], 0.0)), mitte=(m, self.info["anker"] / 2.0))
        for an, (x, y) in opt.get("anker", {}).items():
            dx = g.koerper[0] if hasattr(g, "koerper") else 0.0
            g.ank(an, dx + fxx(x), y)
        return g


def module(nur=None):
    from . import zeichen
    out = []
    for m in sorted(pkgutil.iter_modules([os.path.join(os.path.dirname(__file__), "zeichen")]), key=lambda m: m.name):
        if nur and m.name not in nur:
            continue
        out.append(Schrift(importlib.import_module("groove.zeichen." + m.name)))
    return out
