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
    g = G(P)
    w = P.gewicht
    fr = interp(w, {200: 0.95, 400: 0.74, 700: 0.60, 900: 0.52})
    sr = P.stift.mal(fr)
    D = 840.0 * P.m
    yb = -140.0 * P.m
    k = 0.575 if P.familie == "text" else KREIS
    r = D / 2.0
    cy = yb + r
    g.strich(Pfad(D - sr.hx, cy).bogen(r, yb + D - sr.hy, "v", k).bogen(sr.hx, cy, "h", k)
             .bogen(r, yb + sr.hy, "v", k).bogen(D - sr.hx, cy, "h", k).schliesse(), sr)
    # kleines a der Familie in der Mitte, Strichstärke an den Ring angeglichen
    m = interp(w, {200: 0.62, 400: 0.60, 700: 0.585, 900: 0.56})
    Pk = P.klein(m, fr * interp(w, {200: 0.97, 400: 0.92, 700: 0.84, 900: 0.80}))
    a = R_familie["a"](Pk)
    x0, x1 = a.koerper
    g.einfuegen(a, r - (x0 + x1) / 2.0, cy - Pk.xh / 2.0)
    return g.fertig(P.sr * 1.2, D, P.sr * 1.2)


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
