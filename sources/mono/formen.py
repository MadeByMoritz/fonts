# Author: Moritz
# Moritz Code: die dicktengleiche Schrift für Code, Terminal und Kennungen.
# Sie baut auf Moritz Beat auf, ist aber leichter und technischer: Jedes Zeichen steht in
# derselben Zelle (DICKTE), die Striche sind dünner (Regular wie Moritz Beat Light), die
# Rundungen etwas eckiger gespannt. Breite Zeichen werden schmaler, schmale breiter gezogen
# (siehe bau.py). Eigene Formen bekommen die Zeichen, die sonst als einzelner Strich in der
# Zelle stünden oder verwechselt würden: i, j, l, I, 1, r, f, t tragen Füße, Fahnen oder
# breitere Arme, die Null ist durchgestrichen.
from baukasten.geometrie import Pfad, Stift, KREIS, ellipse, ellpunkt
from baukasten.rezept import Rezepte, interp
from text import formen as T

DICKTE = 600.0

MASTER = [200, 400, 700]
STANDARD = 400
INSTANZEN = T.INSTANZEN

# Stammstärke: durchweg leichter als Moritz Beat. Regular entspricht Moritz Beat Light (59),
# Bold liegt zwischen Medium und SemiBold – m, w, M und W müssen in die Zelle passen.
STAMM = {200: 34, 400: 60, 700: 106}
SPANNUNG = 0.66       # Bögen eckiger gespannt als in Moritz Beat (0,60): technischer Ton


class Param(T.Param):
    """Maße wie Moritz Beat. zug < 1 bedeutet: Das Zeichen wird nach dem Zeichnen waagerecht
    auf diesen Anteil zusammengeschoben. Damit die Striche danach ihre Stärke behalten, ist
    der Stift hier vorab waagerecht um 1/zug breiter."""

    def __init__(self, gewicht, m=1.0, sf=None, zug=1.0, duenn=1.0):
        T.Param.__init__(self, gewicht, m, sf)
        self.zug, self.duenn = zug, duenn
        self.familie = "text"                      # Rundungen und Punktform wie Moritz Beat
        self.c_breite = 468.0                      # das c von Moritz Code bleibt, wie es ist (Moritz Beat ab 1.3 breiter)
        alt = self.hx
        vs = self.vx / alt
        verh = self.hy / alt
        stamm = interp(gewicht, STAMM) * duenn
        hx = stamm / 2.0 * (m if sf is None else sf)
        self.pg = self.pg * hx / alt               # Punktgröße folgt der echten Stammstärke
        self.hx, self.hy = hx / zug, hx * verh
        self.stift = Stift(self.hx, self.hy)
        self.stift_v = self.stift.mal(vs)
        self.vx, self.vy = self.stift_v.hx, self.stift_v.hy
        self.rho = self.rho * hx / alt
        self.k = SPANNUNG
        self.kf = self.k / KREIS

    def klein(self, m, sf):
        return Param(self.gewicht, m, sf, self.zug, self.duenn)

    def punkt(self, cx, y0, d=None):
        """Punkt: vorab breiter, damit er nach dem Zusammenschieben rund ist."""
        d = self.pg if d is None else d
        return ellipse(cx, y0 + d / 2.0, d / 2.0 / self.zug, d / 2.0, 0.62)


R = Rezepte(T.R)       # Ausgangspunkt: alle Rezepte von Moritz Beat
z = R.z
G = T.G


# =============================================================== eigene Formen
# In Moritz Beat sind i, j, l, I und 1 einzelne Striche und r, f, t schmal. In der Zelle
# stünden sie verloren da; hier tragen sie Fahne und Fuß oder breitere Arme.
def _balken(P, st=None):
    st = st or P.stift
    return Stift(st.hx, st.hy * 0.94)


def _i_form(P, punkt):
    g = G(P); st = P.stift; W = P.w(400); sb = _balken(P)
    xs = W * 0.52
    g.strich(Pfad(W * 0.10, P.xh - sb.hy).h(xs), sb)          # Fahne links oben
    g.strich(Pfad(xs, 0).v(P.xh))
    g.strich(Pfad(0, sb.hy).h(W), sb)                         # Fuß
    if punkt:
        g.flaeche(T.ipunkt(P, xs))
    g.merk["stamm"] = xs
    g.ank("top", xs, P.xh); g.ank("bottom", xs, 0)
    return g.fertig(P.so, W, P.so)


@z("i")
def _i(P):
    g = _i_form(P, True)
    del g.anker["top"]
    return g


@z("dotlessi")
def _dotlessi(P):
    return _i_form(P, False)


def _j_form(P, punkt):
    g = G(P); st = P.stift; W = P.w(400); sb = _balken(P)
    xr = W * 0.68
    g.strich(Pfad(W * 0.20, P.xh - sb.hy).h(xr), sb)          # Fahne links oben
    yd = P.desc + st.hy
    ry = P.xh * 0.30
    xm = xr - W * 0.36
    p = Pfad(xr, P.xh).v(yd + ry).bogen(xm, yd, "v", P.k)
    p.ell(xm, yd + ry, xm - st.hx * 0.2, ry, 270, 226, P.kf, s=0.88)
    g.strich(p)
    if punkt:
        g.flaeche(T.ipunkt(P, xr))
    g.ank("top", xr, P.xh)
    return g.fertig(P.so, W, P.so)


@z("j")
def _j(P):
    g = _j_form(P, True)
    del g.anker["top"]
    return g


@z("uni0237")
def _dotlessj(P):
    return _j_form(P, False)


@z("l")
def _l(P):
    g = G(P); st = P.stift; W = P.w(410); sb = _balken(P)
    xs = W * 0.44
    g.strich(Pfad(W * 0.04, P.asc - sb.hy).h(xs), sb)         # Fahne links oben
    yb = st.hy - P.os * 0.5
    r = (W - xs) * 0.62
    g.strich(Pfad(xs, P.asc).v(yb + r * 1.1).bogen(xs + r, yb, "v", P.k).h(W))
    g.merk["stamm"] = xs
    g.ank("top", xs, P.asc); g.ank("bottom", xs, 0)
    return g.fertig(P.so, W, P.so)


@z("I")
def _I(P):
    g = G(P); st = P.stift_v; W = P.w(430); sb = _balken(P, st)
    g.strich(Pfad(W / 2.0, 0).v(P.cap), st)
    g.strich(Pfad(0, P.cap - sb.hy).h(W), sb)
    g.strich(Pfad(0, sb.hy).h(W), sb)
    return g.fertig(P.so, W, P.so)


@z("one")
def _one(P, y0=0.0, H=None):
    g = T.R["one"](P, y0=y0, H=H)                             # die 1 von Moritz Beat, dazu ein Fuß
    st = P.stift_v; sb = _balken(P, st)
    x0, x1 = g.koerper
    xr = x1 - st.hx
    halb = P.w(200)
    g.strich(Pfad(xr - halb, y0 + sb.hy).h(xr + halb), sb)
    return g.fertig(P.so, x1 - x0, P.so)


@z("r")
def _r(P):
    g = G(P); st = P.stift; W = P.w(440); sb = _balken(P)
    xs = W * 0.30
    g.strich(Pfad(W * 0.02, P.xh - sb.hy).h(xs), sb)          # Fahne links oben
    g.strich(Pfad(xs, 0).v(P.xh))
    g.strich(Pfad(0, sb.hy).h(W * 0.64), sb)                  # Fuß
    xa = xs + st.hx * 0.05
    yt = P.xh + P.os - st.hy
    xt = xs + (W - xs) * 0.60
    p = Pfad(xa, P.xh * 0.60, s=P.jt).bogen(xt, yt, "v", P.k, s=1.0)
    ex, ey = W - st.hx * 0.25, yt - st.hy * 0.42
    p.kurve((xt + (ex - xt) * 0.5, yt), (ex - (ex - xt) * 0.3, ey + (yt - ey) * 0.55), (ex, ey))
    g.strich(p)
    g.ank("top", W * 0.55, P.xh); g.ank("bottom", xs, 0)
    return g.fertig(P.so, W, P.so)


@z("f")
def _f(P, balken=True):
    g = G(P); st = P.stift; W = P.w(470); sb = _balken(P)
    xs = W * 0.36
    yt = P.asc + P.os * 0.5 - st.hy
    rx = (W - xs) * 0.50
    ry = min(rx * 1.2, (yt - P.xh) * 0.80)
    rxr = max(W - st.hx * 0.25 - xs - rx, st.hx * 1.3)
    p = Pfad(*ellpunkt(xs + rx, yt - ry, rxr, ry, 36), s=0.86).ell(xs + rx, yt - ry, rxr, ry, 36, 90, P.kf)
    p.bogen(xs, yt - ry, "h", P.k).v(0)
    g.strich(p)
    if balken:
        g.strich(Pfad(0, P.xh - sb.hy).h(W * 0.90), sb)
    g.strich(Pfad(xs - W * 0.30, sb.hy).h(xs + W * 0.30), sb)   # Fuß
    g.merk["stamm"] = xs
    g.ank("top", xs + rx * 0.6, P.asc)
    return g.fertig(P.so, W, P.so)


@z("longs")
def _longs(P):
    return _f(P, balken=False)


@z("t")
def _t(P):
    g = G(P); st = P.stift; W = P.w(460); sb = _balken(P)
    xs = W * 0.34
    yb = st.hy - P.os * 0.5
    rx = (W - xs) * 0.50
    ry = min(rx * 1.2, P.xh * 0.42)
    p = Pfad(xs, P.xh + (P.asc - P.xh) * 0.62).v(yb + ry).bogen(xs + rx, yb, "v", P.k)
    p.ell(xs + rx, yb + ry, max(W - st.hx * 0.3 - xs - rx, st.hx * 1.3), ry, 270, 320, P.kf, s=0.86)
    g.strich(p)
    g.strich(Pfad(0, P.xh - sb.hy).h(W * 0.94), sb)
    g.merk["stamm"] = xs
    g.ank("bottom", xs + rx * 0.5, 0)
    return g.fertig(P.so, W, P.so)


# Die Null trägt immer den Schrägstrich: In der Zelle sind O und 0 sonst kaum zu unterscheiden.
@z("zero")
def _zero(P, y0=0.0, H=None, R_familie=None):
    from baukasten import zeichen
    rez = dict(R_familie or R)
    rez["zero"] = T.R["zero"]                    # die offene Null von Moritz Beat als Grundform
    return zeichen.R["zero.zero"](P, R_familie=rez, y0=y0, H=H)
