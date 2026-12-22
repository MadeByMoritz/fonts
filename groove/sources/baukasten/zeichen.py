# Author: Moritz
# Gemeinsame Rezepte beider Familien: Satzzeichen, Striche, Symbole.
# Jede Familie zeichnet diese Zeichen selbst, mit ihrem eigenen Stift, ihrer
# Punktform und ihren Maßen (Parameter P); nur der Bauplan ist gemeinsam.
import math

from .geometrie import Pfad, Stift, KREIS, vieleck, rundrechteck, ellipse
from .glyphe import Glyphe, WAAGERECHT, SENKRECHT
from .rezept import Rezepte, interp, halbbreite

R = Rezepte()
z = R.z


def G(P):
    return Glyphe(P)


# --------------------------------------------------------------- Punkt, Komma, Anführung
def strichel(g, P, cx, y_oben, hoehe, vz=+1, d=None):
    """Schlichter, leicht schräger Strich (Komma, Anführungszeichen, Apostroph).
    vz=+1: oben rechts nach unten links, vz=-1: gespiegelt, vz=0: senkrecht."""
    d = P.pg if d is None else d
    lean = hoehe * 0.15 * vz
    p0, p1 = (cx + lean, y_oben), (cx - lean, y_oben - hoehe)
    wi = math.atan2(2 * lean, hoehe)
    h = d * 0.47 * math.cos(wi)
    g.strich(Pfad(*p0).linie(*p1), Stift(h, h), a=WAAGERECHT, e=WAAGERECHT)
    return abs(lean) + d * 0.47


def komma_hoehe(P):
    return P.pg * 0.95 + P.cap * 0.165


def _strichel_glyphe(P, anzahl, y_oben, hoehe, vz, sb=None):
    g = G(P)
    ext = abs(hoehe * 0.15 * vz) + P.pg * 0.47
    ab = P.pg * 0.94 + max(P.pg * 0.42, 30 * P.m)
    W = 2 * ext + (anzahl - 1) * ab
    for i in range(anzahl):
        strichel(g, P, ext + i * ab, y_oben, hoehe, vz)
    sb = P.sr * 1.05 if sb is None else sb
    return g.fertig(sb, W, sb)


@z("period")
def _period(P):
    g = G(P); d = P.pg
    g.flaeche(P.punkt(d / 2.0, 0))
    return g.fertig(P.sr * 1.15, d, P.sr * 1.15)


@z("comma")
def _comma(P):
    return _strichel_glyphe(P, 1, P.pg * 0.95, komma_hoehe(P), +1, P.sr * 0.9)


@z("quotesinglbase")
def _qsb(P):
    return _strichel_glyphe(P, 1, P.pg * 0.95, komma_hoehe(P), +1, P.sr * 0.9)


@z("quotedblbase")
def _qdb(P):
    return _strichel_glyphe(P, 2, P.pg * 0.95, komma_hoehe(P), +1, P.sr * 0.9)


def _qo(P):
    return P.cap + 14 * P.m


@z("quoteright")
def _qr(P):
    return _strichel_glyphe(P, 1, _qo(P), komma_hoehe(P), +1)


@z("quotedblright")
def _qdr(P):
    return _strichel_glyphe(P, 2, _qo(P), komma_hoehe(P), +1)


@z("quoteleft")
def _ql(P):
    return _strichel_glyphe(P, 1, _qo(P), komma_hoehe(P), -1)


@z("quotedblleft")
def _qdl(P):
    return _strichel_glyphe(P, 2, _qo(P), komma_hoehe(P), -1)


@z("quotesingle")
def _qs(P):
    return _strichel_glyphe(P, 1, _qo(P), komma_hoehe(P) * 0.92, 0)


@z("quotedbl")
def _qd(P):
    return _strichel_glyphe(P, 2, _qo(P), komma_hoehe(P) * 0.92, 0)


@z("colon")
def _colon(P):
    g = G(P); d = P.pg
    g.flaeche(P.punkt(d / 2.0, 0)); g.flaeche(P.punkt(d / 2.0, P.xh - d - P.xh * 0.02))
    return g.fertig(P.sr * 1.25, d, P.sr * 1.25)


@z("semicolon")
def _semicolon(P):
    g = G(P); d = P.pg
    hk = komma_hoehe(P)
    ext = hk * 0.15 + d * 0.47
    strichel(g, P, ext, d * 0.95, hk, +1)
    g.flaeche(P.punkt(ext + hk * 0.15 - d * 0.03, P.xh - d - P.xh * 0.02))
    return g.fertig(P.sr * 0.95, 2 * ext, P.sr * 1.1)


@z("exclam")
def _exclam(P):
    g = G(P); st = P.stift_v; d = P.pg
    W = max(d, 2 * st.hx)
    g.strich(Pfad(W / 2.0, P.cap).v(P.cap * 0.27 + d * 0.1), st)
    g.flaeche(P.punkt(W / 2.0, 0))
    return g.fertig(P.sg * 1.05, W, P.sg * 1.05)


@z("ellipsis")
def _ellipsis(P):
    g = G(P); d = P.pg
    ab = d + P.sr * 2.1
    for i in range(3):
        g.flaeche(P.punkt(d / 2.0 + i * ab, 0))
    return g.fertig(P.sr * 1.15, d + 2 * ab, P.sr * 1.15)


# --------------------------------------------------------------- Striche
def strich_stift(P):
    return Stift(P.stift.hx, P.stift.hy * 0.96)


def _strichglyphe(P, laenge, y, sb):
    g = G(P); st = strich_stift(P)
    g.strich(Pfad(0, y).h(laenge), st)
    return g.fertig(sb, laenge, sb)


@z("hyphen")
def _hyphen(P):
    return _strichglyphe(P, P.xh * 0.52, P.xh * 0.49, P.sr * 1.3)


@z("endash")
def _endash(P):
    return _strichglyphe(P, 500 * P.m - 2 * P.so, P.xh * 0.49, P.so)


@z("emdash")
def _emdash(P):
    return _strichglyphe(P, 880 * P.m - 2 * P.so, P.xh * 0.49, P.so)


@z("underscore")
def _underscore(P):
    g = G(P); st = strich_stift(P)
    g.strich(Pfad(0, -90 * P.m - st.hy).h(520 * P.m), st, weich=False)
    return g.fertig(0, 520 * P.m, 0)


@z("bar")
def _bar(P):
    g = G(P); st = P.stift_v
    g.strich(Pfad(st.hx, P.desc * 0.9).v(P.asc + 20 * P.m), st)
    return g.fertig(P.sg * 1.3, 2 * st.hx, P.sg * 1.3)


# --------------------------------------------------------------- At-Zeichen und Trademark
@z("at")
def _at(P, R_familie=None):
    """At-Zeichen: das kleine a der Familie; sein Stamm läuft unten nach rechts heraus, steigt
    rechts in den Bogen und zieht außen herum bis unter den Fuß. Der Bogen bleibt rechts unten offen."""
    g = G(P)
    w = P.gewicht
    fr = interp(w, {200: 0.95, 400: 0.74, 700: 0.60, 900: 0.52})
    sr = P.stift.mal(fr)
    D = 840.0 * P.m
    yb = -140.0 * P.m
    k = 0.575 if P.familie == "text" else KREIS
    r = D / 2.0
    cx, cy = r, yb + r
    # kleines a der Familie, Strichstärke an den Bogen angeglichen; etwas links der Mitte,
    # damit rechts Platz für den Übergang bleibt
    m = interp(w, {200: 0.66, 400: 0.64, 700: 0.61, 900: 0.58})
    Pk = P.klein(m, fr * interp(w, {200: 0.97, 400: 0.92, 700: 0.84, 900: 0.80}))
    a = R_familie["a"](Pk)
    x0, x1 = a.koerper
    ax = cx - (x0 + x1) / 2.0 - D * interp(w, {200: 0.035, 400: 0.04, 700: 0.05, 900: 0.055})
    ay = cy - Pk.xh / 2.0 + D * 0.012
    g.einfuegen(a, ax, ay)
    # Skelett des Bogens: Ostpunkt, Nordpunkt, Westpunkt, Südpunkt
    xe, yn, xw, ys = cx + r - sr.hx, cy + r - sr.hy, cx - r + sr.hx, cy - r + sr.hy
    xs = ax + x1 - Pk.stift.hx                    # Mitte des a-Stamms
    s0 = Pk.stift.hx / sr.hx
    xu = xs + (xe - xs) * 0.52                    # tiefster Punkt des Übergangs
    yu = ay - (ay - ys) * interp(w, {200: 0.40, 400: 0.38, 700: 0.34, 900: 0.32})
    ende = interp(w, {200: 303, 400: 300, 700: 296, 900: 294})
    # gerade bis zur Grundlinie des a (deckt den Stammfuß ohne Stufe), dann nach rechts heraus
    p = Pfad(xs, ay + Pk.xh * 0.30, s=s0).v(ay, s=s0).bogen(xu, yu, "v", k).bogen(xe, cy, "h", k)
    p.bogen(cx, yn, "v", k).bogen(xw, cy, "h", k).bogen(cx, ys, "v", k)
    p.ell(cx, cy, xe - cx, cy - ys, 270, ende, k / KREIS)
    g.strich(p, sr)
    return g.fertig(P.sg * 1.05, D, P.sg * 1.05)


@z("trademark")
def _trademark(P, R_familie=None):
    g = G(P)
    w = P.gewicht
    m = 0.40
    Pk = P.klein(m, interp(w, {200: 0.80, 400: 0.62, 700: 0.53, 900: 0.47}))
    t = R_familie["T"](Pk)
    mm = R_familie["M"](Pk)
    dy = P.cap - Pk.cap
    luft = Pk.sg * 0.9
    g.einfuegen(t, -t.koerper[0], dy)
    tw = t.koerper[1] - t.koerper[0]
    g.einfuegen(mm, tw + luft - mm.koerper[0], dy)
    W = tw + luft + (mm.koerper[1] - mm.koerper[0])
    # Unterstrich unter den hochgestellten Buchstaben
    su = Stift(Pk.stift_v.hx, Pk.stift_v.hy * 0.95)
    yu = dy - 46 * P.m - su.hy
    g.strich(Pfad(0, yu).h(W), su)
    return g.fertig(P.sr, W, P.sr)


@z("space")
def _space(P):
    g = G(P)
    g.breite = (250 if P.familie == "text" else 270) * P.m * (0.96 + 0.04 * P.wd)
    return g


# =============================================================== Hilfen für Symbole
def mathe(P):
    """Maße der Rechenzeichen: Dickte wie die Tabellenziffern, Achse auf halber
    Versalhöhe, gleich starke waagerechte und senkrechte Striche."""
    t = P.vy * 0.97
    st = Stift(t, t)
    W = P.tab
    sm = W * 0.13
    return st, W, sm, P.cap * 0.5


def drehe(g, cx, cy):
    """Dreht alle Konturen einer Glyphe um 180 Grad um (cx, cy)."""
    from .geometrie import kontur_abbilden
    g.konturen = [kontur_abbilden(k, lambda p: (2 * cx - p[0], 2 * cy - p[1])) for k in g.konturen]
    return g


def welle(x0, x1, ym, am):
    """Tilden-Welle von x0 nach x1 um die Höhe ym mit Ausschlag am."""
    w = (x1 - x0) / 2.0
    xm = (x0 + x1) / 2.0
    p = Pfad(x0, ym - am * 0.45)
    p.kurve((x0 + w * 0.10, ym + am * 0.45), (xm - w * 0.74, ym + am), (xm - w * 0.50, ym + am))
    p.kurve((xm - w * 0.20, ym + am), (xm + w * 0.20, ym - am), (xm + w * 0.50, ym - am))
    p.kurve((xm + w * 0.74, ym - am), (x1 - w * 0.10, ym - am * 0.45), (x1, ym + am * 0.45))
    return p


def ring(cx, cy, r, st, k):
    return (Pfad(cx + r - st.hx, cy).bogen(cx, cy + r - st.hy, "v", k).bogen(cx - r + st.hx, cy, "h", k)
            .bogen(cx, cy - r + st.hy, "v", k).bogen(cx + r - st.hx, cy, "h", k).schliesse())


def kreis_k(P):
    return 0.575 if P.familie == "text" else KREIS


# =============================================================== Rechenzeichen
@z("plus")
def _plus(P):
    g = G(P); st, W, sm, ya = mathe(P)
    a = (W - 2 * sm) / 2.0
    g.strich(Pfad(sm, ya).h(W - sm), st); g.strich(Pfad(W / 2, ya - a).v(ya + a), st)
    g.breite = W
    return g


@z("minus")
def _minus(P):
    g = G(P); st, W, sm, ya = mathe(P)
    g.strich(Pfad(sm, ya).h(W - sm), st)
    g.breite = W
    return g


def _gleich(g, P, dy=0.0):
    st, W, sm, ya = mathe(P)
    d = st.hy + P.cap * 0.068
    g.strich(Pfad(sm, ya + d + dy).h(W - sm), st); g.strich(Pfad(sm, ya - d + dy).h(W - sm), st)
    return d


@z("equal")
def _equal(P):
    g = G(P); _gleich(g, P)
    g.breite = P.tab
    return g


@z("notequal")
def _notequal(P):
    g = G(P); st, W, sm, ya = mathe(P)
    d = _gleich(g, P)
    hh = d + 2 * st.hy + P.cap * 0.10
    g.strich(Pfad(W / 2 - hh * 0.42, ya - hh).linie(W / 2 + hh * 0.42, ya + hh), st.mal(0.94), a=WAAGERECHT, e=WAAGERECHT)
    g.breite = W
    return g


@z("multiply")
def _multiply(P):
    g = G(P); st, W, sm, ya = mathe(P)
    a = (W - 2 * sm) / 2.0 * 0.80
    g.strich(Pfad(W / 2 - a, ya - a).linie(W / 2 + a, ya + a), st)
    g.strich(Pfad(W / 2 - a, ya + a).linie(W / 2 + a, ya - a), st)
    g.breite = W
    return g


@z("divide")
def _divide(P):
    g = G(P); st, W, sm, ya = mathe(P)
    g.strich(Pfad(sm, ya).h(W - sm), st)
    d = P.pg * 0.86
    ab = st.hy + P.cap * 0.075
    g.flaeche(P.punkt(W / 2, ya + ab, d)); g.flaeche(P.punkt(W / 2, ya - ab - d, d))
    g.breite = W
    return g


@z("plusminus")
def _plusminus(P):
    g = G(P); st, W, sm, ya = mathe(P)
    a = (W - 2 * sm) / 2.0 * 0.86
    yo = ya + P.cap * 0.10
    g.strich(Pfad(sm, yo).h(W - sm), st); g.strich(Pfad(W / 2, yo - a).v(yo + a), st)
    g.strich(Pfad(sm, st.hy).h(W - sm), st)
    g.breite = W
    return g


@z("logicalnot")
def _logicalnot(P):
    g = G(P); st, W, sm, ya = mathe(P)
    g.strich(Pfad(sm, ya).h(W - sm - st.hx).v(ya - P.cap * 0.21), st)
    g.breite = W
    return g


def _winkel(g, P, rechts, dy=0.0, f=1.0):
    st, W, sm, ya = mathe(P)
    h = (W - 2 * sm) * 0.40 * f
    xa, xb = (sm + st.hx * 0.6, W - sm) if not rechts else (W - sm - st.hx * 0.6, sm)
    g.strich(Pfad(xb, ya + h + dy).linie(xa, ya + dy).linie(xb, ya - h + dy), st.mal(0.97), a=SENKRECHT, e=SENKRECHT)
    return h


@z("less")
def _less(P):
    g = G(P); _winkel(g, P, False); g.breite = P.tab
    return g


@z("greater")
def _greater(P):
    g = G(P); _winkel(g, P, True); g.breite = P.tab
    return g


def _kleinergleich(P, rechts):
    g = G(P); st, W, sm, ya = mathe(P)
    dy = P.cap * 0.085
    h = _winkel(g, P, rechts, dy, 0.86)
    g.strich(Pfad(sm, ya + dy - h - st.hy * 2 - P.cap * 0.07).h(W - sm), st)
    g.breite = W
    return g


@z("lessequal")
def _lessequal(P):
    return _kleinergleich(P, False)


@z("greaterequal")
def _greaterequal(P):
    return _kleinergleich(P, True)


@z("asciitilde")
def _asciitilde(P):
    g = G(P); st, W, sm, ya = mathe(P)
    g.strich(welle(sm, W - sm, ya, P.cap * 0.075), Stift(st.hx * 0.92, st.hy * 1.04))
    g.breite = W
    return g


@z("approxequal")
def _approxequal(P):
    g = G(P); st, W, sm, ya = mathe(P)
    d = st.hy + P.cap * 0.092
    for dy in (d, -d):
        g.strich(welle(sm, W - sm, ya + dy, P.cap * 0.052), Stift(st.hx * 0.88, st.hy * 0.98))
    g.breite = W
    return g


@z("asciicircum")
def _asciicircum(P):
    g = G(P); st, W, sm, ya = mathe(P)
    h = P.cap * 0.36
    b = (W - 2 * sm) * 0.40
    g.strich(Pfad(W / 2 - b, P.cap - h).linie(W / 2, P.cap).linie(W / 2 + b, P.cap - h), st.mal(0.97),
             a=WAAGERECHT, e=WAAGERECHT)
    g.breite = W
    return g


@z("infinity")
def _infinity(P):
    g = G(P); st, W0, sm, ya = mathe(P)
    W = W0 * 1.62
    st = st.mal(0.96)
    rx = (W - 2 * sm) / 4.0
    ry = P.cap * 0.215
    cx = W / 2.0
    k = 0.60
    # offene Schleife: Start und Ende liegen mit gleicher Richtung im Kreuzungspunkt
    dx, dy = rx * 0.55, ry * 0.62
    p = Pfad(cx - dx * 0.12, ya - dy * 0.12)
    p.kurve((cx + dx * 0.45, ya + dy * 0.45), (cx + rx - rx * k, ya + ry), (cx + rx, ya + ry))
    p.bogen(cx + 2 * rx - st.hx, ya, "h", k).bogen(cx + rx, ya - ry, "v", k)
    p.kurve((cx + rx - rx * k, ya - ry), (cx + dx * 0.45, ya - dy * 0.45), (cx, ya))
    p.kurve((cx - dx * 0.45, ya + dy * 0.45), (cx - rx + rx * k, ya + ry), (cx - rx, ya + ry))
    p.bogen(cx - 2 * rx + st.hx, ya, "h", k).bogen(cx - rx, ya - ry, "v", k)
    p.kurve((cx - rx + rx * k, ya - ry), (cx - dx * 0.45, ya - dy * 0.45), (cx + dx * 0.12, ya + dy * 0.12))
    g.strich(p, st, weich=False)
    g.breite = W
    return g


@z("radical")
def _radical(P):
    g = G(P); st, W0, sm, ya = mathe(P)
    W = W0 * 1.08
    st = st.mal(0.96)
    yt = P.cap + 60 * P.m - st.hy
    g.strich(Pfad(sm * 0.4, P.cap * 0.40).linie(W * 0.20, P.cap * 0.40).linie(W * 0.40, st.hy * 0.5)
             .linie(W * 0.66, yt).linie(W, yt), st, a=SENKRECHT, e=SENKRECHT)
    g.breite = W
    return g


@z("summation")
def _summation(P):
    g = G(P); st = P.stift_v; W = P.cap * 0.80
    yt, yb = P.cap - st.hy, st.hy
    sp = st.hy * 1.3
    g.strich(Pfad(W, yt).linie(sp, yt).linie(W * 0.52, P.cap / 2).linie(sp, yb).linie(W, yb), Stift(st.hx * 0.96, st.hy),
             a=SENKRECHT, e=SENKRECHT)
    return g.fertig(P.so, W, P.so)


@z("product")
def _product(P):
    g = G(P); st = P.stift_v; W = P.cap * 0.92
    g.strich(Pfad(0, P.cap - st.hy).h(W), st)
    g.strich(Pfad(W * 0.14 + st.hx, 0).v(P.cap), st); g.strich(Pfad(W * 0.86 - st.hx, 0).v(P.cap), st)
    return g.fertig(P.so, W, P.so)


@z("pi")
def _pi(P):
    g = G(P); st = P.stift; W = P.xh * 0.86 + 4 * st.hx
    g.strich(Pfad(0, P.xh - st.hy).h(W), st)
    g.strich(Pfad(W * 0.17 + st.hx, 0).v(P.xh), st); g.strich(Pfad(W * 0.83 - st.hx, 0).v(P.xh), st)
    return g.fertig(P.so, W, P.so)


@z("Delta")
def _Delta(P):
    g = G(P); g.codes = [0x2206, 0x394]; st = P.stift_v.mal(interp(P.gewicht, {200: 0.98, 400: 0.94, 700: 0.84, 900: 0.74})); W = P.cap * (0.90 + 0.08 * P.wd)
    h = hb = st.hx
    for _ in range(3):
        hb = halbbreite(st, (hb, 0), (W / 2, P.cap))
    g.strich(Pfad(W / 2, P.cap - st.hy * 2.0).linie(hb * 1.9, st.hy).linie(W - hb * 1.9, st.hy).schliesse(), st)
    return g.fertig(P.sd * 1.5, W, P.sd * 1.5)


@z("Omega")
def _Omega(P):
    g = G(P); g.codes = [0x2126, 0x3A9]; st = P.stift_v; W = P.cap * 1.02
    yt = P.cap + P.os - st.hy
    yb = st.hy
    xl, xr = st.hx, W - st.hx
    xm = W / 2.0
    ym = P.cap * 0.52
    k = 0.60
    fa = W * 0.34
    p = Pfad(0, yb).h(fa)
    p.kurve((fa - W * 0.02, yb + P.cap * 0.10), (xl, ym - P.cap * 0.22), (xl, ym))
    p.bogen(xm, yt, "v", k).bogen(xr, ym, "h", k)
    p.kurve((xr, ym - P.cap * 0.22), (W - fa + W * 0.02, yb + P.cap * 0.10), (W - fa, yb)).h(W)
    g.strich(p, Stift(st.hx, st.hy * 0.96))
    return g.fertig(P.so, W, P.so)


@z("partialdiff")
def _partialdiff(P):
    g = G(P); st = P.stift_v; W = P.tab * 0.86
    k = 0.60
    yb = -P.os + st.hy
    ybo = P.cap * 0.60
    xl, xr = st.hx, W - st.hx
    g.strich(Pfad(xr, (yb + ybo) / 2).bogen(W / 2, ybo, "v", k).bogen(xl, (yb + ybo) / 2, "h", k)
             .bogen(W / 2, yb, "v", k).bogen(xr, (yb + ybo) / 2, "h", k).schliesse(), st)
    yt = P.cap + P.os - st.hy
    xm = W * 0.50
    yq = P.cap * 0.62
    p = Pfad(xr, (yb + ybo) / 2).v(yq).bogen(xm, yt, "v", k)
    p.ell(xm, yq, xm - st.hx * 1.3, yt - yq, 90, 140, k / KREIS)
    g.strich(p, st)
    return g.fertig(P.sr, W, P.sr)


# =============================================================== Klammern und Schrägstriche
def _klammermass(P):
    return P.asc + 14 * P.m, P.desc + 26 * P.m, P.stift_v.mal(0.93)


@z("parenleft")
def _parenleft(P):
    g = G(P); yt, yb, st = _klammermass(P)
    W = P.cap * 0.30 + st.hx
    ym = (yt + yb) / 2.0
    xl = st.hx
    p = Pfad(W - st.hx * 0.3, yt).kurve((W * 0.50, yt - (yt - ym) * 0.30), (xl, ym + (yt - ym) * 0.42), (xl, ym))
    p.kurve((xl, ym - (yt - ym) * 0.42), (W * 0.50, yb + (yt - ym) * 0.30), (W - st.hx * 0.3, yb))
    g.strich(p, st)
    return g.fertig(P.sr * 1.2, W, P.so * 0.6)


@z("parenright")
def _parenright(P):
    g = _parenleft(P)
    w = g.breite
    from .geometrie import kontur_abbilden, kontur_umkehren
    g.konturen = [kontur_umkehren(kontur_abbilden(k, lambda p: (w - p[0], p[1]))) for k in g.konturen]
    return g


@z("bracketleft")
def _bracketleft(P):
    g = G(P); yt, yb, st = _klammermass(P)
    W = P.cap * 0.27 + st.hx
    g.strich(Pfad(W, yt - st.hy).h(st.hx).v(yb + st.hy).h(W), st)
    return g.fertig(P.sg * 1.2, W, P.so * 0.5)


@z("bracketright")
def _bracketright(P):
    g = G(P); yt, yb, st = _klammermass(P)
    W = P.cap * 0.27 + st.hx
    g.strich(Pfad(0, yt - st.hy).h(W - st.hx).v(yb + st.hy).h(0), st)
    return g.fertig(P.so * 0.5, W, P.sg * 1.2)


def _geschweift(P, rechts):
    g = G(P); yt, yb, st = _klammermass(P)
    st = st.mal(0.96)
    W = P.cap * 0.36 + st.hx
    ym = (yt + yb) / 2.0
    xm = W * 0.52
    r = min(P.cap * 0.105, xm - st.hx - 4) if True else 0
    f = (lambda x: W - x) if rechts else (lambda x: x)
    from .geometrie import rundzug
    for vz in (+1, -1):
        ya = yt - st.hy if vz > 0 else yb + st.hy
        pkt = [(f(W), ya), (f(xm), ya, r), (f(xm), ym + vz * (r + st.hy * 0.0), r), (f(st.hx * 0.2), ym)]
        g.strich(rundzug(pkt, KREIS), st)
    return g.fertig(P.sr if not rechts else P.so * 0.5, W, P.so * 0.5 if not rechts else P.sr)


@z("braceleft")
def _braceleft(P):
    return _geschweift(P, False)


@z("braceright")
def _braceright(P):
    return _geschweift(P, True)


def _schraegstrich(P, vz, y0, y1, breite, st=None, sb=None):
    g = G(P); st = st or P.stift_v.mal(0.95)
    h = st.hx
    for _ in range(3):
        h = halbbreite(st, (h, y0), (breite - h, y1))
    a, b = ((h, y0), (breite - h, y1)) if vz > 0 else ((breite - h, y0), (h, y1))
    g.strich(Pfad(*a).linie(*b), st, a=WAAGERECHT, e=WAAGERECHT)
    sb = P.so if sb is None else sb
    return g.fertig(sb, breite, sb)


@z("slash")
def _slash(P):
    return _schraegstrich(P, +1, P.desc * 0.55, P.asc + 10 * P.m, P.cap * 0.50 + P.vx)


@z("backslash")
def _backslash(P):
    return _schraegstrich(P, -1, P.desc * 0.55, P.asc + 10 * P.m, P.cap * 0.50 + P.vx)


@z("fraction")
def _fraction(P):
    st = P.stift_v.mal(interp(P.gewicht, {200: 0.95, 400: 0.84, 700: 0.74, 900: 0.66}))
    g = _schraegstrich(P, +1, -10 * P.m, P.cap + 10 * P.m, P.cap * 0.54 + st.hx, st, sb=-P.cap * 0.19)
    return g


@z("brokenbar")
def _brokenbar(P):
    g = G(P); st = P.stift_v
    yt, yb = P.asc + 20 * P.m, P.desc * 0.9
    ym = (yt + yb) / 2.0
    l = P.cap * 0.07
    g.strich(Pfad(st.hx, yb).v(ym - l), st); g.strich(Pfad(st.hx, ym + l).v(yt), st)
    return g.fertig(P.sg * 1.3, 2 * st.hx, P.sg * 1.3)


@z("numbersign")
def _numbersign(P):
    g = G(P); st, W0, sm, ya = mathe(P)
    W = W0 * 1.06
    st = st.mal(0.94)
    lean = P.cap * 0.075
    for fx in (0.34, 0.68):
        g.strich(Pfad(W * fx - lean, 0).linie(W * fx + lean, P.cap), st, a=WAAGERECHT, e=WAAGERECHT)
    for fy in (0.33, 0.67):
        g.strich(Pfad(sm * 0.35, P.cap * fy).h(W - sm * 0.35), st)
    g.breite = W
    return g


@z("asterisk")
def _asterisk(P):
    g = G(P)
    t = P.vy * interp(P.gewicht, {200: 1.0, 400: 0.84, 700: 0.62, 900: 0.48})
    st = Stift(t, t)
    r = P.cap * interp(P.gewicht, {200: 0.19, 700: 0.205, 900: 0.215})
    cy = P.cap - r * 0.92
    W = 2 * r
    for wi in (90, 30, 150):
        a = math.radians(wi)
        dx, dy = r * math.cos(a), r * math.sin(a)
        g.strich(Pfad(r - dx, cy - dy).linie(r + dx, cy + dy), st)
    return g.fertig(P.sr, W, P.sr)


# =============================================================== Punkte, Gradzeichen, Winkelzeichen
@z("periodcentered")
def _periodcentered(P):
    g = G(P); d = P.pg
    g.flaeche(P.punkt(d / 2.0, P.xh * 0.5 - d / 2.0))
    return g.fertig(P.sr * 1.15, d, P.sr * 1.15)


@z("bullet")
def _bullet(P):
    g = G(P); d = P.xh * 0.42 + P.pg * 0.3
    g.flaeche(ellipse(d / 2.0, P.xh * 0.5, d / 2.0, d / 2.0, kreis_k(P)))
    return g.fertig(P.sr * 1.6, d, P.sr * 1.6)


@z("degree")
def _degree(P):
    g = G(P)
    st = P.stift.mal(interp(P.gewicht, {200: 0.95, 400: 0.80, 700: 0.68, 900: 0.60}))
    r = P.cap * 0.165 + st.hx * 0.5
    g.strich(ring(r, P.cap - r + P.os, r, st, kreis_k(P)), st)
    return g.fertig(P.sr, 2 * r, P.sr)


def _guillemet(P, rechts, anzahl):
    g = G(P)
    st = P.stift.mal(0.94)
    h = P.xh * 0.33
    b = P.xh * 0.25 + st.hx * 0.9
    ym = P.xh * 0.49
    ab = b + st.hx * 1.6
    for i in range(anzahl):
        x0 = st.hx * 0.6 + i * ab
        xa, xb = (x0, x0 + b) if not rechts else (x0 + b, x0)
        g.strich(Pfad(xb, ym + h).linie(xa, ym).linie(xb, ym - h), st, a=WAAGERECHT, e=WAAGERECHT)
    W = b + st.hx * 1.2 + (anzahl - 1) * ab
    return g.fertig(P.sr * 1.1, W, P.sr * 1.1)


@z("guilsinglleft")
def _gsl(P):
    return _guillemet(P, False, 1)


@z("guilsinglright")
def _gsr(P):
    return _guillemet(P, True, 1)


@z("guillemotleft")
def _gml(P):
    return _guillemet(P, False, 2)


@z("guillemotright")
def _gmr(P):
    return _guillemet(P, True, 2)


@z("minute")
def _minute(P):
    return _strichel_glyphe(P, 1, _qo(P), komma_hoehe(P) * 0.95, +0.9)


@z("second")
def _second(P):
    return _strichel_glyphe(P, 2, _qo(P), komma_hoehe(P) * 0.95, +0.9)


@z("exclamdown")
def _exclamdown(P):
    g = _exclam(P)
    return drehe(g, g.breite / 2.0, P.xh / 2.0)


@z("questiondown")
def _questiondown(P, R_familie=None):
    g = R_familie["question"](P)
    return drehe(g, g.breite / 2.0, P.xh / 2.0)


@z("dagger")
def _dagger(P):
    g = G(P); st = P.stift_v.mal(0.94); W = P.cap * 0.50
    g.strich(Pfad(W / 2, P.desc * 0.7).v(P.cap), st)
    g.strich(Pfad(0, P.cap * 0.70).h(W), st)
    return g.fertig(P.sr, W, P.sr)


@z("daggerdbl")
def _daggerdbl(P):
    g = G(P); st = P.stift_v.mal(0.94); W = P.cap * 0.50
    g.strich(Pfad(W / 2, P.desc * 0.7).v(P.cap), st)
    g.strich(Pfad(0, P.cap * 0.70).h(W), st)
    g.strich(Pfad(0, P.cap * 0.09).h(W), st)
    return g.fertig(P.sr, W, P.sr)


# =============================================================== Leerzeichen und .notdef
def _leer(P, breite):
    g = G(P); g.breite = breite
    return g


@z("uni00A0")
def _nbsp(P):
    return _leer(P, _space(P).breite)


@z("uni2002")
def _ensp(P):
    return _leer(P, 500 * P.m)


@z("uni2003")
def _emsp(P):
    return _leer(P, 1000 * P.m)


@z("uni2007")
def _figsp(P):
    return _leer(P, P.tab)


@z("uni2009")
def _thinsp(P):
    return _leer(P, 167 * P.m)


@z("uni200A")
def _hairsp(P):
    return _leer(P, 83 * P.m)


@z("uni200B")
def _zwsp(P):
    return _leer(P, 0)


@z("uni202F")
def _nnbsp(P):
    return _leer(P, 167 * P.m)


@z(".notdef")
def _notdef(P):
    g = G(P); st = P.stift.mal(0.8); W = 500 * P.m
    g.strich(Pfad(st.hx, st.hy).h(W - st.hx).v(P.cap - st.hy).h(st.hx).schliesse(), st)
    g.strich(Pfad(st.hx, st.hy).linie(W - st.hx, P.cap - st.hy), st.mal(0.8), weich=False)
    return g.fertig(60 * P.m, W, 60 * P.m)


@z("uni00AD")
def _shy(P):
    return _hyphen(P)


@z("uni2010")
def _hy2(P):
    return _hyphen(P)


@z("uni2011")
def _hy3(P):
    return _hyphen(P)


@z("uni2015")
def _hbar_strich(P):
    return _emdash(P)


# =============================================================== Währung
def _mit_ticks(P, basis, oben, unten, x=None, paar=0.0, st=None):
    """Grundform mit kurzen senkrechten Strichen oben und unten (Dollar, Cent, Bitcoin)."""
    g = G(P)
    g.einfuegen(basis)
    st = st or P.stift_v.mal(0.92)
    x0, x1 = basis.koerper
    xm = (x0 + x1) / 2.0 if x is None else x
    for dx in ((-paar, paar) if paar else (0.0,)):
        g.strich(Pfad(xm + dx, oben[0]).v(oben[1]), st)
        g.strich(Pfad(xm + dx, unten[0]).v(unten[1]), st)
    g.breite = basis.breite
    g.koerper = basis.koerper
    return g


@z("dollar")
def _dollar(P, R_familie=None):
    s = R_familie["S"](P)
    t = P.cap * 0.115
    return _mit_ticks(P, s, (P.cap - P.vy, P.cap + t), (-t, P.vy))


@z("cent")
def _cent(P, R_familie=None):
    c = R_familie["c"](P)
    t = P.xh * 0.17
    x0, x1 = c.koerper
    return _mit_ticks(P, c, (P.xh - P.hy, P.xh + t), (-t, P.hy), x=x0 + (x1 - x0) * 0.52, st=P.stift.mal(0.92))


@z("uni20BF")
def _bitcoin(P, R_familie=None):
    b = R_familie["B"](P)
    t = P.cap * 0.115
    x0, x1 = b.koerper
    w = (x1 - x0)
    return _mit_ticks(P, b, (P.cap - P.vy, P.cap + t), (-t, P.vy), x=x0 + w * 0.42, paar=w * 0.13,
                      st=P.stift_v.mal(0.86))


@z("Euro")
def _euro(P, R_familie=None):
    c = R_familie["C"](P)
    g = G(P)
    ein = P.cap * 0.10
    g.einfuegen(c, ein, 0)
    x0, x1 = c.koerper
    st = Stift(P.vx, P.vy * 0.86)
    d = P.cap * 0.075 + st.hy
    for dy in (d, -d):
        g.strich(Pfad(x0 - 0 * ein, P.cap * 0.5 + dy).h(x0 + ein + (x1 - x0) * 0.60), st)
    g.breite = c.breite + ein
    g.koerper = (x0, x1 + ein)
    return g


@z("yen")
def _yen(P, R_familie=None):
    y = R_familie["Y"](P)
    g = G(P)
    g.einfuegen(y)
    x0, x1 = y.koerper
    w = x1 - x0
    st = Stift(P.vx, P.vy * 0.86)
    for fy in (0.36, 0.17):
        g.strich(Pfad(x0 + w * 0.17, P.cap * fy).h(x1 - w * 0.17), st)
    g.breite = y.breite
    g.koerper = y.koerper
    return g


@z("sterling")
def _sterling(P):
    g = G(P); st = P.stift_v; W = P.tab * 0.92
    xs = W * 0.30 + st.hx * 0.3
    yt = P.cap + P.os - st.hy
    if P.familie == "display":
        from .geometrie import rundzug
        r = P.r(W - xs - st.hx - 4)
        g.strich(rundzug([(W - st.hx * 0.3, P.cap - st.hy), (xs, P.cap - st.hy, r), (xs, st.hy)]), st)
    else:
        rx = (W - xs) * 0.52
        ry = rx * 1.15
        rxr = W - st.hx * 0.9 - xs - rx
        p = Pfad(xs + rx + rxr * math.cos(math.radians(38)), yt - ry + ry * math.sin(math.radians(38)))
        p.ell(xs + rx, yt - ry, rxr, ry, 38, 90, P.kf).bogen(xs, yt - ry, "h", P.k).v(st.hy)
        g.strich(p, st)
    g.strich(Pfad(0, st.hy).h(W), st)
    g.strich(Pfad(0, P.cap * 0.44).h(W * 0.74), Stift(st.hx, st.hy * 0.9))
    return g.fertig(P.sr, W, P.so)


@z("currency")
def _currency(P):
    g = G(P)
    st = P.stift.mal(interp(P.gewicht, {200: 0.95, 400: 0.86, 700: 0.76, 900: 0.68}))
    W = P.tab * 0.84
    cy = P.cap * 0.5
    r = W * 0.30
    g.strich(ring(W / 2, cy, r, st, kreis_k(P)), st)
    for wi in (45, 135, 225, 315):
        a = math.radians(wi)
        c, sn = math.cos(a), math.sin(a)
        g.strich(Pfad(W / 2 + c * (r - st.hx), cy + sn * (r - st.hx)).linie(W / 2 + c * W * 0.50, cy + sn * W * 0.50), st)
    return g.fertig(P.sr, W, P.sr)


# =============================================================== Kreiszeichen, Ordinalzeichen
def _im_kreis(P, R_familie, buchstabe):
    g = G(P)
    w = P.gewicht
    fr = interp(w, {200: 0.92, 400: 0.70, 700: 0.56, 900: 0.48})
    sr = P.stift.mal(fr)
    D = P.cap + 2 * P.os + 40 * P.m
    cy = P.cap / 2.0
    g.strich(ring(D / 2, cy, D / 2, sr, kreis_k(P)), sr)
    m = 0.50
    Pk = P.klein(m, fr * interp(w, {200: 1.0, 400: 0.96, 700: 0.88, 900: 0.84}))
    b = R_familie[buchstabe](Pk)
    x0, x1 = b.koerper
    g.einfuegen(b, D / 2 - (x0 + x1) / 2.0, cy - Pk.cap / 2.0)
    return g.fertig(P.sr * 1.2, D, P.sr * 1.2)


@z("copyright")
def _copyright(P, R_familie=None):
    return _im_kreis(P, R_familie, "C")


@z("registered")
def _registered(P, R_familie=None):
    return _im_kreis(P, R_familie, "R")


def klein_param(P, m=0.60):
    """Parameter der kleinen Ziffern und Buchstaben (Hoch-/Tiefstellung, Brüche, Ordinale)."""
    return P.klein(m, interp(P.gewicht, {200: 0.92, 400: 0.76, 700: 0.66, 900: 0.60}))


def _ordinal(P, R_familie, buchstabe):
    g = G(P)
    Pk = klein_param(P, 0.62)
    b = R_familie[buchstabe](Pk)
    x0, x1 = b.koerper
    dy = P.cap - Pk.xh - Pk.os
    g.einfuegen(b, -x0, dy)
    W = x1 - x0
    su = Stift(Pk.hx, Pk.hy * 0.95)
    g.strich(Pfad(0, dy - 44 * P.m - su.hy).h(W), su)
    return g.fertig(P.sr, W, P.sr)


@z("ordfeminine")
def _ordfeminine(P, R_familie=None):
    return _ordinal(P, R_familie, "a")


@z("ordmasculine")
def _ordmasculine(P, R_familie=None):
    return _ordinal(P, R_familie, "o")


@z("mu")
def _mu(P, R_familie=None):
    u = R_familie["u"](P)
    g = G(P)
    g.einfuegen(u)
    g.strich(Pfad(u.koerper[0] + P.hx, P.hy).v(P.desc))
    g.breite = u.breite
    g.koerper = u.koerper
    g.codes = [0xB5, 0x3BC]
    return g


@z("paragraph")
def _paragraph(P):
    g = G(P); st = P.stift_v.mal(0.90); W = P.cap * 0.66
    xa, xb = W - st.hx * 4.4, W - st.hx
    yb = P.desc * 0.6
    g.strich(Pfad(xa, yb).v(P.cap), st); g.strich(Pfad(xb, yb).v(P.cap), st)
    g.strich(Pfad(xa - st.hx, P.cap - st.hy).h(W), st)
    # gefüllter Bauch links
    ym = P.cap * 0.44
    k = 0.60 if P.familie == "text" else KREIS
    r = (P.cap - ym) / 2.0
    xl = max(0.0, xa - r * 1.25)
    from .geometrie import vmitte
    pa, pb, pc = (xa, ym), (xl, ym + r), (xa, P.cap)
    kont = {"start": (xa + 2, ym), "seg": [("L", (xa + 2, P.cap)), ("L", pc),
            ("C", vmitte(pc, (xl, P.cap), k), vmitte(pb, (xl, P.cap), k), pb),
            ("C", vmitte(pb, (xl, ym), k), vmitte(pa, (xl, ym), k), pa)]}
    g.flaeche(kont)
    return g.fertig(P.sr, W, P.sg)


# =============================================================== Buchstaben mit Querstrich
def _mit_balken(P, basis, x0, x1, y, st=None, schraeg=0.0):
    g = G(P)
    g.einfuegen(basis)
    st = st or Stift(P.hx, P.hy * 0.86)
    if schraeg:
        g.strich(Pfad(x0, y - schraeg).linie(x1, y + schraeg), st.mal(0.94), a=SENKRECHT, e=SENKRECHT)
    else:
        g.strich(Pfad(x0, y).h(x1), st)
    return g.wie(basis)


def _sv(P):
    return Stift(P.vx, P.vy * 0.86)


@z("Eth")
def _Eth(P, R_familie=None):
    d = R_familie["D"](P)
    x0, x1 = d.koerper
    w = x1 - x0
    g = _mit_balken(P, d, x0 - w * 0.12, x0 + w * 0.44, P.cap * 0.515, _sv(P))
    g.koerper = (x0 - w * 0.12, x1)
    return g


@z("Dcroat")
def _Dcroat(P, R_familie=None):
    return _Eth(P, R_familie)


@z("dcroat")
def _dcroat(P, R_familie=None):
    d = R_familie["d"](P)
    x0, x1 = d.koerper
    w = x1 - x0
    g = _mit_balken(P, d, x1 - w * 0.52, x1 + w * 0.10, P.xh + (P.asc - P.xh) * 0.50)
    g.breite = d.breite + w * 0.04
    return g


@z("Hbar")
def _Hbar(P, R_familie=None):
    h = R_familie["H"](P)
    x0, x1 = h.koerper
    w = x1 - x0
    return _mit_balken(P, h, x0 - w * 0.07, x1 + w * 0.07, P.cap * 0.775, _sv(P))


@z("hbar")
def _hbar(P, R_familie=None):
    h = R_familie["h"](P)
    x0, x1 = h.koerper
    w = x1 - x0
    return _mit_balken(P, h, x0 - w * 0.14, x0 + w * 0.42, P.xh + (P.asc - P.xh) * 0.50)


@z("Tbar")
def _Tbar(P, R_familie=None):
    t = R_familie["T"](P)
    x0, x1 = t.koerper
    w = x1 - x0
    return _mit_balken(P, t, x0 + w * 0.22, x1 - w * 0.22, P.cap * 0.44, _sv(P))


@z("tbar")
def _tbar(P, R_familie=None):
    t = R_familie["t"](P)
    x0, x1 = t.koerper
    w = x1 - x0
    xs = t.merk["stamm"]
    return _mit_balken(P, t, xs - w * 0.36, xs + w * 0.40, P.xh * 0.50)


@z("Lslash")
def _Lslash(P, R_familie=None):
    l = R_familie["L"](P)
    x0, x1 = l.koerper
    w = x1 - x0
    xs = x0 + P.vx
    g = _mit_balken(P, l, xs - w * 0.24, xs + w * 0.32, P.cap * 0.46, _sv(P), schraeg=P.cap * 0.125)
    g.koerper = (xs - w * 0.24, x1)
    return g


@z("lslash")
def _lslash(P, R_familie=None):
    l = R_familie["l"](P)
    xs = l.merk["stamm"]
    a = P.xh * 0.26
    g = _mit_balken(P, l, xs - a, xs + a, P.asc * 0.50, schraeg=P.asc * 0.10)
    g.koerper = (xs - a, max(l.koerper[1], xs + a))
    return g


def _durchstrich(P, basis, H, st):
    g = G(P)
    g.einfuegen(basis)
    x0, x1 = basis.koerper
    w = x1 - x0
    st = st.mal(interp(P.gewicht, {200: 0.95, 400: 0.82, 700: 0.66, 900: 0.56}))
    g.strich(Pfad(x0 + w * 0.10, -H * 0.07).linie(x1 - w * 0.10, H * 1.07), st, a=WAAGERECHT, e=WAAGERECHT)
    return g.wie(basis)


@z("Oslash")
def _Oslash(P, R_familie=None):
    return _durchstrich(P, R_familie["O"](P), P.cap, P.stift_v)


@z("oslash")
def _oslash(P, R_familie=None):
    return _durchstrich(P, R_familie["o"](P), P.xh, P.stift)


@z("zero.zero")
def _zero_zero(P, R_familie=None, y0=0.0, H=None):
    H = H or P.cap
    nul = R_familie["zero"](P, y0, H)
    g = G(P)
    g.einfuegen(nul)
    x0, x1 = nul.koerper
    w = x1 - x0
    st = P.stift_v.mal(interp(P.gewicht, {200: 0.95, 400: 0.80, 700: 0.62, 900: 0.50}))
    ex, ey = w * 0.21, H * 0.27
    g.strich(Pfad(x0 + w / 2 - ex, y0 + H / 2 - ey).linie(x0 + w / 2 + ex, y0 + H / 2 + ey), st)
    return g.wie(nul)


# =============================================================== Paragraf
@z("section")
def _section(P):
    from .geometrie import rundzug
    g = G(P)
    st = P.stift_v.mal(interp(P.gewicht, {200: 1.0, 400: 0.94, 700: 0.84, 900: 0.74}))
    W = P.tab * 0.80
    yo, yu = P.cap + (P.os if P.familie == "text" else 0), P.desc * 0.72
    T, B = yo - st.hy, yu + st.hy
    hges = T - B
    y2, y1 = B + hges * 0.655, B + hges * 0.345
    L, Rr = st.hx, W - st.hx
    r = min((T - y2) / 2.0, (y2 - y1) / 2.0, (Rr - L) / 2.0) - 1.0
    if P.familie == "display":
        r = min(r, P.rc)
    k = P.k if P.familie == "text" else KREIS
    ein = W * 0.10
    g.strich(rundzug([(Rr - ein, T - (0 if P.familie == "display" else r * 0.55)), (Rr - ein, T, 0.0 if P.familie == "display" else r * 0.5),
                      (L, T, r), (L, y2, r), (Rr, y2, r), (Rr, y1, r), (L + ein, y1)][(1 if P.familie == "display" else 0):], k), st)
    g.strich(rundzug([(Rr - ein, y2), (L, y2, r), (L, y1, r), (Rr, y1, r), (Rr, B, r), (L + ein, B, 0.0 if P.familie == "display" else r * 0.5),
                      (L + ein, B + r * 0.55)][:(6 if P.familie == "display" else 7)], k), st)
    return g.fertig(P.sr, W, P.sr)


# =============================================================== Pfeile
def _pfeilmass(P):
    t = P.vy * interp(P.gewicht, {200: 1.0, 400: 0.96, 700: 0.90, 900: 0.82})
    return Stift(t, t), 860.0 * P.m, P.cap * 0.5


def _pfeil_teile(P, laenge, kopf, hinten=False, doppel=False):
    """Skelett eines Pfeils nach rechts, um den Nullpunkt zentriert."""
    st, A, ya = _pfeilmass(P)
    h = laenge / 2.0
    teile = []
    sp = st.hx * 1.25      # die Gehrungsspitze ragt über den Eckpunkt hinaus
    tip = h - sp
    if doppel:
        d = kopf * 0.42
        teile.append(Pfad(-h, d).h(tip - d))
        teile.append(Pfad(-h, -d).h(tip - d))
    else:
        teile.append(Pfad(-tip if hinten else -h, 0).h(tip))
    teile.append(Pfad(tip - kopf, kopf).linie(tip, 0).linie(tip - kopf, -kopf))
    if hinten:
        teile.append(Pfad(-tip + kopf, kopf).linie(-tip, 0).linie(-tip + kopf, -kopf))
    return teile


def _pfeil(P, winkel, hinten=False, doppel=False, schmal=False):
    g = G(P); st, A, ya = _pfeilmass(P)
    breite = A * (0.62 if schmal else 1.0)
    diag = winkel % 90 != 0
    laenge = (A - 150 * P.m) * (0.92 if diag else 1.0)
    if schmal:
        laenge = P.cap * 1.04
    kopf = P.cap * (0.30 if doppel else 0.25)
    a = math.radians(winkel)
    c, s = math.cos(a), math.sin(a)
    f = lambda p: (breite / 2 + p[0] * c - p[1] * s, ya + p[0] * s + p[1] * c)
    for pf in _pfeil_teile(P, laenge, kopf, hinten, doppel):
        g.strich(pf.transformiert(f), st, weich=False)
    g.breite = breite
    return g


for _name, _w, _kw in (("arrowright", 0, {}), ("arrowleft", 180, {}), ("arrowup", 90, {"schmal": True}),
                       ("arrowdown", 270, {"schmal": True}), ("arrowboth", 0, {"hinten": True}),
                       ("arrowupdn", 90, {"hinten": True, "schmal": True}),
                       ("uni2196", 135, {}), ("uni2197", 45, {}), ("uni2198", 315, {}), ("uni2199", 225, {}),
                       ("arrowdblright", 0, {"doppel": True}), ("arrowdblleft", 180, {"doppel": True})):
    R[_name] = (lambda w, kw: (lambda P: _pfeil(P, w, **kw)))(_w, _kw)


# =============================================================== Oberflächen-Symbole
def _sym_stift(P, f=1.0):
    t = P.vy * interp(P.gewicht, {200: 1.0, 400: 0.96, 700: 0.90, 900: 0.82}) * f
    return Stift(t, t)


@z("uni2713")
def _haken(P):
    g = G(P); st = _sym_stift(P, 1.08); W = P.cap * 0.92
    g.strich(Pfad(st.hx, P.cap * 0.36).linie(W * 0.36, st.hy * 1.6).linie(W - st.hx, P.cap * 0.86), st, weich=False)
    return g.fertig(P.sr * 1.4, W, P.sr * 1.4)


@z("uni2717")
def _kreuz(P):
    g = G(P); st = _sym_stift(P, 1.08); W = P.cap * 0.74
    y0, y1 = P.cap * 0.02 + st.hy, P.cap * 0.76 - st.hy
    g.strich(Pfad(st.hx, y1).linie(W - st.hx, y0), st, weich=False)
    g.strich(Pfad(st.hx, y0).linie(W - st.hx, y1), st, weich=False)
    return g.fertig(P.sr * 1.6, W, P.sr * 1.6)


def _formmass(P, gross=True):
    d = P.cap * (0.80 if gross else 0.46)
    return d, P.cap * 0.5, 80.0 * P.m


@z("uni25CF")
def _kreis_voll(P):
    g = G(P); d, ya, sb = _formmass(P)
    g.flaeche(ellipse(d / 2, ya, d / 2, d / 2))
    return g.fertig(sb, d, sb)


@z("circle")
def _kreis_leer(P):
    g = G(P); d, ya, sb = _formmass(P); st = _sym_stift(P)
    g.strich(ring(d / 2, ya, d / 2, st, KREIS), st)
    return g.fertig(sb, d, sb)


@z("filledbox")
def _quadrat_voll(P):
    g = G(P); d, ya, sb = _formmass(P)
    d *= 0.90
    g.flaeche(vieleck([(0, ya - d / 2), (d, ya - d / 2), (d, ya + d / 2), (0, ya + d / 2)]))
    return g.fertig(sb, d, sb)


@z("uni25A1")
def _quadrat_leer(P):
    g = G(P); d, ya, sb = _formmass(P); st = _sym_stift(P)
    d *= 0.90
    g.strich(Pfad(st.hx, ya - d / 2 + st.hy).h(d - st.hx).v(ya + d / 2 - st.hy).h(st.hx).schliesse(), st)
    return g.fertig(sb, d, sb)


def _dreieck(P, winkel, gross):
    g = G(P); d, ya, sb = _formmass(P, gross)
    h = d * 0.90
    # Dreieck mit der Spitze nach oben, um den Mittelpunkt gedreht
    pts = [(-d / 2, -h / 2), (d / 2, -h / 2), (0, h / 2)]
    a = math.radians(winkel)
    c, s = math.cos(a), math.sin(a)
    senk = winkel % 180 == 0
    W = d if senk else h
    g.flaeche(vieleck([(W / 2 + x * c - y * s, ya + x * s + y * c) for x, y in pts]))
    return g.fertig(sb, W, sb)


for _name, _w, _g in (("triagup", 0, True), ("triagdn", 180, True), ("uni25C0", 90, True), ("uni25B6", 270, True),
                      ("uni25B4", 0, False), ("uni25BE", 180, False), ("uni25C2", 90, False), ("uni25B8", 270, False)):
    R[_name] = (lambda w, gr: (lambda P: _dreieck(P, w, gr)))(_w, _g)


def _stern_punkte(ra, ri, cx, cy):
    pts = []
    for i in range(10):
        a = math.radians(90 + i * 36)
        r = ra if i % 2 == 0 else ri
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


@z("uni2605")
def _stern_voll(P):
    g = G(P); ra = P.cap * 0.50
    W = 2 * ra * math.cos(math.radians(18))
    g.flaeche(vieleck(_stern_punkte(ra, ra * 0.40, W / 2, P.cap * 0.5 - ra * 0.05)))
    return g.fertig(60 * P.m, W, 60 * P.m)


@z("uni2606")
def _stern_leer(P):
    g = G(P); ra = P.cap * 0.50
    st = _sym_stift(P, interp(P.gewicht, {200: 1.0, 400: 0.84, 700: 0.66, 900: 0.56}))
    W = 2 * ra * math.cos(math.radians(18))
    rs = ra - st.hx * 3.2
    pts = _stern_punkte(rs, rs * 0.42, W / 2, P.cap * 0.5 - ra * 0.05)
    p = Pfad(*pts[0])
    for q in pts[1:]:
        p.linie(*q)
    p.schliesse()
    g.strich(p, st)
    return g.fertig(60 * P.m, W, 60 * P.m)


@z("heart")
def _herz(P):
    g = G(P); W = P.cap * 0.92; H = P.cap * 0.84
    yb = P.cap * 0.5 - H * 0.50
    yt = yb + H
    c = W / 2.0
    yr = yb + H * 0.68
    k = KREIS
    xt = W * 0.74
    dip = (c, yt - H * 0.20)
    segs = [("C", (c + W * 0.17, yb + H * 0.17), (W, yr - H * 0.30), (W, yr)),
            ("C", (W, yr + (yt - yr) * k), (xt + (W - xt) * k, yt), (xt, yt)),
            ("C", (xt - W * 0.13, yt), (c, dip[1] + H * 0.10), dip),
            ("C", (c, dip[1] + H * 0.10), (W - xt + W * 0.13, yt), (W - xt, yt)),
            ("C", (W - xt - (W - xt) * k, yt), (0, yr + (yt - yr) * k), (0, yr)),
            ("C", (0, yr - H * 0.30), (c - W * 0.17, yb + H * 0.17), (c, yb))]
    g.flaeche({"start": (c, yb), "seg": segs})
    return g.fertig(70 * P.m, W, 70 * P.m)
