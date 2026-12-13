# Author: Moritz
# Moritz Beat-Cursive: die kursive Begleitschrift zu Moritz Beat.
# Neu gezeichnet werden nur Buchstaben und Ziffern. Die Rezepte von Moritz Beat
# werden mit geneigtem Skelett ausgezogen (so bleiben die Strichstärken in den
# Rundungen gleichmäßig); dazu kommen eigene kursive Formen: einstöckiges a,
# Einläufe und Ausläufe an a, d, h, i, j, l, m, n, r, u.
# Alles andere wird unverändert aus Moritz Beat übernommen (siehe uebernahme.py).
import math

from baukasten.geometrie import Pfad, Stift
from baukasten.glyphe import Glyphe, WAAGERECHT
from baukasten.rezept import Rezepte
from text import formen as T

NEIGUNG_GRAD = 10.0
SCHRAEG = math.tan(math.radians(NEIGUNG_GRAD))

MASTER = T.MASTER
INSTANZEN = T.INSTANZEN


class Param(T.Param):
    """Maße wie Moritz Beat; die Kleinbuchstaben laufen etwas schmaler, damit die
    Ein- und Ausläufe die Laufweite nicht vergrößern."""

    def __init__(self, gewicht, m=1.0, sf=None):
        T.Param.__init__(self, gewicht, m, sf)
        self.kursiv = True

    def klein(self, m, sf):
        return Param(self.gewicht, m, sf)


R = Rezepte(T.R)       # Ausgangspunkt: alle Rezepte von Moritz Beat
z = R.z
G = T.G


def einlauf(P, x, H, st=None):
    """Beginn eines Stamms mit weichem Einlauf von links oben. Liefert den Pfad am
    Stamm, bereit zum Weiterzeichnen nach unten."""
    st = st or P.stift
    e = P.xh * 0.085 + st.hx * 1.1
    y = H - st.hy * 0.96
    return Pfad(x - e, y - e * 0.10, s=0.86).kurve((x - e * 0.55, y), (x - e * 0.30, y), (x - e * 0.20, y)) \
        .kurve((x - e * 0.08, y), (x, y - e * 0.22), (x, y - e * 0.62))


def auslauf(p, P, st=None, r=None):
    """Führt einen Stamm unten in einen weichen, kurzen Auslauf nach rechts.
    Liefert, wie weit der Auslauf über die Stammmitte hinausreicht."""
    st = st or P.stift
    r = r or (P.xh * 0.125 + st.hx * 0.5)
    yb = st.hy - P.os * 0.4
    x = p.pos[0]
    p.v(yb + r * 1.0).bogen(x + r * 0.95, yb, "v", P.k).h(x + r * 1.14, s=0.9)
    return r * 1.14


def _rsb(P):
    return P.so * 0.35 + P.xh * 0.16


@z("dotlessi")
def _dotlessi(P):
    g = G(P); st = P.stift
    p = einlauf(P, st.hx, P.xh)
    a = auslauf(p, P)
    g.strich(p)
    W = st.hx + a
    g.merk["stamm"] = st.hx
    g.ank("top", st.hx, P.xh); g.ank("bottom", st.hx, 0)
    return g.fertig(P.sg * 0.5, W, _rsb(P) - P.xh * 0.16)


@z("i")
def _i(P):
    g = _dotlessi(P)
    xs = g.merk["stamm"]
    del g.anker["top"]
    # der Punkt wandert mit der Neigung: erst nach dem Fertigstellen setzen
    d = P.pg * 0.96
    y = P.xh + (P.asc - P.xh) * 0.62
    k = P.punkt(0, y - d / 2.0, d)
    from baukasten.geometrie import kontur_abbilden
    dx = xs + (y - g.y0) * g.tan
    g.konturen.append(kontur_abbilden(kontur_abbilden(k, lambda p: (p[0] + (p[1] - y) * g.tan, p[1])),
                                      lambda p: (p[0] + dx, p[1])))
    return g


@z("l")
def _l(P):
    g = G(P); st = P.stift
    p = Pfad(st.hx, P.asc)
    a = auslauf(p, P)
    g.strich(p)
    g.merk["stamm"] = st.hx
    g.ank("top", st.hx, P.asc); g.ank("bottom", st.hx, 0)
    return g.fertig(P.sg, st.hx + a, _rsb(P) - P.xh * 0.16)


@z("n")
def _n(P):
    g = G(P); W = P.w(466); st = P.stift
    g.strich(einlauf(P, st.hx, P.xh).v(0))
    p = T.n_bogen(P, 0, W, P.xh, y_fuss=st.hy + P.xh * 0.3)
    auslauf(p, P)
    g.strich(p)
    g.ank("top", W * 0.5, P.xh); g.ank("bottom", W * 0.5, 0)
    return g.fertig(P.sg * 0.5, W, _rsb(P) - P.xh * 0.16)


@z("h")
def _h(P):
    g = G(P); W = P.w(466); st = P.stift
    g.strich(Pfad(st.hx, 0).v(P.asc))
    p = T.n_bogen(P, 0, W, P.xh, y_fuss=st.hy + P.xh * 0.3)
    auslauf(p, P)
    g.strich(p)
    g.ank("top", st.hx, P.asc); g.ank("bottom", W * 0.5, 0)
    return g.fertig(P.sg, W, _rsb(P) - P.xh * 0.16)


@z("m")
def _m(P):
    g = G(P); W = P.w(728); st = P.stift; wb = (W + 2 * st.hx) / 2.0
    g.strich(einlauf(P, st.hx, P.xh).v(0))
    g.strich(T.n_bogen(P, 0, wb, P.xh))
    p = T.n_bogen(P, wb - 2 * st.hx, wb, P.xh, y_fuss=st.hy + P.xh * 0.3)
    auslauf(p, P)
    g.strich(p)
    g.ank("top", W * 0.5, P.xh); g.ank("bottom", W * 0.5, 0)
    return g.fertig(P.sg * 0.5, W, _rsb(P) - P.xh * 0.16)


@z("r")
def _r(P):
    g = G(P); W = P.w(318); st = P.stift
    g.strich(einlauf(P, st.hx, P.xh).v(0))
    xa = st.hx * 1.05
    yt = P.xh + P.os - st.hy
    xt = W * 0.74
    p = Pfad(xa, P.xh * 0.60, s=P.jt).bogen(xt, yt, "v", P.k, s=1.0)
    ex, ey = W - st.hx * 0.25, yt - st.hy * 0.42
    p.kurve((xt + (ex - xt) * 0.5, yt), (ex - (ex - xt) * 0.3, ey + (yt - ey) * 0.55), (ex, ey))
    g.strich(p)
    g.ank("top", W * 0.52, P.xh); g.ank("bottom", st.hx, 0)
    return g.fertig(P.sg * 0.5, W, P.so * 0.5)


@z("u")
def _u(P):
    g = G(P); W = P.w(466); st = P.stift
    # linker Stamm mit Einlauf, Bogen unten, ausgedünnter Anschluss an den rechten Stamm
    xl, xr = st.hx, W - st.hx
    yb = -P.os + st.hy
    xa = xr - st.hx * 0.05
    xt = xl + (xa - xl) * 0.50
    ys = yb + (xt - xl) * 1.02
    p = einlauf(P, xl, P.xh).v(ys).bogen(xt, yb, "v", P.k).bogen(xa, P.xh * 0.40, "h", P.k, s=P.jt)
    g.strich(p)
    q = Pfad(xr, P.xh)
    a = auslauf(q, P)
    g.strich(q)
    g.ank("top", W * 0.5, P.xh); g.ank("bottom", W * 0.5, 0)
    g.ank("ogonek", xr + a * 0.6, 0)
    return g.fertig(P.sg * 0.5, W, _rsb(P) - P.xh * 0.16)


def _bauch_rechts(g, P, W, st):
    f = lambda p: (W - p[0], p[1])
    g.strich(T.bauch(P, 0, W, 0, P.xh).transformiert(f))


@z("a")
def _a(P):
    """Einstöckiges kursives a: Bauch und Stamm mit Auslauf."""
    g = G(P); W = P.w(484); st = P.stift
    _bauch_rechts(g, P, W, st)
    q = Pfad(W - st.hx, P.xh)
    a = auslauf(q, P)
    g.strich(q)
    g.ank("top", W * 0.48, P.xh); g.ank("bottom", W * 0.5, 0)
    g.ank("ogonek", W - st.hx + a * 0.6, 0)
    return g.fertig(P.sr, W, _rsb(P) - P.xh * 0.16)


@z("d")
def _d(P):
    g = G(P); W = P.w(504); st = P.stift
    _bauch_rechts(g, P, W, st)
    q = Pfad(W - st.hx, P.asc)
    auslauf(q, P)
    g.strich(q)
    return g.fertig(P.sr, W, _rsb(P) - P.xh * 0.16)


@z("j")
def _j(P, punkt=True):
    g = G(P); W = P.w(250) + P.hx; st = P.stift
    xr = W - st.hx
    yd = P.desc + st.hy
    ry = P.xh * 0.30
    xm = xr - (W - st.hx * 2) * 0.60
    p = einlauf(P, xr, P.xh).v(yd + ry).bogen(xm, yd, "v", P.k)
    p.ell(xm, yd + ry, xm - st.hx * 0.4, ry, 270, 226, P.kf, s=0.88)
    g.strich(p)
    if punkt:
        g.flaeche(T.ipunkt(P, xr))
    g.ank("top", xr, P.xh)
    return g.fertig(-P.w(84), W, P.sg * 0.9)


@z("uni0237")
def _dotlessj(P):
    return _j(P, punkt=False)


@z("p")
def _p(P):
    g = G(P); W = P.w(532); st = P.stift
    g.strich(einlauf(P, st.hx, P.xh).v(P.desc))
    g.strich(T.bauch(P, 0, W, 0, P.xh))
    return g.fertig(P.sg * 0.5, W, P.sr)


@z("ae")
def _ae(P):
    # kursives æ: einstöckiges a ohne Auslauf, daran das e
    g = G(P); st = P.stift; Wa = P.w(500)
    _bauch_rechts(g, P, Wa, st)
    g.strich(Pfad(Wa - st.hx, 0).v(P.xh))
    e = R["e"](T.Param(P.gewicht))     # Maße des e
    We = P.w(512)
    dx = Wa - 2 * st.hx * 0.80
    xl, xr = dx + st.hx, dx + We - st.hx
    yt, yb = P.xh + P.os - st.hy, -P.os + st.hy
    xm = dx + We / 2.0
    ym = P.xh / 2.0
    sb = Stift(st.hx, st.hy * 0.92)
    ybar = P.xh * 0.50
    p = Pfad(xr, ybar - sb.hy).bogen(xm, yt, "v", P.k).bogen(xl, ym, "h", P.k).bogen(xm + We * 0.02, yb, "v", P.k)
    p.ell(xm + We * 0.02, ym, xr - st.hx * 0.1 - xm, ym - yb, 270, 322, P.kf)
    g.strich(p)
    g.strich(Pfad(xl, ybar).h(xr), sb)
    W = dx + We
    g.ank("top", W * 0.5, P.xh); g.ank("bottom", W * 0.5, 0)
    return g.fertig(P.sr, W, P.sr * 0.85)


# Kleinbuchstaben mit eigener kursiver Form. Nur sie werden eigens zugerichtet; alle
# anderen Buchstaben und die Ziffern behalten die Vor- und Nachbreiten von Moritz Beat.
EIGENE_FORMEN = ("a", "d", "h", "i", "dotlessi", "j", "uni0237", "l", "m", "n", "p", "r", "u", "ae")
