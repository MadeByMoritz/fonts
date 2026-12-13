# Author: Moritz
# Moritz Pulse (Display): Parameter und Rezepte der Buchstaben und Ziffern.
# Baukasten: Mittellinien auf einem 20er-Raster (1 Rastereinheit u = 35 Einheiten
# bei Versalhöhe 700), stumpfe Strichenden, Ecken mit festem Radius.
# Ausgangspunkt ist die MoritzLabs-Wortmarke (eigene Zeichnung von Moritz).
from baukasten.geometrie import Pfad, Stift, Kappe, KREIS, rundrechteck, vieleck
from baukasten.glyphe import Glyphe, WAAGERECHT, SENKRECHT
from baukasten.rezept import Rezepte, interp, halbbreite

R = Rezepte()
z = R.z

MASTER = [200, 400, 700, 900]
INSTANZEN = [("ExtraLight", 200), ("Regular", 400), ("Bold", 700), ("Black", 900)]


class Param:
    """Alle Maße eines Schnitts. m = Maßstab (für Hoch-/Tiefstellungen),
    sf = eigener Faktor der Strichstärke (optischer Ausgleich kleiner Zeichen)."""

    def __init__(self, gewicht, m=1.0, sf=None):
        w = self.gewicht = gewicht
        self.m = m
        sf = m if sf is None else sf
        self.u = 35.0 * m
        self.cap, self.xh, self.asc, self.desc = 700.0 * m, 525.0 * m, 750.0 * m, -210.0 * m
        stamm = interp(w, {200: 32, 400: 78, 700: 126, 900: 184})
        verh = interp(w, {200: 1.0, 400: 0.96, 700: 0.93, 900: 0.85})
        self.hx = stamm / 2.0 * sf
        self.hy = self.hx * verh
        self.stift = Stift(self.hx, self.hy)
        self.mitte = interp(w, {200: 1.0, 400: 0.97, 700: 0.94, 900: 0.86})
        self.stift_m = Stift(self.hx, self.hy * self.mitte)      # Mittelbalken
        self.diag = interp(w, {200: 1.0, 400: 0.98, 700: 0.96, 900: 0.90})
        self.stift_d = self.stift.mal(self.diag)                  # Schrägen
        ra = interp(w, {200: 188, 400: 196, 700: 203, 900: 214}) * m
        hm = (self.hx + self.hy) / 2.0
        self.rc = max(ra - hm, max(self.hx, self.hy) + 10 * m)    # Eckradius der Mittellinie
        self.wd = interp(w, {200: 0.93, 400: 0.96, 700: 1.0, 900: 1.07})
        self.sg = interp(w, {200: 82, 400: 72, 700: 60, 900: 50}) * m   # Vorbreite gerader Stämme
        self.sr = self.sg * 0.88         # runde Ecken
        self.so = self.sg * 0.45         # offene Seiten
        self.sd = self.sg * 0.30         # Schrägen
        # dreistöckige Kleinbuchstaben (a, e, s): Balken so dünn, dass die Innenräume offen bleiben
        cmin = interp(w, {200: 150, 700: 80, 900: 58}) * m
        hy3 = min(self.hy, (self.xh - 2 * cmin) / 6.0)
        self.stift_3 = Stift(self.hx, hy3)
        self.k = KREIS
        self.rho = 0.0
        self.weich = False
        self.schraeg = 0.0
        self.os = 0.0
        self.pg = 2 * self.hx * interp(w, {200: 1.6, 400: 1.3, 700: 1.16, 900: 1.06})   # Punktgröße
        self.stift_v = self.stift
        self.vx, self.vy = self.hx, self.hy
        self.familie = "display"
        self.tab = 17.0 * self.u * self.wd + 2 * self.sr          # Dickte der Tabellenziffern

    def punkt(self, cx, y0, d=None):
        """Punktform der Familie: Quadrat mit leicht gerundeten Ecken."""
        d = self.pg if d is None else d
        return rundrechteck(cx - d / 2.0, y0, cx + d / 2.0, y0 + d, d * 0.2)

    def klein(self, m, sf):
        return Param(self.gewicht, m, sf)

    def w(self, n):
        """Breite in Rastereinheiten, mit dem Breitenfaktor des Schnitts."""
        return n * self.u * self.wd

    def r(self, *grenzen):
        """Eckradius, begrenzt auf die verfügbare Strecke."""
        return max(1.0, min((self.rc,) + tuple(grenzen)))


def G(P):
    return Glyphe(P)


def kasten(P, W, H, stift=None):
    """Mittellinien eines Kastens der Breite W und Höhe H: links, rechts, unten, oben."""
    st = stift or P.stift
    return st.hx, W - st.hx, st.hy, H - st.hy


def schraege(g, P, p0, p1, stift=None, a=WAAGERECHT, e=WAAGERECHT):
    g.strich(Pfad(*p0).linie(*p1), stift or P.stift_d, a=a, e=e)


def hb(P, p0, p1, stift=None):
    return halbbreite(stift or P.stift_d, p0, p1)




# =============================================================== Versalien
@z("A")
def _A(P):
    g = G(P); W = P.w(20); L, Rr, B, T = kasten(P, W, P.cap)
    g.zug([(L, 0), (L, T, P.rc), (Rr, T, P.rc), (Rr, 0)])
    g.strich(Pfad(L, 0.43 * P.cap).h(Rr), P.stift_m)
    return g.fertig(P.sg, W, P.sg)


@z("B")
def _B(P):
    g = G(P); W = P.w(20); L, Rr, B, T = kasten(P, W, P.cap)
    ym = 0.48 * P.cap
    g.zug([(L, B), (Rr, B, P.rc), (Rr, T, P.rc), (L, T)], zu=True)
    g.strich(Pfad(L, ym).h(Rr), P.stift_m)
    return g.fertig(P.sg, W, P.sr)


@z("C")
def _C(P):
    g = G(P); W = P.w(19); L, Rr, B, T = kasten(P, W, P.cap)
    g.zug([(W, T), (L, T, P.rc), (L, B, P.rc), (W, B)])
    return g.fertig(P.sr, W, P.so)


@z("D")
def _D(P):
    g = G(P); W = P.w(20.5); L, Rr, B, T = kasten(P, W, P.cap)
    r = min(P.rc * 1.7, (T - B) / 2 - 20 * P.m, (Rr - L) - 30 * P.m)
    g.zug([(L, B), (Rr, B, r), (Rr, T, r), (L, T)], zu=True)
    return g.fertig(P.sg, W, P.sr * 0.9)


@z("E")
def _E(P):
    g = G(P); W = P.w(17); L, Rr, B, T = kasten(P, W, P.cap)
    g.zug([(W, T), (L, T), (L, B), (W, B)])
    g.strich(Pfad(L, 0.5 * P.cap).h(W - P.w(1.6)), P.stift_m)
    return g.fertig(P.sg, W, P.so)


@z("F")
def _F(P):
    g = G(P); W = P.w(16.5); L, Rr, B, T = kasten(P, W, P.cap)
    g.zug([(W, T), (L, T), (L, 0)])
    g.strich(Pfad(L, 0.47 * P.cap).h(W - P.w(1.8)), P.stift_m)
    return g.fertig(P.sg, W, P.so)


@z("G")
def _G(P):
    g = G(P); W = P.w(20.5); L, Rr, B, T = kasten(P, W, P.cap)
    yg = 0.43 * P.cap
    g.zug([(W - P.w(0.6), T), (L, T, P.rc), (L, B, P.rc), (Rr, B, P.rc), (Rr, yg), (W * 0.52, yg)])
    return g.fertig(P.sr, W, P.sg * 0.9)


@z("H")
def _H(P):
    g = G(P); W = P.w(20); L, Rr, B, T = kasten(P, W, P.cap)
    g.strich(Pfad(L, 0).v(P.cap)); g.strich(Pfad(Rr, 0).v(P.cap))
    g.strich(Pfad(L, 0.51 * P.cap).h(Rr), P.stift_m)
    return g.fertig(P.sg, W, P.sg)


@z("I")
def _I(P):
    g = G(P); W = 2 * P.hx
    g.strich(Pfad(P.hx, 0).v(P.cap))
    return g.fertig(P.sg, W, P.sg)


@z("J")
def _J(P):
    g = G(P); W = P.w(15.5); L, Rr, B, T = kasten(P, W, P.cap)
    g.zug([(Rr, P.cap), (Rr, B, P.rc), (L, B, P.rc), (L, 0.33 * P.cap)])
    g.ank("top", Rr, P.cap)
    return g.fertig(P.so, W, P.sg)


def _knickarm(g, P, L, Rr, ym, H, d, unten=True, oben=True):
    """Geknickte Arme wie das Bein des Logo-R: waagerecht, 45 Grad, senkrecht."""
    xk = Rr - d
    if oben:
        g.zug([(L, ym), (xk, ym), (Rr, ym + d), (Rr, H)], P.stift)
    if unten:
        g.zug([(xk, ym), (Rr, ym - d), (Rr, 0)], P.stift)


@z("K")
def _K(P):
    g = G(P); W = P.w(19.5); L, Rr, B, T = kasten(P, W, P.cap)
    g.strich(Pfad(L, 0).v(P.cap))
    ym = 0.5 * P.cap
    _knickarm(g, P, L, Rr, ym, P.cap, min(P.w(7.2), ym - P.u * 2.6))
    return g.fertig(P.sg, W, P.sg * 0.8)


@z("L")
def _L(P):
    g = G(P); W = P.w(16); L, Rr, B, T = kasten(P, W, P.cap)
    g.zug([(L, P.cap), (L, B), (W, B)])
    g.ank("top", L, P.cap)
    return g.fertig(P.sg, W, P.so)


@z("M")
def _M(P):
    g = G(P); W = P.w(22); L, Rr, B, T = kasten(P, W, P.cap)
    g.zug([(L, 0), (L, T, P.rc), (Rr, T, P.rc), (Rr, 0)])
    g.strich(Pfad(W / 2, T).v(0.4 * P.cap))
    return g.fertig(P.sg, W, P.sg)


@z("N")
def _N(P):
    g = G(P); W = P.w(20.5); L, Rr, B, T = kasten(P, W, P.cap)
    g.strich(Pfad(L, 0).v(P.cap)); g.strich(Pfad(Rr, 0).v(P.cap))
    st = P.stift_d
    h = P.hx
    for _ in range(3):
        h = hb(P, (h, P.cap), (W - h, 0), st)
    schraege(g, P, (h, P.cap), (W - h, 0), st)
    return g.fertig(P.sg, W, P.sg)


@z("O")
def _O(P):
    g = G(P); W = P.w(22); L, Rr, B, T = kasten(P, W, P.cap)
    g.zug([(L, B, P.rc), (Rr, B, P.rc), (Rr, T, P.rc), (L, T, P.rc)], zu=True)
    return g.fertig(P.sr, W, P.sr)


def _P_bauch(g, P, W, bein):
    L, Rr, B, T = kasten(P, W, P.cap)
    ym = 0.48 * P.cap
    r = P.r((T - ym) / 2 - 2)
    g.zug([(L, 0), (L, T), (Rr, T, r), (Rr, ym, r), (L, ym)])
    if bein:
        yk = 0.19 * P.cap
        g.zug([(Rr - (ym - yk), ym), (Rr, yk), (Rr, 0)])


@z("P")
def _Pp(P):
    g = G(P); W = P.w(19.5)
    _P_bauch(g, P, W, False)
    return g.fertig(P.sg, W, P.sr * 0.7)


@z("Q")
def _Q(P):
    g = G(P); W = P.w(22); L, Rr, B, T = kasten(P, W, P.cap)
    g.zug([(L, B, P.rc), (Rr, B, P.rc), (Rr, T, P.rc), (L, T, P.rc)], zu=True)
    a = P.u * 4.2
    g.strich(Pfad(W - P.w(8.6), 0.30 * P.cap).linie(W - P.w(8.6) + 0.30 * P.cap + P.u * 3.0, -P.u * 3.0), P.stift_d)
    return g.fertig(P.sr, W, P.sr)


@z("R")
def _Rr(P):
    g = G(P); W = P.w(20)
    _P_bauch(g, P, W, True)
    return g.fertig(P.sg, W, P.sg * 0.9)


@z("S")
def _S(P):
    g = G(P); W = P.w(20); L, Rr, B, T = kasten(P, W, P.cap)
    ym = 0.5 * P.cap
    r = P.r((T - ym) / 2 - 1)
    g.zug([(Rr, T), (L, T, r), (L, ym, r), (Rr, ym, r), (Rr, B, r), (0, B)])
    return g.fertig(P.sr * 0.8, W, P.sr)


@z("T")
def _T(P):
    g = G(P); W = P.w(18); L, Rr, B, T = kasten(P, W, P.cap)
    g.strich(Pfad(0, T).h(W))
    g.strich(Pfad(W / 2, T).v(0))
    return g.fertig(P.so, W, P.so)


@z("U")
def _U(P):
    g = G(P); W = P.w(20); L, Rr, B, T = kasten(P, W, P.cap)
    g.zug([(L, P.cap), (L, B, P.rc), (Rr, B, P.rc), (Rr, P.cap)])
    return g.fertig(P.sg, W, P.sg)


def _v_form(g, P, W, H, y0=0.0):
    st = P.stift_d
    h = P.hx
    for _ in range(3):
        h = hb(P, (h, H), (W / 2, y0), st)
    d = 0.22 * h
    schraege(g, P, (h, H), (W / 2 - d, y0), st)
    schraege(g, P, (W - h, H), (W / 2 + d, y0), st)
    return h


@z("V")
def _V(P):
    g = G(P); W = P.w(21)
    _v_form(g, P, W, P.cap)
    return g.fertig(P.sd, W, P.sd)


def _w_form(g, P, W, H):
    st = P.stift_d.mal(0.96)
    h = P.hx
    for _ in range(3):
        h = hb(P, (h, H), (W * 0.27, 0), st)
    d = 0.15 * h
    xa, xb = W * 0.27, W * 0.73
    schraege(g, P, (h, H), (xa - d, 0), st)
    schraege(g, P, (W / 2 - d, H), (xa + d, 0), st)
    schraege(g, P, (W / 2 + d, H), (xb - d, 0), st)
    schraege(g, P, (W - h, H), (xb + d, 0), st)


@z("W")
def _W(P):
    g = G(P); W = P.w(30)
    _w_form(g, P, W, P.cap)
    return g.fertig(P.sd, W, P.sd)


def _x_form(g, P, W, H):
    st = P.stift_d
    h = P.hx
    for _ in range(3):
        h = hb(P, (h, H), (W - h, 0), st)
    schraege(g, P, (h, H), (W - h, 0), st)
    schraege(g, P, (W - h, H), (h, 0), st)


@z("X")
def _X(P):
    g = G(P); W = P.w(20)
    _x_form(g, P, W, P.cap)
    return g.fertig(P.sd, W, P.sd)


@z("Y")
def _Y(P):
    g = G(P); W = P.w(20)
    yj = 0.40 * P.cap
    st = P.stift_d
    h = P.hx
    for _ in range(3):
        h = hb(P, (h, P.cap), (W / 2, yj), st)
    d = 0.12 * h
    schraege(g, P, (h, P.cap), (W / 2 - d, yj), st)
    schraege(g, P, (W - h, P.cap), (W / 2 + d, yj), st)
    g.strich(Pfad(W / 2, yj + P.hx * 0.8).v(0))
    return g.fertig(P.sd, W, P.sd)


def _z_form(g, P, W, H, stift=None):
    """Z mit spitzen Gehrungsecken wie in der Wortmarke. Die Spitzen liegen
    innerhalb der Breite W."""
    st = stift or P.stift
    B, T = st.hy, H - st.hy
    # Überstand der Gehrungsspitzen über die Eckpunkte hinaus (für 45 Grad etwa 2.37 * hy)
    sp = 2.37 * st.hy
    x_or, x_ul = W - sp, sp
    g.zug([(x_ul - P.w(1.2), T), (x_or, T), (x_ul, B), (x_or + P.w(1.0), B)], st)


@z("Z")
def _Z(P):
    g = G(P); W = P.w(24.5)
    _z_form(g, P, W, P.cap)
    return g.fertig(P.so * 0.4, W, P.so * 0.6)


# =============================================================== Kleinbuchstaben
@z("a")
def _a(P):
    g = G(P); st = P.stift_3; W = P.w(15); L, Rr, B, T = kasten(P, W, P.xh, st)
    ym = 0.56 * P.xh
    g.zug([(P.w(1.4), T), (Rr, T, P.r((T - B) / 2)), (Rr, 0)], st)
    rb = P.r((ym - B) / 2 - 1)
    g.zug([(Rr, ym), (L, ym, rb), (L, B, rb), (Rr, B)], st)
    return g.fertig(P.sr, W, P.sg)


@z("b")
def _b(P):
    g = G(P); W = P.w(16); L, Rr, B, T = kasten(P, W, P.xh)
    g.zug([(L, P.asc), (L, B), (Rr, B, P.rc), (Rr, T, P.rc), (L, T)])
    return g.fertig(P.sg, W, P.sr)


@z("c")
def _c(P):
    g = G(P); W = P.w(14.5); L, Rr, B, T = kasten(P, W, P.xh)
    g.zug([(W, T), (L, T, P.rc), (L, B, P.rc), (W, B)])
    return g.fertig(P.sr, W, P.so)


@z("d")
def _d(P):
    g = G(P); W = P.w(16); L, Rr, B, T = kasten(P, W, P.xh)
    g.zug([(Rr, P.asc), (Rr, B), (L, B, P.rc), (L, T, P.rc), (Rr, T)])
    return g.fertig(P.sr, W, P.sg)


@z("e")
def _e(P):
    g = G(P); st = P.stift_3; W = P.w(16); L, Rr, B, T = kasten(P, W, P.xh, st)
    ym = 0.5 * P.xh
    r = P.r((T - B) / 2 - 1)
    g.zug([(L, ym), (Rr, ym), (Rr, T, P.r(T - ym - 2)), (L, T, r), (L, B, r), (W - P.w(0.3), B)], st)
    return g.fertig(P.sr, W, P.so * 1.2)


@z("f")
def _f(P, balken=True, unten=False):
    g = G(P); W = P.w(10.5); xs = P.w(3.0) + P.hx; T = P.asc - P.hy
    if unten:
        yd = P.desc + P.hy
        g.zug([(W, T), (xs, T, P.r(W - xs - 5)), (xs, yd, P.r(xs - 5, -yd - P.hy)), (0, yd)])
    else:
        g.zug([(W, T), (xs, T, P.r(W - xs - 5)), (xs, 0)])
    if balken:
        g.strich(Pfad(0, P.xh - P.hy).h(W - P.w(1.0)), P.stift_m)
    g.merk["stamm"] = xs
    g.ank("top", xs + P.w(2.5), P.asc)
    return g.fertig(P.so, W, P.so * 0.6)


@z("longs")
def _longs(P):
    return _f(P, balken=False)


@z("florin")
def _florin(P):
    return _f(P, unten=True)


@z("g")
def _g(P):
    g = G(P); W = P.w(16); L, Rr, B, T = kasten(P, W, P.xh)
    yd = P.desc + P.hy
    g.zug([(Rr, B), (L, B, P.rc), (L, T, P.rc), (Rr, T), (Rr, yd, P.r(B - yd - 4)), (P.w(1.2), yd)])
    return g.fertig(P.sr, W, P.sg)


@z("h")
def _h(P):
    g = G(P); W = P.w(15.5); L, Rr, B, T = kasten(P, W, P.xh)
    g.strich(Pfad(L, 0).v(P.asc))
    g.zug([(L, T), (Rr, T, P.rc), (Rr, 0)])
    g.ank("top", L, P.asc)
    return g.fertig(P.sg, W, P.sg)


def _ipunkt(g, P, cx):
    s = P.pg * 0.97
    y0 = P.xh + max(0.55 * s, (P.asc - P.xh) - s)
    g.flaeche(P.punkt(cx, min(y0, P.xh + (P.asc - P.xh) * 0.45), s))


@z("dotlessi")
def _dotlessi(P):
    g = G(P); W = 2 * P.hx
    g.strich(Pfad(P.hx, 0).v(P.xh))
    return g.fertig(P.sg, W, P.sg)


@z("i")
def _i(P):
    g = G(P); W = 2 * P.hx
    g.strich(Pfad(P.hx, 0).v(P.xh))
    _ipunkt(g, P, P.hx)
    return g.fertig(P.sg, W, P.sg)


@z("j")
def _j(P, punkt=True):
    g = G(P); W = P.w(7.5); Rr = W - P.hx; yd = P.desc + P.hy
    g.zug([(Rr, P.xh), (Rr, yd, P.r(W - 2 * P.hx - 4, -yd)), (0, yd)])
    if punkt:
        _ipunkt(g, P, Rr)
    g.ank("top", Rr, P.xh)
    return g.fertig(P.so * 0.3, W, P.sg)


@z("uni0237")
def _dotlessj(P):
    return _j(P, punkt=False)


@z("k")
def _k(P, hoch=None):
    g = G(P); W = P.w(15); L, Rr, B, T = kasten(P, W, P.xh)
    g.strich(Pfad(L, 0).v(P.asc if hoch is None else hoch))
    g.ank("top", L, P.asc)
    ym = 0.5 * P.xh
    _knickarm(g, P, L, Rr, ym, P.xh, min(P.w(6.0), ym - P.u * 1.7))
    return g.fertig(P.sg, W, P.sg * 0.8)


@z("kgreenlandic")
def _kgreenlandic(P):
    return _k(P, hoch=P.xh)


@z("l")
def _l(P):
    g = G(P); W = P.w(8.0); L, Rr, B, T = kasten(P, W, P.xh)
    g.zug([(L, P.asc), (L, B, P.r(W - 2 * P.hx - 3)), (W, B)])
    g.merk["stamm"] = L
    g.ank("top", L, P.asc); g.ank("bottom", L + P.w(1.5), 0)
    return g.fertig(P.sg, W, P.so)


@z("m")
def _m(P):
    g = G(P); W = P.w(24); L, Rr, B, T = kasten(P, W, P.xh)
    g.zug([(L, 0), (L, T), (Rr, T, P.rc), (Rr, 0)])
    g.strich(Pfad(W / 2, T).v(0))
    return g.fertig(P.sg, W, P.sg)


@z("n")
def _n(P):
    g = G(P); W = P.w(15.5); L, Rr, B, T = kasten(P, W, P.xh)
    g.zug([(L, 0), (L, T), (Rr, T, P.rc), (Rr, 0)])
    return g.fertig(P.sg, W, P.sg)


@z("o")
def _o(P):
    g = G(P); W = P.w(16.5); L, Rr, B, T = kasten(P, W, P.xh)
    g.zug([(L, B, P.rc), (Rr, B, P.rc), (Rr, T, P.rc), (L, T, P.rc)], zu=True)
    return g.fertig(P.sr, W, P.sr)


@z("p")
def _p(P):
    g = G(P); W = P.w(16); L, Rr, B, T = kasten(P, W, P.xh)
    g.zug([(L, P.desc), (L, T), (Rr, T, P.rc), (Rr, B, P.rc), (L, B)])
    return g.fertig(P.sg, W, P.sr)


@z("q")
def _q(P):
    g = G(P); W = P.w(16); L, Rr, B, T = kasten(P, W, P.xh)
    g.zug([(Rr, P.desc), (Rr, T), (L, T, P.rc), (L, B, P.rc), (Rr, B)])
    return g.fertig(P.sr, W, P.sg)


@z("r")
def _r(P):
    g = G(P); W = P.w(10.5); L, Rr, B, T = kasten(P, W, P.xh)
    g.zug([(L, 0), (L, T), (W, T)])
    g.ank("bottom", L, 0)
    return g.fertig(P.sg, W, P.so * 0.6)


@z("s")
def _s(P):
    g = G(P); st = P.stift_3; W = P.w(14.5); L, Rr, B, T = kasten(P, W, P.xh, st)
    ym = 0.5 * P.xh
    r = P.r((T - ym) / 2 - 1)
    g.zug([(Rr, T), (L, T, r), (L, ym, r), (Rr, ym, r), (Rr, B, r), (0, B)], st)
    return g.fertig(P.sr * 0.8, W, P.sr)


@z("t")
def _t(P):
    g = G(P); W = P.w(10.5); xs = P.w(2.6) + P.hx; B = P.hy
    g.zug([(xs, P.xh + (P.asc - P.xh) * 0.72), (xs, B, P.r(W - xs - P.hx - 3)), (W, B)])
    g.strich(Pfad(0, P.xh - P.hy).h(W - P.w(0.6)), P.stift_m)
    g.merk["stamm"] = xs
    g.ank("bottom", xs + P.w(2.0), 0)
    return g.fertig(P.so, W, P.so)


@z("u")
def _u(P):
    g = G(P); W = P.w(15.5); L, Rr, B, T = kasten(P, W, P.xh)
    g.zug([(L, P.xh), (L, B, P.rc), (Rr, B), (Rr, P.xh)])
    return g.fertig(P.sg, W, P.sg)


@z("v")
def _v(P):
    g = G(P); W = P.w(16.5)
    _v_form(g, P, W, P.xh)
    return g.fertig(P.sd, W, P.sd)


@z("w")
def _w(P):
    g = G(P); W = P.w(24.5)
    _w_form(g, P, W, P.xh)
    return g.fertig(P.sd, W, P.sd)


@z("x")
def _x(P):
    g = G(P); W = P.w(16)
    _x_form(g, P, W, P.xh)
    return g.fertig(P.sd, W, P.sd)


@z("y")
def _y(P):
    g = G(P); W = P.w(16.5); st = P.stift_d
    h = P.hx
    xa = W * 0.5
    for _ in range(3):
        h = hb(P, (W - h, P.xh), (xa, 0), st)
    # rechte Schräge läuft durch bis zur Unterlänge
    xo = W - h
    xu = xa - (xo - xa) * (-P.desc) / P.xh
    schraege(g, P, (xo, P.xh), (xu, P.desc), st)
    schraege(g, P, (h, P.xh), (xa, 0), st)
    return g.fertig(P.sd, W, P.sd)


@z("z")
def _zz(P):
    g = G(P); W = P.w(18.5)
    _z_form(g, P, W, P.xh)
    return g.fertig(P.so * 0.4, W, P.so * 0.6)


# =============================================================== Ziffern
ZB = 17.0      # Breite der Versalziffern in Rastereinheiten


def _null(g, P, W, y0, H):
    L, Rr = P.hx, W - P.hx
    B, T = y0 + P.hy, y0 + H - P.hy
    r = min((Rr - L) / 2 - 6 * P.m, (T - B) / 2 - 10 * P.m, P.rc * 2.2)
    r = max(r, P.rc * 0.8)
    g.zug([(L, B, r), (Rr, B, r), (Rr, T, r), (L, T, r)], zu=True)


@z("zero")
def _zero(P, y0=0.0, H=None):
    g = G(P); W = P.w(ZB); H = H or P.cap
    _null(g, P, W, y0, H)
    return g.fertig(P.sr, W, P.sr)


@z("one")
def _one(P, y0=0.0, H=None):
    g = G(P); W = P.w(9.5); H = H or P.cap; Rr = W - P.hx
    g.strich(Pfad(Rr, y0).v(y0 + H))
    # Fahne: schräger Strich, dessen Oberkante an der Stammmitte die Höhe erreicht;
    # beide Enden senkrecht geschnitten
    import math
    st = P.stift_d
    wi = math.radians(32)
    dx, dy = -math.cos(wi), -math.sin(wi)
    hd = st.staerke((dx, dy)) / 2.0
    ax, ay = Rr - math.sin(wi) * hd, y0 + H - math.cos(wi) * hd      # Punkt der Mittellinie unter (Rr, H)
    t0 = (Rr - ax) / dx
    t1 = (0 - ax) / dx
    g.strich(Pfad(ax + dx * t0, ay + dy * t0).linie(ax + dx * t1, ay + dy * t1), st, a=SENKRECHT, e=SENKRECHT)
    return g.fertig(P.so, W, P.sg)


@z("two")
def _two(P, y0=0.0, H=None):
    g = G(P); W = P.w(ZB); H = H or P.cap; L, Rr = P.hx, W - P.hx
    B, T = y0 + P.hy, y0 + H - P.hy
    ya = y0 + 0.60 * H
    sp = 2.0 * P.hy
    r1 = P.r((T - ya) * 0.62)
    r2 = max(4.0, min(0.7 * P.rc, (T - ya) - r1 - 2))
    g.zug([(P.w(0.8), T), (Rr, T, r1), (Rr, ya, r2), (sp, B), (W, B)])
    return g.fertig(P.so, W, P.so)


@z("three")
def _three(P, y0=0.0, H=None):
    g = G(P); W = P.w(ZB); H = H or P.cap; L, Rr = P.hx, W - P.hx
    B, T = y0 + P.hy, y0 + H - P.hy
    ym = y0 + 0.52 * H
    r1 = P.r((T - ym) / 2 - 1); r2 = P.r((ym - B) / 2 - 1)
    xm = W * 0.36
    g.zug([(P.w(0.6), T), (Rr - P.w(0.8), T, r1), (Rr - P.w(0.8), ym, r1), (xm, ym)], P.stift_m)
    g.zug([(xm, ym), (Rr, ym, r2), (Rr, B, r2), (0, B)])
    return g.fertig(P.so, W, P.sr)


@z("four")
def _four(P, y0=0.0, H=None):
    g = G(P); W = P.w(ZB + 0.5); H = H or P.cap; L = P.hx
    yb = y0 + 0.27 * H
    xr = W - P.w(2.6) - P.hx
    g.zug([(L, y0 + H), (L, yb), (W, yb)])
    g.strich(Pfad(xr, y0).v(y0 + H))
    return g.fertig(P.sg * 0.9, W, P.so)


@z("five")
def _five(P, y0=0.0, H=None):
    g = G(P); W = P.w(ZB); H = H or P.cap; L, Rr = P.hx, W - P.hx
    B, T = y0 + P.hy, y0 + H - P.hy
    ym = y0 + 0.58 * H
    r = P.r((ym - B) / 2 - 1)
    g.zug([(W - P.w(0.6), T), (L, T), (L, ym), (Rr, ym, r), (Rr, B, r), (0, B)])
    return g.fertig(P.sr, W, P.sr)


@z("six")
def _six(P, y0=0.0, H=None):
    g = G(P); W = P.w(ZB); H = H or P.cap; L, Rr = P.hx, W - P.hx
    B, T = y0 + P.hy, y0 + H - P.hy
    ym = y0 + 0.57 * H
    r = P.r((ym - B) / 2 - 1)
    g.zug([(W - P.w(0.8), T), (L, T, P.rc), (L, B, r), (Rr, B, r), (Rr, ym, r), (L, ym)])
    return g.fertig(P.sr, W, P.sr)


@z("seven")
def _seven(P, y0=0.0, H=None):
    g = G(P); W = P.w(ZB - 0.5); H = H or P.cap
    T = y0 + H - P.hy
    sp = 1.9 * P.hy
    g.zug([(0, T), (W - sp, T), (W * 0.30, y0)], e=WAAGERECHT)
    return g.fertig(P.so, W, P.so * 0.5)


@z("eight")
def _eight(P, y0=0.0, H=None):
    g = G(P); W = P.w(ZB); H = H or P.cap; L, Rr = P.hx, W - P.hx
    B, T = y0 + P.hy, y0 + H - P.hy
    ym = y0 + 0.52 * H
    e = P.w(0.9)
    r1 = P.r((T - ym) / 2 - 1); r2 = P.r((ym - B) / 2 - 1)
    g.zug([(L + e, ym, r1), (Rr - e, ym, r1), (Rr - e, T, r1), (L + e, T, r1)], P.stift_m, zu=True)
    g.zug([(L, B, r2), (Rr, B, r2), (Rr, ym, r2), (L, ym, r2)], zu=True)
    return g.fertig(P.sr, W, P.sr)


@z("nine")
def _nine(P, y0=0.0, H=None):
    g = G(P); W = P.w(ZB); H = H or P.cap; L, Rr = P.hx, W - P.hx
    B, T = y0 + P.hy, y0 + H - P.hy
    ym = y0 + 0.43 * H
    r = P.r((T - ym) / 2 - 1)
    g.zug([(P.w(0.8), B), (Rr, B, P.rc), (Rr, T, r), (L, T, r), (L, ym, r), (Rr, ym)])
    return g.fertig(P.sr, W, P.sr)


# =============================================================== Sonderformen
@z("germandbls")
def _eszett(P):
    g = G(P); W = P.w(16.5); L, Rr, B, T = kasten(P, W, P.asc)
    ym = P.xh - P.hy * P.mitte
    e = P.w(1.6)
    r1 = P.r((T - ym) / 2 - 1); r2 = P.r((ym - B) / 2 - 1)
    xm = W * 0.50
    g.zug([(L, 0), (L, T, P.r(Rr - e - L - r1 - 2)), (Rr - e, T, r1), (Rr - e, ym, r1), (xm, ym)], P.stift_m)
    g.zug([(xm, ym), (Rr, ym, r2), (Rr, B, r2), (W * 0.40, B)])
    return g.fertig(P.sg, W, P.sr)


@z("question")
def _question(P):
    g = G(P); W = P.w(15); L, Rr, B, T = kasten(P, W, P.cap)
    ym = 0.42 * P.cap
    ys = 0.27 * P.cap
    xm = W * 0.48
    r = P.r((T - ym) / 2 - 1)
    g.zug([(P.w(0.4), T), (Rr, T, r), (Rr, ym, r), (xm, ym, min(r, (ym - ys) * 0.6, (Rr - xm) * 0.5)), (xm, ys)])
    g.flaeche(P.punkt(xm, 0))
    return g.fertig(P.so, W, P.sr)


@z("ampersand")
def _ampersand(P):
    g = G(P); W = P.w(21); L, Rr, B, T = kasten(P, W, P.cap)
    # konstruierte Et-Form: oben ein schmaler offener Bogen, unten ein Bauch, dessen
    # rechter Stamm den verlängerten Mittelbalken kreuzt
    ym = 0.52 * P.cap
    rb = W - P.w(4.6) - P.hx
    lu = L + P.w(1.7)
    r1 = P.r((T - ym) / 2 - 1); r2 = P.r((ym - B) / 2 - 1)
    g.zug([(rb - P.w(0.6), T), (lu, T, r1), (lu, ym, r1), (W * 0.45, ym)], P.stift_m)
    g.zug([(W, ym), (L, ym, r2), (L, B, r2), (rb, B, r2), (rb, 0.70 * P.cap)])
    return g.fertig(P.sr, W, P.so)


@z("eth")
def _eth(P):
    g = G(P); W = P.w(16.5); L, Rr, B, T = kasten(P, W, P.xh)
    g.zug([(L, B, P.rc), (Rr, B, P.rc), (Rr, T, P.rc), (L, T, P.rc)], zu=True)
    Ta = P.asc - P.hy
    g.zug([(Rr, 0.5 * P.xh), (Rr, Ta, P.rc), (P.w(3.0), Ta)])
    ym = (P.xh + P.asc) / 2.0 + P.hy * 0.2
    g.strich(Pfad(Rr - P.w(3.2), ym - P.u * 1.3).linie(Rr + P.w(2.4), ym + P.u * 0.5), P.stift.mal(0.70), a=SENKRECHT, e=SENKRECHT)
    return g.fertig(P.sr, W, P.sr)


@z("Thorn")
def _Thorn(P):
    g = G(P); W = P.w(19); L, Rr, B, T = kasten(P, W, P.cap)
    y1, y2 = 0.22 * P.cap, 0.78 * P.cap
    r = P.r((y2 - y1) / 2 - 2)
    g.strich(Pfad(L, 0).v(P.cap))
    g.zug([(L, y2), (Rr, y2, r), (Rr, y1, r), (L, y1)])
    return g.fertig(P.sg, W, P.sr * 0.8)


@z("thorn")
def _thorn(P):
    g = G(P); W = P.w(16); L, Rr, B, T = kasten(P, W, P.xh)
    g.strich(Pfad(L, P.desc).v(P.asc))
    g.zug([(L, T), (Rr, T, P.rc), (Rr, B, P.rc), (L, B)])
    return g.fertig(P.sg, W, P.sr)


@z("eng")
def _eng(P):
    g = G(P); W = P.w(15.5); L, Rr, B, T = kasten(P, W, P.xh)
    yd = P.desc + P.hy
    g.zug([(L, 0), (L, T), (Rr, T, P.rc), (Rr, yd, P.r(-yd - P.hy)), (W * 0.42, yd)])
    return g.fertig(P.sg, W, P.sg)


@z("Eng")
def _Eng(P):
    g = G(P); W = P.w(20); L, Rr, B, T = kasten(P, W, P.cap)
    yd = P.desc * 0.86 + P.hy
    g.zug([(L, 0), (L, T, P.rc), (Rr, T, P.rc), (Rr, yd, P.r(-yd - P.hy)), (W * 0.50, yd)])
    return g.fertig(P.sg, W, P.sg)


@z("uni1E9E")
def _Eszett(P):
    g = G(P); W = P.w(20.5); L, Rr, B, T = kasten(P, W, P.cap)
    ym = 0.50 * P.cap
    e = P.w(2.0)
    xm = W * 0.48
    sp = 1.25 * P.hy
    g.zug([(L, 0), (L, T, P.rc), (Rr - e - sp, T), (xm, ym)], e=WAAGERECHT)
    yo = ym - P.hy * P.mitte
    r2 = P.r((yo - B) / 2 - 1)
    g.zug([(xm - P.hx * 0.6, yo), (Rr, yo, r2), (Rr, B, r2), (W * 0.36, B)], P.stift_m)
    return g.fertig(P.sg, W, P.sr)


@z("AE")
def _AE(P):
    g = G(P); W = P.w(29); L, Rr, B, T = kasten(P, W, P.cap)
    xs = P.w(14.5)
    g.zug([(L, 0), (L, T, P.rc), (xs, T)])
    g.zug([(W, T), (xs, T), (xs, B), (W, B)])
    g.strich(Pfad(L, 0.47 * P.cap).h(W - P.w(1.6)), P.stift_m)
    g.ank("top", xs + P.w(4), P.cap)
    return g.fertig(P.sg, W, P.so)


@z("OE")
def _OE(P):
    g = G(P); W = P.w(30); L, Rr, B, T = kasten(P, W, P.cap)
    xs = P.w(15.5)
    g.zug([(xs, B), (xs, T), (L, T, P.rc), (L, B, P.rc)], zu=True)
    g.zug([(W, T), (xs, T), (xs, B), (W, B)])
    g.strich(Pfad(xs, 0.5 * P.cap).h(W - P.w(1.6)), P.stift_m)
    return g.fertig(P.sr, W, P.so)


@z("ae")
def _ae(P):
    g = G(P); st = P.stift_3; W = P.w(26.5); L, Rr, B, T = kasten(P, W, P.xh, st)
    xs = P.w(13.2)
    ym = 0.56 * P.xh
    g.zug([(P.w(1.4), T), (xs, T), (xs, B)], st)
    rb = P.r((ym - B) / 2 - 1)
    g.zug([(xs, ym), (L, ym, rb), (L, B, rb), (xs, B)], st)
    ye = 0.5 * P.xh
    g.zug([(xs, ye), (Rr, ye), (Rr, T, P.r(T - ye - 2)), (xs, T)], st)
    g.zug([(xs, T), (xs, B), (W - P.w(0.3), B)], st)
    g.ank("top", W * 0.5, P.xh)
    return g.fertig(P.sr, W, P.so * 1.2)


@z("oe")
def _oe(P):
    g = G(P); st = P.stift_3; W = P.w(28.5); L, Rr, B, T = kasten(P, W, P.xh, st)
    xs = P.w(14.6)
    r = P.r((T - B) / 2 - 1)
    g.zug([(xs, B), (xs, T), (L, T, r), (L, B, r)], st, zu=True)
    ye = 0.5 * P.xh
    g.zug([(xs, ye), (Rr, ye), (Rr, T, P.r(T - ye - 2)), (xs, T)], st)
    g.zug([(xs, T), (xs, B), (W - P.w(0.3), B)], st)
    return g.fertig(P.sr, W, P.so * 1.2)


@z("percent")
def _percent(P):
    return _prozent(P, 1)


@z("perthousand")
def _perthousand(P):
    return _prozent(P, 2)


def _prozent(P, unten):
    from baukasten.zeichen import klein_param
    g = G(P)
    Pk = klein_param(P, 0.56)
    n = R["zero"](Pk)
    wn = n.koerper[1] - n.koerper[0]
    dy = P.cap - Pk.cap
    g.einfuegen(n, -n.koerper[0], dy)
    st = P.stift_d.mal(interp(P.gewicht, {200: 0.95, 400: 0.82, 700: 0.70, 900: 0.62}))
    bs = P.cap * 0.50
    x0 = wn * 0.55
    h = halbbreite(st, (x0, 0), (x0 + bs, P.cap))
    g.strich(Pfad(x0 + h, 0).linie(x0 + bs + h, P.cap), st, a=WAAGERECHT, e=WAAGERECHT)
    x = x0 + bs + 2 * h - wn * 0.45
    for i in range(unten):
        g.einfuegen(n, x - n.koerper[0], 0)
        x += wn + Pk.sr * 1.2
    W = x - Pk.sr * 1.2
    return g.fertig(P.sr, W, P.sr)


@z("O.ss01")
def _O_zeitmarke(P):
    """Stilvariante ss01: O mit Zeitmarke (12-Uhr-Strich) wie in der Wortmarke."""
    g = _O(P)
    x0, x1 = g.koerper
    g.strich(Pfad((x0 + x1) / 2.0, 0.78 * P.cap).v(0.58 * P.cap), P.stift.mal(0.61))
    return g
