# Author: Moritz
# Moritz Beat (Text): Parameter und Rezepte der Buchstaben und Ziffern.
# Baukasten: Skelettlinien aus Geraden und leicht eckig gespannten Bögen
# (Superellipse statt Kreis), elliptischer Stift mit etwas dünneren Waagerechten,
# weich gerundete Strichenden, ausgedünnte Anschlüsse der Bögen an die Stämme.
import math

import config

from baukasten.geometrie import Pfad, Stift, Kappe, KREIS, ellipse, ellpunkt, vieleck
from baukasten.glyphe import Glyphe, WAAGERECHT, SENKRECHT
from baukasten.rezept import Rezepte, interp, halbbreite

R = Rezepte()
z = R.z

# Master bei 300: Dort liegt die Standardlage des variablen Fonts (Light ist das voreingestellte
# Gewicht, siehe config.TEXT_STANDARD); die Standardlage braucht einen eigenen Master.
INSTANZEN = [("ExtraLight", 200), ("Light", 300), ("Regular", 400), ("Medium", 500),
             ("SemiBold", 600), ("Bold", 700)]
STANDARD = dict(INSTANZEN)[config.TEXT_STANDARD]
MASTER = sorted(set([200, 400, 700, STANDARD]))


class Param:
    def __init__(self, gewicht, m=1.0, sf=None):
        w = self.gewicht = gewicht
        self.m = m
        sf = m if sf is None else sf
        self.cap, self.xh, self.asc, self.desc = 700.0 * m, 520.0 * m, 750.0 * m, -210.0 * m
        stamm = interp(w, {200: 38, 400: 80, 700: 138})
        verh = interp(w, {200: 0.95, 400: 0.89, 700: 0.82})
        self.hx = stamm / 2.0 * sf
        self.hy = self.hx * verh
        self.stift = Stift(self.hx, self.hy)
        vs = interp(w, {200: 1.04, 400: 1.07, 700: 1.08})
        self.stift_v = self.stift.mal(vs)                       # Versalien
        self.vx, self.vy = self.stift_v.hx, self.stift_v.hy
        self.diag = interp(w, {200: 1.0, 400: 0.97, 700: 0.92})
        self.jt = interp(w, {200: 0.90, 400: 0.74, 700: 0.58})  # Ausdünnung der Anschlüsse
        self.os = interp(w, {200: 9, 400: 11, 700: 12}) * m     # Überhang der Rundungen
        self.k = 0.60                                           # Spannung der Bögen
        self.kf = self.k / KREIS
        self.rho = interp(w, {200: 5, 400: 11, 700: 17}) * sf
        self.weich = True
        self.wd = interp(w, {200: 0.955, 400: 1.0, 700: 1.075})
        self.sg = interp(w, {200: 80, 400: 68, 700: 50}) * m    # Vorbreite gerader Stämme
        self.sr = interp(w, {200: 52, 400: 40, 700: 27}) * m    # runde Seiten
        self.so = self.sr * 0.6                                 # offene Seiten
        self.sd = interp(w, {200: 20, 400: 14, 700: 8}) * m     # Schrägen
        self.schraeg = 0.0
        self.pg = 2 * self.hx * interp(w, {200: 1.62, 400: 1.30, 700: 1.14})   # Punktgröße
        self.familie = "text"
        self.tab = 548.0 * m * self.wd + 2 * self.sr * 1.05      # Dickte der Tabellenziffern
        self.c_breite = 490.0                                   # Breite des c (bis Version 1.2.1: 468)

    def w(self, n):
        """Breite: n in Einheiten des Regular-Schnitts, mit Breitenfaktor."""
        return n * self.m * self.wd

    def punkt(self, cx, y0, d=None):
        """Punktform der Familie: leicht eckig gespannter Kreis."""
        d = self.pg if d is None else d
        return ellipse(cx, y0 + d / 2.0, d / 2.0, d / 2.0, 0.62)

    def klein(self, m, sf):
        return Param(self.gewicht, m, sf)


def G(P):
    return Glyphe(P)


def teile_zeichnen(g, teile, f=None):
    """teile: Liste (Pfad, Stift, Anfangskappe, Endkappe). f bildet Punkte ab."""
    for pf, st, a, e in teile:
        if f:
            pf = pf.transformiert(f)
        g.strich(pf, st, a, e)


def hbd(st, p0, p1):
    return halbbreite(st, p0, p1)


def schraege(g, st, p0, p1, a=WAAGERECHT, e=WAAGERECHT):
    g.strich(Pfad(*p0).linie(*p1), st, a=a, e=e)


def oval(xl, xr, yb, yt, k, xm=None):
    xm = (xl + xr) / 2.0 if xm is None else xm
    ym = (yb + yt) / 2.0
    return (Pfad(xr, ym).bogen(xm, yt, "v", k).bogen(xl, ym, "h", k)
            .bogen(xm, yb, "v", k).bogen(xr, ym, "h", k).schliesse())


# =============================================================== Kleinbuchstaben
def n_bogen(P, x0, W, H, st=None, tief=0.60, y_fuss=0.0):
    """Bogen von n, h, m: beginnt ausgedünnt im Stamm bei x0, läuft über die
    Schulter in den rechten Stamm bis zur Grundlinie. W = Außenbreite ab x0."""
    st = st or P.stift
    xa = x0 + st.hx * 1.05
    xr = x0 + W - st.hx
    yt = H + P.os - st.hy
    xt = xa + (xr - xa) * 0.50
    ya = H * tief
    ys = yt - (xr - xt) * 1.02
    p = Pfad(xa, ya, s=P.jt).bogen(xt, yt, "v", P.k, s=1.0).bogen(xr, ys, "h", P.k).v(y_fuss)
    return p


@z("n")
def _n(P):
    g = G(P); W = P.w(500)
    g.strich(Pfad(P.hx, 0).v(P.xh))
    g.strich(n_bogen(P, 0, W, P.xh))
    return g.fertig(P.sg, W, P.sg * 0.92)


@z("h")
def _h(P):
    g = G(P); W = P.w(500)
    g.strich(Pfad(P.hx, 0).v(P.asc))
    g.strich(n_bogen(P, 0, W, P.xh))
    g.ank("top", P.hx, P.asc)
    return g.fertig(P.sg, W, P.sg * 0.92)


@z("m")
def _m(P):
    g = G(P); W = P.w(782); wb = (W + 2 * P.hx) / 2.0
    g.strich(Pfad(P.hx, 0).v(P.xh))
    g.strich(n_bogen(P, 0, wb, P.xh))
    g.strich(n_bogen(P, wb - 2 * P.hx, wb, P.xh))
    return g.fertig(P.sg, W, P.sg * 0.92)


@z("u")
def _u(P):
    g = G(P); W = P.w(496)
    f = lambda p: (W - p[0], P.xh - p[1])
    g.strich(Pfad(P.hx, 0).v(P.xh).transformiert(f))
    g.strich(n_bogen(P, 0, W, P.xh).transformiert(f))
    return g.fertig(P.sg * 0.92, W, P.sg)


@z("r")
def _r(P):
    g = G(P); W = P.w(318); st = P.stift
    g.strich(Pfad(P.hx, 0).v(P.xh))
    xa = st.hx * 1.05
    yt = P.xh + P.os - st.hy
    xt = W * 0.74
    p = Pfad(xa, P.xh * 0.60, s=P.jt).bogen(xt, yt, "v", P.k, s=1.0)
    # kurzer Auslauf nach rechts unten
    ex, ey = W - st.hx * 0.25, yt - st.hy * 0.42
    p.kurve((xt + (ex - xt) * 0.5, yt), (ex - (ex - xt) * 0.3, ey + (yt - ey) * 0.55), (ex, ey))
    g.strich(p)
    g.ank("top", W * 0.52, P.xh); g.ank("bottom", P.hx, 0)
    return g.fertig(P.sg, W, P.so * 0.5)


def bauch(P, x0, W, y0, H, st=None, ja=0.64, jb=0.36):
    """Bauch von b (gespiegelt d, p, q): beginnt und endet ausgedünnt im Stamm."""
    st = st or P.stift
    xa = x0 + st.hx * 1.05
    xr = x0 + W - st.hx
    yt = y0 + H + P.os - st.hy
    yb = y0 - P.os + st.hy
    xt = xa + (xr - xa) * 0.50
    ym = y0 + H / 2.0
    return (Pfad(xa, y0 + H * ja, s=P.jt).bogen(xt, yt, "v", P.k).bogen(xr, ym, "h", P.k)
            .bogen(xt, yb, "v", P.k).bogen(xa, y0 + H * jb, "h", P.k, s=P.jt))


def _bdpq(P, spiegeln, unten):
    g = G(P); W = P.w(532)
    f = (lambda p: (W - p[0], p[1])) if spiegeln else (lambda p: p)
    if unten:
        g.strich(Pfad(P.hx, P.desc).v(P.xh).transformiert(f))
    else:
        g.strich(Pfad(P.hx, 0).v(P.asc).transformiert(f))
    g.strich(bauch(P, 0, W, 0, P.xh).transformiert(f))
    if spiegeln:
        return g.fertig(P.sr, W, P.sg)
    return g.fertig(P.sg, W, P.sr)


@z("b")
def _b(P):
    return _bdpq(P, False, False)


@z("d")
def _d(P):
    return _bdpq(P, True, False)


@z("p")
def _p(P):
    return _bdpq(P, False, True)


@z("q")
def _q(P):
    return _bdpq(P, True, True)


@z("o")
def _o(P):
    g = G(P); W = P.w(540); st = P.stift
    g.strich(oval(st.hx, W - st.hx, -P.os + st.hy, P.xh + P.os - st.hy, P.k))
    return g.fertig(P.sr, W, P.sr)


def c_pfad(P, W, H, st, w_oben=42.0, w_unten=-42.0, y0=0.0, xr=None):
    """Offene Rundform (c, C, Teile von G, e): von der oberen Endung gegen den
    Uhrzeigersinn zur unteren. Winkel der Endungen in Grad ab der Waagerechten."""
    xl = st.hx
    xr = (W - st.hx * 0.9) if xr is None else xr
    yt, yb = y0 + H + P.os - st.hy, y0 - P.os + st.hy
    xm = (xl + xr) / 2.0 + W * 0.02
    ym = y0 + H / 2.0
    rx, ry = xr - xm, yt - ym
    p = Pfad(*ellpunkt(xm, ym, rx, ry, w_oben))
    p.ell(xm, ym, rx, ry, w_oben, 90, P.kf)
    p.bogen(xl, ym, "h", P.k).bogen(xm, yb, "v", P.k)
    p.ell(xm, ym, rx, yt - ym, 270, 360 + w_unten, P.kf)
    return p


@z("c")
def _c(P):
    g = G(P); W = P.w(P.c_breite)
    g.strich(c_pfad(P, W, P.xh, P.stift))
    return g.fertig(P.sr, W, P.so)


@z("e")
def _e(P):
    g = G(P); W = P.w(512); st = P.stift
    xl, xr = st.hx, W - st.hx
    yt, yb = P.xh + P.os - st.hy, -P.os + st.hy
    xm = W / 2.0
    ym = P.xh / 2.0
    sb = Stift(st.hx, st.hy * 0.92)
    ybar = P.xh * 0.50
    p = Pfad(xr, ybar - sb.hy).bogen(xm, yt, "v", P.k).bogen(xl, ym, "h", P.k).bogen(xm + W * 0.02, yb, "v", P.k)
    rx = xr - st.hx * 0.1 - xm
    p.ell(xm + W * 0.02, ym, rx, ym - yb, 270, 322, P.kf)
    g.strich(p)
    g.strich(Pfad(xl, ybar).h(xr), sb)
    return g.fertig(P.sr, W, P.sr * 0.85)


@z("a")
def _a(P):
    g = G(P); W = P.w(474); st = P.stift
    xr = W - st.hx
    yt, yb = P.xh + P.os - st.hy, -P.os + st.hy
    xt = W * 0.47
    # Dach: Endung links oben, Schulter, Stamm
    rx, ry = xt - st.hx * 1.25, P.xh * 0.30
    yc = yt - ry
    p = Pfad(*ellpunkt(xt, yc, rx, ry, 152)).ell(xt, yc, rx, ry, 152, 90, P.kf)
    p.bogen(xr, yt - (xr - xt) * 1.0, "h", P.k).v(0)
    g.strich(p)
    # Bauch
    ybt = P.xh * 0.585
    xl = st.hx
    ybm = (ybt + yb) / 2.0 - P.xh * 0.01
    xbm = (xl + xr) / 2.0 - W * 0.03
    sb = Stift(st.hx, st.hy * 0.94)
    # Der Bauch läuft oben als gerader Balken in voller Stärke in den Stamm: Ober- und Unterkante
    # bleiben waagerecht, ohne Verjüngung und ohne Knick.
    q = Pfad(xr, ybt).h(xr - (xr - xl) * 0.34).bogen(xl, ybm, "h", P.k)
    q.bogen(xbm, yb, "v", P.k).bogen(xr, P.xh * 0.27, "h", P.k, s=P.jt)
    g.strich(q, sb)
    return g.fertig(P.sr * 0.95, W, P.sg)


@z("s")
def _s(P, W=None, H=None, st=None):
    g = G(P)
    W = W or P.w(430); H = H or P.xh; st = st or P.stift
    _s_form(g, P, W, H, st)
    return g.fertig(P.sr * 0.85, W, P.sr * 0.85)


def _klothoide(theta, u1, n=120):
    """Punkt und Richtung einer Kurve der Länge 1, die senkrecht nach unten beginnt und deren
    Krümmung gleichmäßig auf null abnimmt (Gesamtdrehung theta nach links). u1 = Anteil der Länge."""
    x = y = 0.0
    m = max(6, int(n * u1))
    du = u1 / m
    for i in range(m):
        u = (i + 0.5) * du
        psi = -math.pi / 2.0 + 2.0 * theta * (u - u * u / 2.0)
        x += math.cos(psi) * du
        y += math.sin(psi) * du
    psi = -math.pi / 2.0 + 2.0 * theta * (u1 - u1 * u1 / 2.0)
    return (x, y), (math.cos(psi), math.sin(psi))


def _wende(dx, dy, phi):
    """Halbes S-Rückgrat: von der Wende (senkrechte Tangente) in einer Kurve mit gleichmäßig
    abnehmender Krümmung in eine Gerade der Neigung phi. dx, dy = Weg bis zur Mitte.
    Liefert (Länge der Kurve, Länge der Geraden, Radius an der Wende)."""
    theta = math.pi / 2.0 - phi
    (fx, fy), _ = _klothoide(theta, 1.0)
    fy = -fy
    c, sn = math.cos(phi), math.sin(phi)
    det = fx * sn - fy * c
    l1 = (dx * sn - dy * c) / det
    l2 = (fx * dy - fy * dx) / det
    return l1, l2, l1 / (2.0 * theta)


def _wende_flach(dx, dy):
    """Kleinste Neigung der Mitte: die Kurve reicht dann von der Wende bis zur Mitte,
    die Gerade hat die Länge null. Flacher geht es ohne Ausschlag nicht."""
    lo, hi = math.radians(0.5), math.radians(50)
    for _ in range(40):
        mi = (lo + hi) / 2.0
        if _wende(dx, dy, mi)[1] < 0:
            lo = mi
        else:
            hi = mi
    return hi


def _s_form(g, P, W, H, st, y0=0.0):
    """S-Form. Das Rückgrat verlässt jede Wende in einer Kurve, deren Krümmung gleichmäßig
    auf null abnimmt, und läuft dann als Gerade durch die Mitte. So wechselt der Strich
    ohne Ausschlag und ohne Knick von links oben nach rechts unten."""
    from baukasten.geometrie import _passe
    yt, yb = y0 + H + P.os - st.hy, y0 - P.os + st.hy
    xm = W / 2.0
    xlu, xru = st.hx * 1.12, W - st.hx * 1.25        # oberer Bogen etwas schmaler
    xll, xrl = st.hx * 0.95, W - st.hx * 1.0
    ymid = y0 + H * 0.515
    yu = (yt + ymid) / 2.0 + st.hy * 0.52            # Höhe der linken Wende oben
    yl = (yb + ymid) / 2.0 - st.hy * 0.52            # Höhe der rechten Wende unten
    ryu, ryl = yt - yu, yl - yb
    ks = 0.57
    # Mitte des Rückgrats: auf der Verbindung der beiden Wenden, in der Höhe ymid
    xc = xlu + (xrl - xlu) * (yu - ymid) / (yu - yl)
    du, dl = (xc - xlu, yu - ymid), (xrl - xc, ymid - yl)
    flach = max(_wende_flach(*du), _wende_flach(*dl))
    phi = flach + math.radians(5.0)                  # flachste Lösung hätte keine Gerade; 5 Grad steiler
    sm = interp(P.gewicht, {200: 1.0, 400: 1.03, 700: 1.05})   # Mitte etwas kräftiger: der Stift ist quer schmaler

    def haelfte(d):
        """Zwei Kurvenstücke der Wende in Koordinaten ab der Wende (x zur Mitte, y nach unten negativ)."""
        l1, l2, _ = _wende(d[0], d[1], phi)
        theta = math.pi / 2.0 - phi
        pts = []
        for u in (0.0, 0.25, 0.5, 0.75, 1.0):
            (x, y), t = _klothoide(theta, u) if u > 0 else ((0.0, 0.0), (0.0, -1.0))
            pts.append(((x * l1, y * l1), t))
        out = []
        for i in (0, 2):
            (qa, ta), (m, _), (qb, tb) = pts[i], pts[i + 1], pts[i + 2]
            sehne = math.hypot(qb[0] - qa[0], qb[1] - qa[1])
            h1, h2 = _passe(qa, qb, ta, tb, m, sehne / 3.0, sehne / 3.0, 1.0)
            out.append((h1, h2, qb))
        return out

    p = Pfad(*ellpunkt(xm, yu, xru - xm, ryu, 36)).ell(xm, yu, xru - xm, ryu, 36, 90, ks / KREIS)
    p.bogen(xlu, yu, "h", ks)
    for h1, h2, q in haelfte(du):                    # obere Wende: von links oben zur Mitte
        p.kurve((xlu + h1[0], yu + h1[1]), (xlu + h2[0], yu + h2[1]), (xlu + q[0], yu + q[1]))
    unten = haelfte(dl)                              # untere Wende: punktgespiegelt, rückwärts durchlaufen
    f = lambda v: (xrl - v[0], yl - v[1])
    p.s[-1] = sm
    p.linie(*f(unten[1][2]), s=sm)                   # die Gerade durch die Mitte
    p.kurve(f(unten[1][1]), f(unten[1][0]), f(unten[0][2]))
    p.kurve(f(unten[0][1]), f(unten[0][0]), (xrl, yl))
    p.bogen(xm, yb, "v", ks)
    p.ell(xm, yl, xm - xll, ryl, 270, 216, ks / KREIS)
    g.strich(p, st)


@z("g")
def _g(P):
    g = G(P); W = P.w(532); st = P.stift
    f = lambda p: (W - p[0], p[1])
    g.strich(bauch(P, 0, W, 0, P.xh).transformiert(f))
    xr = W - st.hx
    yd = P.desc + st.hy
    xm = W * 0.47
    ry = P.xh * 0.27
    p = Pfad(xr, P.xh).v(yd + ry).bogen(xm, yd, "v", P.k)
    rx = xm - st.hx * 1.5
    p.ell(xm, yd + ry, rx, ry, 270, 220, P.kf, s=0.9)
    g.strich(p)
    return g.fertig(P.sr, W, P.sg)


def ipunkt(P, cx, st=None, y=None):
    d = P.pg * 0.96
    y = (P.xh + (P.asc - P.xh) * 0.62) if y is None else y
    return P.punkt(cx, y - d / 2.0, d)


@z("dotlessi")
def _dotlessi(P):
    g = G(P); W = 2 * P.hx
    g.strich(Pfad(P.hx, 0).v(P.xh))
    return g.fertig(P.sg, W, P.sg)


@z("i")
def _i(P):
    g = G(P); W = 2 * P.hx
    g.strich(Pfad(P.hx, 0).v(P.xh))
    g.flaeche(ipunkt(P, P.hx))
    return g.fertig(P.sg, W, P.sg)


@z("j")
def _j(P, punkt=True):
    g = G(P); W = P.w(250) + P.hx; st = P.stift
    xr = W - st.hx
    yd = P.desc + st.hy
    ry = P.xh * 0.30
    xm = xr - (W - st.hx * 2) * 0.60
    p = Pfad(xr, P.xh).v(yd + ry).bogen(xm, yd, "v", P.k)
    p.ell(xm, yd + ry, xm - st.hx * 0.4, ry, 270, 226, P.kf, s=0.88)
    g.strich(p)
    if punkt:
        g.flaeche(ipunkt(P, xr))
    g.ank("top", xr, P.xh)
    return g.fertig(-P.w(84), W, P.sg)


@z("uni0237")
def _dotlessj(P):
    return _j(P, punkt=False)


@z("l")
def _l(P):
    g = G(P); st = P.stift; W = P.w(112) + st.hx * 1.5
    yb = st.hy - P.os * 0.5
    rx = W - st.hx * 1.8
    p = Pfad(st.hx, P.asc).v(yb + rx * 1.1).bogen(st.hx + rx, yb, "v", P.k).h(W)
    g.strich(p)
    g.merk["stamm"] = st.hx
    g.ank("top", st.hx, P.asc); g.ank("bottom", st.hx, 0)
    return g.fertig(P.sg, W, P.so * 0.9)


@z("t")
def _t(P):
    g = G(P); st = P.stift; W = P.w(318)
    xs = W * 0.30 + st.hx * 0.3
    yb = st.hy - P.os * 0.5
    rx = (W - xs) * 0.50
    ry = rx * 1.2
    p = Pfad(xs, P.xh + (P.asc - P.xh) * 0.62).v(yb + ry).bogen(xs + rx, yb, "v", P.k)
    p.ell(xs + rx, yb + ry, max(W - st.hx * 0.3 - xs - rx, st.hx * 1.3), ry, 270, 320, P.kf, s=0.86)
    g.strich(p)
    sb = Stift(st.hx, st.hy * 0.94)
    g.strich(Pfad(0, P.xh - sb.hy).h(W - P.w(10)), sb)
    g.merk["stamm"] = xs
    g.ank("bottom", xs + rx * 0.5, 0)
    return g.fertig(P.so, W, P.so)


@z("f")
def _f(P, balken=True):
    g = G(P); st = P.stift; W = P.w(330)
    xs = W * 0.30 + st.hx * 0.3
    yt = P.asc + P.os * 0.5 - st.hy
    rx = (W - xs) * 0.50
    ry = rx * 1.2
    rxr = max(W - st.hx * 0.25 - xs - rx, st.hx * 1.3)
    p = Pfad(*ellpunkt(xs + rx, yt - ry, rxr, ry, 36), s=0.86).ell(xs + rx, yt - ry, rxr, ry, 36, 90, P.kf)
    p.bogen(xs, yt - ry, "h", P.k).v(0)
    g.strich(p)
    sb = Stift(st.hx, st.hy * 0.94)
    if balken:
        g.strich(Pfad(0, P.xh - sb.hy).h(W - P.w(22)), sb)
    g.merk["stamm"] = xs
    g.ank("top", xs + rx * 0.6, P.asc)
    return g.fertig(P.so, W, P.so * 0.3)


@z("longs")
def _longs(P):
    return _f(P, balken=False)


@z("k")
def _k(P, hoch=None):
    g = G(P); st = P.stift; W = P.w(486); sd = st.mal(P.diag)
    g.strich(Pfad(st.hx, 0).v(P.asc if hoch is None else hoch))
    # Arm: von der Stammmitte zur rechten oberen Ecke
    h = st.hx
    y0 = P.xh * 0.33
    for _ in range(3):
        h = hbd(sd, (st.hx, y0), (W - h - P.w(14), P.xh))
    xo = W - h - P.w(14)
    g.strich(Pfad(st.hx, y0).linie(xo, P.xh), sd, e=WAAGERECHT)
    # Bein: vom Arm zur rechten unteren Ecke
    t = 0.40
    bx, by = st.hx + (xo - st.hx) * t, y0 + (P.xh - y0) * t
    h2 = st.hx
    for _ in range(3):
        h2 = hbd(sd, (bx, by), (W - h2, 0))
    g.strich(Pfad(bx - h2 * 0.2, by + st.hy * 0.3).linie(W - h2, 0), sd, e=WAAGERECHT)
    g.ank("top", st.hx, P.asc)
    return g.fertig(P.sg, W, P.sd)


@z("kgreenlandic")
def _kgreenlandic(P):
    return _k(P, hoch=P.xh)


def v_form(g, P, W, H, st, y0=0.0, spitz=0.20):
    h = st.hx
    for _ in range(3):
        h = hbd(st, (h, H), (W / 2, y0))
    d = spitz * h
    schraege(g, st, (h, H), (W / 2 - d, y0))
    schraege(g, st, (W - h, H), (W / 2 + d, y0))
    return h


@z("v")
def _v(P):
    g = G(P); W = P.w(478)
    v_form(g, P, W, P.xh, P.stift.mal(P.diag))
    return g.fertig(P.sd, W, P.sd)


def w_form(g, P, W, H, st):
    h = st.hx
    xa, xb = W * 0.268, W * 0.732
    for _ in range(3):
        h = hbd(st, (h, H), (xa, 0))
    d = 0.16 * h
    schraege(g, st, (h, H), (xa - d, 0))
    schraege(g, st, (W / 2 - d, H), (xa + d, 0))
    schraege(g, st, (W / 2 + d, H), (xb - d, 0))
    schraege(g, st, (W - h, H), (xb + d, 0))


@z("w")
def _w(P):
    g = G(P); W = P.w(724)
    w_form(g, P, W, P.xh, P.stift.mal(P.diag * 0.96))
    return g.fertig(P.sd, W, P.sd)


def x_form(g, P, W, H, st, oben=0.0):
    h = st.hx
    for _ in range(3):
        h = hbd(st, (h + oben, H), (W - h, 0))
    schraege(g, st, (h + oben, H), (W - h, 0))
    schraege(g, st, (W - h - oben, H), (h, 0))


@z("x")
def _x(P):
    g = G(P); W = P.w(470)
    x_form(g, P, W, P.xh, P.stift.mal(P.diag), oben=P.w(8))
    return g.fertig(P.sd, W, P.sd)


@z("y")
def _y(P):
    g = G(P); W = P.w(480); st = P.stift.mal(P.diag)
    h = st.hx
    xa = W * 0.5
    for _ in range(3):
        h = hbd(st, (W - h, P.xh), (xa, 0))
    xo = W - h
    yu = P.desc
    xu = xa - (xo - xa) * (-yu) / P.xh
    schraege(g, st, (xo, P.xh), (xu, yu))
    schraege(g, st, (h, P.xh), (xa, 0))
    return g.fertig(P.sd, W, P.sd)


def deckstueck(g, x0, y0, x1, y1):
    """Rechteck, das eine Schräge im Inneren eines Balkens fortsetzt. So überlappen Schräge und
    Balken, ohne dass die Schräge über das Balkenende hinausragt."""
    g.flaeche(vieleck([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]))


def buendige_schraege(g, sd, p0, p1):
    """Schräge mit waagerechten Schnitten und ohne Eckrundung: Sie endet genau an der Kante
    des Balkens, an den sie stößt, und schließt seitlich mit dem Balkenende ab."""
    g.strich(Pfad(*p0).linie(*p1), sd, a=WAAGERECHT, e=WAAGERECHT, rho=0.0)


def z_form(g, P, W, H, st):
    """Zwei Balken und die Schräge dazwischen. Die Schräge endet an den Innenkanten der Balken;
    ihre rechte Kante trifft oben das Balkenende, ihre linke Kante unten. Kein Balken steht über."""
    sd = st.mal(P.diag)
    sb = Stift(st.hx, st.hy * 0.96)
    xr = W - P.w(6)
    g.strich(Pfad(P.w(16), H - sb.hy).h(xr), sb)
    g.strich(Pfad(0, sb.hy).h(W), sb)
    yt, yb = H - 2 * sb.hy, 2 * sb.hy                 # Innenkanten der Balken
    h = st.hx
    for _ in range(3):
        h = hbd(sd, (xr - h, yt), (h, yb))
    buendige_schraege(g, sd, (xr - h, yt), (h, yb))
    deckstueck(g, xr - 2 * h, yt, xr, yt + sb.hy)
    deckstueck(g, 0, yb - sb.hy, 2 * h, yb)


@z("z")
def _zz(P):
    g = G(P); W = P.w(430)
    z_form(g, P, W, P.xh, P.stift)
    return g.fertig(P.so, W, P.so)


# =============================================================== Versalien
@z("H")
def _H(P):
    g = G(P); st = P.stift_v; W = P.w(630)
    g.strich(Pfad(st.hx, 0).v(P.cap), st); g.strich(Pfad(W - st.hx, 0).v(P.cap), st)
    g.strich(Pfad(st.hx, P.cap * 0.515).h(W - st.hx), Stift(st.hx, st.hy * 0.96))
    return g.fertig(P.sg * 1.12, W, P.sg * 1.12)


@z("I")
def _I(P):
    g = G(P); st = P.stift_v
    g.strich(Pfad(st.hx, 0).v(P.cap), st)
    return g.fertig(P.sg * 1.12, 2 * st.hx, P.sg * 1.12)


def e_arme(g, P, st, W, mitte, unten=True, ym=0.515):
    g.strich(Pfad(st.hx, 0).v(P.cap), st)
    g.strich(Pfad(0, P.cap - st.hy).h(W), st)
    sm = Stift(st.hx, st.hy * 0.96)
    g.strich(Pfad(0, P.cap * ym).h(mitte), sm)
    if unten:
        g.strich(Pfad(0, st.hy).h(W + P.w(8)), st)


@z("E")
def _E(P):
    g = G(P); st = P.stift_v; W = P.w(508)
    e_arme(g, P, st, W, W - P.w(34))
    return g.fertig(P.sg * 1.12, W + P.w(8), P.so)


@z("F")
def _F(P):
    g = G(P); st = P.stift_v; W = P.w(490)
    e_arme(g, P, st, W, W - P.w(40), unten=False, ym=0.49)
    return g.fertig(P.sg * 1.12, W, P.so * 0.8)


@z("L")
def _L(P):
    g = G(P); st = P.stift_v; W = P.w(478)
    g.strich(Pfad(st.hx, 0).v(P.cap), st)
    g.strich(Pfad(0, st.hy).h(W), st)
    g.ank("top", st.hx, P.cap)
    return g.fertig(P.sg * 1.12, W, P.so * 0.6)


@z("T")
def _T(P):
    g = G(P); st = P.stift_v; W = P.w(570)
    g.strich(Pfad(0, P.cap - st.hy).h(W), st)
    g.strich(Pfad(W / 2, 0).v(P.cap), st)
    return g.fertig(P.so * 0.8, W, P.so * 0.8)


@z("O")
def _O(P):
    g = G(P); st = P.stift_v; W = P.w(708)
    g.strich(oval(st.hx, W - st.hx, -P.os + st.hy, P.cap + P.os - st.hy, P.k + 0.01), st)
    return g.fertig(P.sr * 1.1, W, P.sr * 1.1)


@z("Q")
def _Q(P):
    g = G(P); st = P.stift_v; W = P.w(708)
    g.strich(oval(st.hx, W - st.hx, -P.os + st.hy, P.cap + P.os - st.hy, P.k + 0.01), st)
    sd = st.mal(P.diag)
    g.strich(Pfad(W * 0.56, P.cap * 0.20).linie(W * 0.56 + P.cap * 0.29, -P.cap * 0.075), sd, e=WAAGERECHT)
    return g.fertig(P.sr * 1.1, W, P.sr * 1.1)


@z("C")
def _C(P):
    g = G(P); st = P.stift_v; W = P.w(640)
    g.strich(c_pfad(P, W, P.cap, st, 40, -40), st)
    return g.fertig(P.sr * 1.1, W, P.so)


@z("G")
def _Gg(P):
    g = G(P); st = P.stift_v; W = P.w(680)
    xl, xr = st.hx, W - st.hx
    yt, yb = P.cap + P.os - st.hy, -P.os + st.hy
    xm = (xl + xr) / 2.0 + W * 0.02
    ym = P.cap / 2.0
    rx, ry = xr - st.hx * 0.1 - xm, yt - ym
    ybar = P.cap * 0.46
    p = Pfad(*ellpunkt(xm, ym, rx, ry, 40)).ell(xm, ym, rx, ry, 40, 90, P.kf)
    p.bogen(xl, ym, "h", P.k).bogen(xm, yb, "v", P.k).bogen(xr, ybar * 0.62, "h", P.k).v(ybar + st.hy * 0.96)
    g.strich(p, st)
    g.strich(Pfad(W * 0.50, ybar).h(xr), Stift(st.hx, st.hy * 0.96))
    return g.fertig(P.sr * 1.1, W, P.sg * 0.95)


def d_bauch(P, st, x0, xr, y0, y1, xs=None):
    """Versal-Bauch: waagerecht aus dem Stamm, Bogen, waagerecht zurück."""
    xs = x0 + (xr - x0) * 0.42 if xs is None else xs
    ym = (y0 + y1) / 2.0
    return Pfad(x0, y1).h(xs).bogen(xr, ym, "h", P.k + 0.02).bogen(xs, y0, "v", P.k + 0.02).h(x0)


@z("D")
def _D(P):
    g = G(P); st = P.stift_v; W = P.w(654)
    g.strich(Pfad(st.hx, 0).v(P.cap), st)
    g.strich(d_bauch(P, st, 0, W - st.hx, st.hy, P.cap - st.hy, xs=W * 0.36), st)
    return g.fertig(P.sg * 1.12, W, P.sr * 1.1)


@z("B")
def _B(P):
    g = G(P); st = P.stift_v; W = P.w(590)
    ym = P.cap * 0.525
    sm = Stift(st.hx, st.hy * 0.95)
    g.strich(Pfad(st.hx, 0).v(P.cap), st)
    g.strich(d_bauch(P, sm, 0, W - st.hx - P.w(22), ym, P.cap - sm.hy, xs=W * 0.50), sm)
    g.strich(d_bauch(P, sm, 0, W - st.hx, sm.hy, ym, xs=W * 0.50), sm)
    return g.fertig(P.sg * 1.12, W, P.sr * 0.9)


@z("P")
def _Pp(P):
    g = G(P); st = P.stift_v; W = P.w(566)
    ym = P.cap * 0.44
    g.strich(Pfad(st.hx, 0).v(P.cap), st)
    g.strich(d_bauch(P, st, 0, W - st.hx, ym, P.cap - st.hy, xs=W * 0.50), st)
    return g.fertig(P.sg * 1.12, W, P.sr * 0.7)


@z("R")
def _Rr(P):
    g = G(P); st = P.stift_v; W = P.w(596)
    ym = P.cap * 0.47
    g.strich(Pfad(st.hx, 0).v(P.cap), st)
    g.strich(d_bauch(P, st, 0, W - st.hx - P.w(14), ym, P.cap - st.hy, xs=W * 0.50), st)
    sd = st.mal(P.diag)
    x0 = W * 0.50
    h = st.hx
    for _ in range(3):
        h = hbd(sd, (x0, ym), (W - h, 0))
    g.strich(Pfad(x0, ym).linie(W - h, 0), sd, e=WAAGERECHT)
    return g.fertig(P.sg * 1.12, W, P.sd * 1.5)


@z("S")
def _S(P):
    g = G(P); st = P.stift_v; W = P.w(572)
    _s_form(g, P, W, P.cap, st)
    return g.fertig(P.sr * 0.9, W, P.sr * 0.9)


@z("U")
def _U(P):
    g = G(P); st = P.stift_v; W = P.w(630)
    xl, xr = st.hx, W - st.hx
    yb = -P.os + st.hy
    ry = (xr - xl) / 2.0 * 0.98
    p = Pfad(xl, P.cap).v(yb + ry).bogen(W / 2, yb, "v", P.k).bogen(xr, yb + ry, "h", P.k).v(P.cap)
    g.strich(p, st)
    return g.fertig(P.sg * 1.05, W, P.sg * 1.05)


@z("J")
def _J(P):
    g = G(P); st = P.stift_v; W = P.w(430)
    xr = W - st.hx
    yb = -P.os + st.hy
    xm = W * 0.44
    ry = (xr - xm) * 1.05
    p = Pfad(xr, P.cap).v(yb + ry).bogen(xm, yb, "v", P.k)
    p.ell(xm, yb + ry, xm - st.hx * 0.9, ry, 270, 210, P.kf)
    g.strich(p, st)
    g.ank("top", xr, P.cap)
    return g.fertig(P.so, W, P.sg * 1.1)


@z("A")
def _A(P):
    g = G(P); st = P.stift_v; sd = st.mal(P.diag); W = P.w(664)
    h = st.hx
    for _ in range(3):
        h = hbd(sd, (h, 0), (W / 2, P.cap))
    d = 0.24 * h
    schraege(g, sd, (h, 0), (W / 2 - d, P.cap))
    schraege(g, sd, (W - h, 0), (W / 2 + d, P.cap))
    yq = P.cap * 0.27
    t = yq / P.cap
    xq = h + (W / 2 - d - h) * t
    g.strich(Pfad(xq, yq).h(W - xq), Stift(st.hx, st.hy * 0.94))
    return g.fertig(P.sd, W, P.sd)


@z("V")
def _V(P):
    g = G(P); W = P.w(640)
    v_form(g, P, W, P.cap, P.stift_v.mal(P.diag), spitz=0.24)
    return g.fertig(P.sd, W, P.sd)


@z("W")
def _W(P):
    g = G(P); W = P.w(930)
    w_form(g, P, W, P.cap, P.stift_v.mal(P.diag * 0.95))
    return g.fertig(P.sd, W, P.sd)


@z("X")
def _X(P):
    g = G(P); W = P.w(618)
    x_form(g, P, W, P.cap, P.stift_v.mal(P.diag), oben=P.w(12))
    return g.fertig(P.sd, W, P.sd)


@z("Y")
def _Y(P):
    g = G(P); st = P.stift_v; sd = st.mal(P.diag); W = P.w(612)
    yj = P.cap * 0.42
    h = st.hx
    for _ in range(3):
        h = hbd(sd, (h, P.cap), (W / 2, yj))
    d = 0.10 * h
    schraege(g, sd, (h, P.cap), (W / 2 - d, yj))
    schraege(g, sd, (W - h, P.cap), (W / 2 + d, yj))
    g.strich(Pfad(W / 2, 0).v(yj + st.hx * 0.9), st)
    return g.fertig(P.sd, W, P.sd)


@z("Z")
def _Z(P):
    g = G(P); W = P.w(574)
    z_form(g, P, W, P.cap, P.stift_v)
    return g.fertig(P.so, W, P.so)


@z("K")
def _K(P):
    g = G(P); st = P.stift_v; W = P.w(616); sd = st.mal(P.diag)
    g.strich(Pfad(st.hx, 0).v(P.cap), st)
    h = st.hx
    y0 = P.cap * 0.30
    for _ in range(3):
        h = hbd(sd, (st.hx, y0), (W - h - P.w(22), P.cap))
    xo = W - h - P.w(22)
    g.strich(Pfad(st.hx, y0).linie(xo, P.cap), sd, e=WAAGERECHT)
    t = 0.37
    bx, by = st.hx + (xo - st.hx) * t, y0 + (P.cap - y0) * t
    h2 = st.hx
    for _ in range(3):
        h2 = hbd(sd, (bx, by), (W - h2, 0))
    g.strich(Pfad(bx - h2 * 0.2, by + st.hy * 0.3).linie(W - h2, 0), sd, e=WAAGERECHT)
    return g.fertig(P.sg * 1.12, W, P.sd)


@z("M")
def _M(P):
    g = G(P); st = P.stift_v; W = P.w(790); sd = st.mal(P.diag * 0.96)
    g.strich(Pfad(st.hx, 0).v(P.cap), st); g.strich(Pfad(W - st.hx, 0).v(P.cap), st)
    h = st.hx
    for _ in range(3):
        h = hbd(sd, (h, P.cap), (W / 2, 0))
    d = 0.2 * h
    schraege(g, sd, (h, P.cap), (W / 2 - d, P.cap * 0.04))
    schraege(g, sd, (W - h, P.cap), (W / 2 + d, P.cap * 0.04))
    return g.fertig(P.sg * 1.08, W, P.sg * 1.08)


@z("N")
def _N(P):
    g = G(P); st = P.stift_v; W = P.w(660); sd = st.mal(P.diag * 0.98)
    g.strich(Pfad(st.hx, 0).v(P.cap), st); g.strich(Pfad(W - st.hx, 0).v(P.cap), st)
    h = st.hx
    for _ in range(3):
        h = hbd(sd, (h, P.cap), (W - h, 0))
    schraege(g, sd, (h, P.cap), (W - h, 0))
    return g.fertig(P.sg * 1.1, W, P.sg * 1.1)


# =============================================================== Ziffern
ZB = 548.0     # Breite der Versalziffern (Regular)


@z("zero")
def _zero(P, y0=0.0, H=None):
    g = G(P); st = P.stift_v; W = P.w(ZB); H = H or P.cap
    g.strich(oval(st.hx, W - st.hx, y0 - P.os + st.hy, y0 + H + P.os - st.hy, P.k - 0.02), st)
    return g.fertig(P.sr * 1.05, W, P.sr * 1.05)


@z("one")
def _one(P, y0=0.0, H=None):
    g = G(P); st = P.stift_v; W = P.w(310); H = H or P.cap
    xr = W - st.hx
    g.strich(Pfad(xr, y0).v(y0 + H), st)
    sd = st.mal(P.diag)
    wi = math.radians(36)
    dx, dy = -math.cos(wi), -math.sin(wi)
    hd = sd.staerke((dx, dy)) / 2.0
    ax, ay = xr - math.sin(wi) * hd, y0 + H - math.cos(wi) * hd
    hh = hd / math.sin(wi)
    px = xr + st.hx - hh                      # flache Oberkante schließt rechts mit dem Stamm ab
    t1 = (st.hx * 0.3 - px) / dx
    g.strich(Pfad(px, y0 + H).linie(px + dx * t1, y0 + H + dy * t1), sd, a=WAAGERECHT)
    return g.fertig(P.sr * 1.3, W, P.sg * 1.1)


@z("two")
def _two(P, y0=0.0, H=None):
    g = G(P); st = P.stift_v; W = P.w(ZB - 14); H = H or P.cap
    yt = y0 + H + P.os - st.hy
    xm = W * 0.48
    xr = W - st.hx * 1.15
    ry = H * 0.245
    yc = yt - ry
    rxl = xm - st.hx * 1.2
    p = Pfad(*ellpunkt(xm, yc, rxl, ry, 158)).ell(xm, yc, rxl, ry, 158, 90, P.kf)
    p.bogen(xr, yc, "h", P.k)
    # Schwung in die Schräge zur linken unteren Ecke
    # Sie endet an der Oberkante des Fußbalkens; ihre linke Kante trifft dort das Balkenende.
    sb = Stift(st.hx, st.hy * 0.97)
    ey = y0 + 2 * sb.hy
    ex = st.hx * 1.3
    for _ in range(3):
        c2 = (ex + (xr - ex) * 0.58, ey + (yc - ey) * 0.56)
        ex = hbd(st, c2, (ex, ey))
    p.kurve((xr, yc - ry * 0.75), c2, (ex, ey))
    g.strich(p, st, e=Kappe(WAAGERECHT, 0.0))
    g.strich(Pfad(0, y0 + sb.hy).h(W), sb)
    deckstueck(g, 0, ey - sb.hy, 2 * ex, ey)
    return g.fertig(P.sr, W, P.so)


@z("three")
def _three(P, y0=0.0, H=None):
    g = G(P); st = P.stift_v; W = P.w(ZB - 14); H = H or P.cap
    yt, yb = y0 + H + P.os - st.hy, y0 - P.os + st.hy
    ymid = y0 + H * 0.53
    xm = W * 0.47
    xr1, xr2 = W - st.hx * 1.5, W - st.hx
    sm = Stift(st.hx, st.hy * 0.94)
    y1 = (yt + ymid) / 2.0
    p = Pfad(*ellpunkt(xm, y1, xm - st.hx * 1.3, yt - y1, 150)).ell(xm, y1, xm - st.hx * 1.3, yt - y1, 150, 90, P.kf)
    p.bogen(xr1, y1, "h", P.k).bogen(xm, ymid, "v", P.k).h(xm - W * 0.10)
    g.strich(p, sm)
    y2 = (ymid + yb) / 2.0
    q = Pfad(xm - W * 0.10, ymid).h(xm).bogen(xr2, y2, "h", P.k).bogen(xm, yb, "v", P.k)
    q.ell(xm, y2, xm - st.hx * 1.0, y2 - yb, 270, 212, P.kf)
    g.strich(q, st)
    return g.fertig(P.sr * 0.9, W, P.sr)


@z("four")
def _four(P, y0=0.0, H=None):
    g = G(P); st = P.stift_v; W = P.w(ZB + 22); H = H or P.cap; sd = st.mal(P.diag)
    xs = W - P.w(96) - st.hx
    yb = y0 + H * 0.245
    g.strich(Pfad(xs, y0).v(y0 + H), st)
    sb = Stift(st.hx, st.hy * 0.96)
    g.strich(Pfad(0, yb).h(W), sb)
    # Die Schräge endet an der Oberkante des Querbalkens; ihre linke Kante trifft das Balkenende.
    yo = yb + sb.hy
    h = st.hx
    for _ in range(3):
        h = hbd(sd, (h, yo), (xs + st.hx - h, y0 + H))
    g.strich(Pfad(h, yo).linie(xs + st.hx - h, y0 + H), sd, a=Kappe(WAAGERECHT, 0.0), e=WAAGERECHT)
    deckstueck(g, 0, yb, 2 * h, yo)
    return g.fertig(P.sd * 1.5, W, P.so)


@z("five")
def _five(P, y0=0.0, H=None):
    g = G(P); st = P.stift_v; W = P.w(ZB - 12); H = H or P.cap
    yt, yb = y0 + H - st.hy, y0 - P.os + st.hy
    xs = st.hx * 1.7
    g.strich(Pfad(xs - st.hx, yt).h(W - P.w(30)), st)
    ybo = y0 + H * 0.60 + P.os - st.hy         # Oberkante des Bauchs (Mittellinie)
    yj = y0 + H * 0.44
    g.strich(Pfad(xs, y0 + H).v(yj), st)
    xr = W - st.hx
    xm = W * 0.48
    ym = (ybo + yb) / 2.0
    p = Pfad(xs + st.hx * 0.05, yj + st.hy * 0.3, s=P.jt).bogen(xm, ybo, "v", P.k)
    p.bogen(xr, ym, "h", P.k).bogen(xm, yb, "v", P.k)
    p.ell(xm, ym, xm - st.hx * 0.95, ym - yb, 270, 214, P.kf)
    g.strich(p, st)
    return g.fertig(P.sr, W, P.sr)


def _sechs(P, y0, H):
    """Teile der 6 im Kasten ab (0, y0), Höhe H."""
    st = P.stift_v; W = P.w(ZB - 6)
    yt, yb = y0 + H + P.os - st.hy, y0 - P.os + st.hy
    xl, xr = st.hx, W - st.hx
    ybo = y0 + H * 0.615 + P.os * 0.5 - st.hy * 0.2
    teile = [(oval(xl, xr, yb, ybo, P.k), st, None, None)]
    xm = W * 0.52
    ym = (ybo + yb) / 2.0
    yq = y0 + H * 0.60
    p = Pfad(xl, ym).v(yq).bogen(xm, yt, "v", P.k)
    p.ell(xm, yq, xr - st.hx * 0.35 - xm, yt - yq, 90, 42, P.kf)
    teile.append((p, st, None, None))
    return teile, W


@z("six")
def _six(P, y0=0.0, H=None):
    g = G(P); H = H or P.cap
    teile, W = _sechs(P, y0, H)
    teile_zeichnen(g, teile)
    return g.fertig(P.sr, W, P.sr)


@z("nine")
def _nine(P, y0=0.0, H=None):
    g = G(P); H = H or P.cap
    teile, W = _sechs(P, y0, H)
    teile_zeichnen(g, teile, lambda p: (W - p[0], 2 * y0 + H - p[1]))
    return g.fertig(P.sr, W, P.sr)


@z("seven")
def _seven(P, y0=0.0, H=None):
    g = G(P); st = P.stift_v; W = P.w(ZB - 30); H = H or P.cap; sd = st.mal(P.diag)
    g.strich(Pfad(0, y0 + H - st.hy).h(W), st)
    # Die Schräge endet an der Unterkante des Kopfbalkens; ihre rechte Kante trifft das Balkenende.
    yu = y0 + H - 2 * st.hy
    h = st.hx
    for _ in range(3):
        h = hbd(sd, (W - h, yu), (W * 0.30, y0))
    g.strich(Pfad(W - h, yu).linie(W * 0.30, y0), sd, a=Kappe(WAAGERECHT, 0.0), e=WAAGERECHT)
    deckstueck(g, W - 2 * h, yu, W, yu + st.hy)
    return g.fertig(P.so, W, P.sd)


@z("eight")
def _eight(P, y0=0.0, H=None):
    g = G(P); st = P.stift_v; W = P.w(ZB); H = H or P.cap
    yt, yb = y0 + H + P.os - st.hy, y0 - P.os + st.hy
    ymid = y0 + H * 0.535
    sm = Stift(st.hx * 0.96, st.hy * 0.92)
    e = P.w(26)
    g.strich(oval(sm.hx + e, W - sm.hx - e, ymid - sm.hy * 0.0, yt, P.k), sm)
    g.strich(oval(st.hx, W - st.hx, yb, ymid + 0.0, P.k), Stift(st.hx, st.hy * 0.95))
    return g.fertig(P.sr, W, P.sr)


# =============================================================== Sonderformen
@z("germandbls")
def _eszett(P):
    g = G(P); st = P.stift; W = P.w(548)
    yt, yb = P.asc + P.os - st.hy, -P.os + st.hy
    xl = st.hx
    ymid = P.xh * 0.98
    xr1, xr2 = W - st.hx * 2.3, W - st.hx
    xt = (xl + xr1) / 2.0 + W * 0.02
    y1 = (yt + ymid) / 2.0
    sm = Stift(st.hx, st.hy * 0.94)
    p = Pfad(xl, 0).v(yt - (xt - xl) * 1.0).bogen(xt, yt, "v", P.k).bogen(xr1, y1, "h", P.k)
    p.bogen(xt + W * 0.02, ymid, "v", P.k)
    g.strich(p, st)
    xm = xt + W * 0.03
    y2 = (ymid + yb) / 2.0
    q = Pfad(xt + W * 0.02, ymid).bogen(xr2, y2, "h", P.k).bogen(xm, yb, "v", P.k)
    q.ell(xm, y2, xm - st.hx * 2.6, y2 - yb, 270, 226, P.kf, s=0.9)
    g.strich(q, sm)
    return g.fertig(P.sg, W, P.sr)


@z("question")
def _question(P):
    g = G(P); st = P.stift_v; W = P.w(440)
    yt = P.cap + P.os - st.hy
    xm = W * 0.47
    xr = W - st.hx
    ry = P.cap * 0.235
    yc = yt - ry
    rxl = xm - st.hx * 1.1
    ys = P.cap * 0.27
    p = Pfad(*ellpunkt(xm, yc, rxl, ry, 156)).ell(xm, yc, rxl, ry, 156, 90, P.kf)
    p.bogen(xr, yc, "h", P.k)
    p.kurve((xr, yc - ry * 0.85), (xm, ys + (yc - ys) * 0.55), (xm, ys + (yc - ys) * 0.12)).v(ys)
    g.strich(p, st)
    g.flaeche(P.punkt(xm, 0))
    return g.fertig(P.sr, W, P.sr)


@z("ampersand")
def _ampersand(P):
    g = G(P); st = P.stift_v.mal(0.97); W = P.w(660)
    yt, yb = P.cap + P.os - st.hy, -P.os + st.hy
    # obere Schlaufe
    xc = W * 0.40
    rux = W * 0.205
    yuc = P.cap * 0.735
    ruy = yt - yuc
    # unterer Bauch
    xl = st.hx
    ylc = P.cap * 0.27
    xbm = W * 0.40
    sd = st.mal(P.diag)
    hd = halbbreite(sd, (W - st.hx, 0), (xc - rux, yuc))
    p = Pfad(W - hd, 0)
    p.kurve((W - hd - (W - hd - xc + rux) * 0.55, (yuc) * 0.52), (xc - rux, yuc - ruy * 1.15), (xc - rux, yuc))
    p.bogen(xc, yt, "v", P.k).bogen(xc + rux, yuc, "h", P.k)
    p.kurve((xc + rux, yuc - ruy * 1.0), (xl, ylc + (yuc - ylc) * 0.62), (xl, ylc))
    p.bogen(xbm, yb, "v", P.k)
    xr = W * 0.80
    p.kurve((xbm + (xr - xbm) * 0.62, yb), (xr, ylc * 0.9), (xr, P.cap * 0.47))
    g.strich(p, st, a=WAAGERECHT, e=WAAGERECHT)
    return g.fertig(P.sr, W, P.sd * 1.5)


@z("eth")
def _eth(P):
    g = G(P); W = P.w(540); st = P.stift
    yt = P.xh * 0.98 + P.os - st.hy
    g.strich(oval(st.hx, W - st.hx, -P.os + st.hy, yt, P.k))
    xr = W - st.hx
    p = Pfad(xr, yt * 0.5).kurve((xr, P.xh * 0.95), (W * 0.72, P.asc * 0.90), (W * 0.30, P.asc - st.hy * 0.4))
    g.strich(p, st.mal(0.96))
    g.strich(Pfad(W * 0.44, P.asc * 0.735).linie(W * 0.92, P.asc * 0.87), st.mal(0.72))
    return g.fertig(P.sr, W, P.sr)


@z("Thorn")
def _Thorn(P):
    g = G(P); st = P.stift_v; W = P.w(560)
    g.strich(Pfad(st.hx, 0).v(P.cap), st)
    g.strich(d_bauch(P, st, 0, W - st.hx, P.cap * 0.20, P.cap * 0.80, xs=W * 0.48), st)
    return g.fertig(P.sg * 1.12, W, P.sr * 0.8)


@z("thorn")
def _thorn(P):
    g = G(P); W = P.w(532)
    g.strich(Pfad(P.hx, P.desc).v(P.asc))
    g.strich(bauch(P, 0, W, 0, P.xh))
    return g.fertig(P.sg, W, P.sr)


@z("eng")
def _eng(P):
    g = G(P); W = P.w(500); st = P.stift
    g.strich(Pfad(st.hx, 0).v(P.xh))
    yd = P.desc + st.hy
    ry = P.xh * 0.27
    p = n_bogen(P, 0, W, P.xh, y_fuss=yd + ry)
    xr = W - st.hx
    xm = xr - (W - 2 * st.hx) * 0.42
    p.bogen(xm, yd, "v", P.k).ell(xm, yd + ry, (W - 2 * st.hx) * 0.36, ry, 270, 226, P.kf)
    g.strich(p)
    return g.fertig(P.sg, W, P.sg * 0.92)


@z("Eng")
def _Eng(P):
    g = G(P); st = P.stift_v; W = P.w(660); sd = st.mal(P.diag * 0.98)
    g.strich(Pfad(st.hx, 0).v(P.cap), st)
    h = st.hx
    for _ in range(3):
        h = hbd(sd, (h, P.cap), (W - h, 0))
    schraege(g, sd, (h, P.cap), (W - h, 0))
    yd = P.desc * 0.86 + st.hy
    xr = W - st.hx
    ry = P.cap * 0.21
    xm = xr - W * 0.26
    p = Pfad(xr, P.cap).v(yd + ry).bogen(xm, yd, "v", P.k).ell(xm, yd + ry, W * 0.22, ry, 270, 226, P.kf)
    g.strich(p, st)
    return g.fertig(P.sg * 1.1, W, P.sg * 1.1)


@z("uni1E9E")
def _Eszett(P):
    g = G(P); st = P.stift_v; W = P.w(640)
    yt = P.cap - st.hy
    xl = st.hx
    r = W * 0.22
    x1 = W * 0.80
    sd = st.mal(P.diag)
    g.strich(Pfad(xl, 0).v(yt - r * 1.05).bogen(xl + r, yt, "v", P.k).h(x1), st)
    ymid = P.cap * 0.56
    x2 = W * 0.50
    hd = halbbreite(sd, (x1 - st.hx, P.cap), (x2, ymid))
    g.strich(Pfad(x1 - hd + st.hx * 0.0, P.cap).linie(x2 + hd * 0.2, ymid - st.hy), sd, a=WAAGERECHT, e=WAAGERECHT)
    yb = -P.os + st.hy
    xr = W - st.hx
    xm = W * 0.56
    y2 = (ymid + yb) / 2.0
    sm = Stift(st.hx, st.hy * 0.95)
    q = Pfad(x2 - hd * 0.6, ymid - sm.hy).h(xm).bogen(xr, y2 - sm.hy * 0.5, "h", P.k).bogen(xm, yb, "v", P.k)
    q.ell(xm, y2, xm - st.hx * 3.4, y2 - yb, 270, 222, P.kf)
    g.strich(q, sm)
    return g.fertig(P.sg * 1.12, W, P.sr)


@z("florin")
def _florin(P):
    g = G(P); st = P.stift; W = P.w(420)
    t = 0.19
    f = lambda p: (p[0] + (p[1] - P.xh / 2) * t, p[1])
    xs = W * 0.46
    yt = P.asc + P.os * 0.5 - st.hy
    yd = P.desc + st.hy
    rx = W * 0.26
    ry = rx * 1.25
    p = Pfad(*ellpunkt(xs + rx, yt - ry, rx * 0.9, ry, 44)).ell(xs + rx, yt - ry, rx * 0.9, ry, 44, 90, P.kf)
    p.bogen(xs, yt - ry, "h", P.k).v(yd + ry).bogen(xs - rx, yd, "v", P.k).ell(xs - rx, yd + ry, rx * 0.9, ry, 270, 224, P.kf)
    g.strich(p.transformiert(f), a=Kappe((1.0, 0.0)) if False else None)
    sb = Stift(st.hx, st.hy * 0.94)
    g.strich(Pfad(W * 0.16, P.xh - sb.hy).h(W * 0.84), sb)
    return g.fertig(P.so, W, P.so)


@z("AE")
def _AE(P):
    g = G(P); st = P.stift_v; sd = st.mal(P.diag); W = P.w(900)
    xs = W * 0.52
    h = st.hx
    for _ in range(3):
        h = hbd(sd, (h, 0), (xs, P.cap))
    schraege(g, sd, (h, 0), (xs - st.hx + h, P.cap))
    g.strich(Pfad(xs, 0).v(P.cap), st)
    g.strich(Pfad(xs - st.hx, P.cap - st.hy).h(W - P.w(8)), st)
    sm = Stift(st.hx, st.hy * 0.96)
    g.strich(Pfad(xs - st.hx, P.cap * 0.515).h(W - P.w(42)), sm)
    g.strich(Pfad(xs - st.hx, st.hy).h(W), st)
    yq = P.cap * 0.27
    xq = h + (xs - st.hx) * yq / P.cap
    g.strich(Pfad(xq, yq).h(xs), Stift(st.hx, st.hy * 0.94))
    g.ank("top", xs + W * 0.10, P.cap)
    return g.fertig(P.sd, W, P.so)


@z("OE")
def _OE(P):
    g = G(P); st = P.stift_v; Wo = P.w(708); We = P.w(508)
    g.strich(oval(st.hx, Wo - st.hx, -P.os + st.hy, P.cap + P.os - st.hy, P.k + 0.01), st)
    x0 = Wo - 2 * st.hx * 1.02
    g.strich(Pfad(x0 + st.hx, 0).v(P.cap), st)
    g.strich(Pfad(x0, P.cap - st.hy).h(x0 + We), st)
    g.strich(Pfad(x0, P.cap * 0.515).h(x0 + We - P.w(34)), Stift(st.hx, st.hy * 0.96))
    g.strich(Pfad(x0, st.hy).h(x0 + We + P.w(8)), st)
    W = x0 + We + P.w(8)
    return g.fertig(P.sr * 1.1, W, P.so)


def _verbund(P, links, rechts, ueberlapp):
    g = G(P)
    a = R[links](P)
    b = R[rechts](P)
    g.einfuegen(a, -a.koerper[0], 0)
    wa = a.koerper[1] - a.koerper[0]
    dx = wa - ueberlapp
    g.einfuegen(b, dx - b.koerper[0], 0)
    W = dx + (b.koerper[1] - b.koerper[0])
    g.fertig(a.koerper[0], W, b.breite - b.koerper[1])
    return g, dx


@z("ae")
def _ae(P):
    g, dx = _verbund(P, "a", "e", 2 * P.hx * 0.80)
    w = g.koerper[1] - g.koerper[0]
    g.anker["top"] = (g.koerper[0] + w * 0.5, P.xh)
    return g


@z("oe")
def _oe(P):
    g, dx = _verbund(P, "o", "e", 2 * P.hx * 0.66)
    return g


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
    st = P.stift_v.mal(interp(P.gewicht, {200: 0.95, 400: 0.82, 700: 0.70}))
    bs = P.cap * 0.50
    x0 = wn * 0.55
    h = halbbreite(st, (x0, 0), (x0 + bs, P.cap))
    g.strich(Pfad(x0 + h, 0).linie(x0 + bs - h + 2 * h, P.cap), st, a=WAAGERECHT, e=WAAGERECHT)
    x = x0 + bs + 2 * h - wn * 0.45
    for i in range(unten):
        g.einfuegen(n, x - n.koerper[0], 0)
        x += wn + Pk.sr * 1.2
    W = x - Pk.sr * 1.2
    return g.fertig(P.sr, W, P.sr)
