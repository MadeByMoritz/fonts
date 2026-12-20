# Author: Moritz
# Moritz Rhythm: die Serifenschrift. Sie baut auf Moritz Beat auf: dieselben Skelette,
# dieselben Maße und Dickten. Anders sind der Stift und die Strichenden:
#   - Kontrast: Der Stift ist flach, Senkrechte sind kräftig, Waagerechte dünn. Die Rundungen
#     bekommen dadurch eine senkrechte Achse, ohne dass ein Rezept sich ändert.
#   - Schrägen im Wechsel: Was von links unten nach rechts oben läuft, ist dünn (v, w, x, y, A,
#     K, V, W, X, Y), dazu die dünnen Stämme von M und N.
#   - Serifen: Keile aus Geraden mit kontrolliert gerundeten Ecken – Füße, Kopfserifen, halbe
#     Serifen, Bärte; dazu Tropfen an den Bogenenden. Wo welche Form sitzt, entscheidet die
#     Serifen-Werkstatt (serifen.py) nach den Regeln unten.
#   - Freie Strichenden mit kleinen runden Ecken (Radius 3 bis 7, Moritz Beat: 5 bis 17).
# Eigene Rezepte: l (gerader Stamm statt Bogen), g (zweistöckig mit Ohr), J (mit Unterlänge),
# Q (geschwungener Schwanz), C und G (Bogen weiter geschlossen, flacher auslaufende Enden),
# æ und œ (aus den Formen dieser Schrift).
import config

from baukasten.geometrie import Pfad, Stift, Kappe, ellpunkt
from baukasten.glyphe import SENKRECHT
from baukasten.rezept import Rezepte, interp
from text import formen as T
from . import serifen

INSTANZEN = T.INSTANZEN
STANDARD = dict(INSTANZEN)[config.SERIF_STANDARD]
MASTER = sorted(set([200, 400, 700, STANDARD]))


class Param(T.Param):
    """Maße wie Moritz Beat; flacher Stift für den Kontrast und die Maße der Serifen."""

    def __init__(self, gewicht, m=1.0, sf=None):
        T.Param.__init__(self, gewicht, m, sf)
        w = gewicht
        f = m if sf is None else sf
        self.striche_merken = True                  # die Serifen-Werkstatt setzt an den Strichen an
        vs = self.vx / self.hx
        kontrast = interp(w, {200: 0.62, 400: 0.44, 700: 0.36})
        self.hy = self.hx * kontrast
        self.stift = Stift(self.hx, self.hy)
        self.stift_v = self.stift.mal(vs)
        self.vx, self.vy = self.stift_v.hx, self.stift_v.hy
        self.weich = True                           # freie Strichenden mit kleinen, kontrolliert runden Ecken
        self.rho = interp(w, {200: 3, 400: 5, 700: 7}) * f
        # Keilserifen
        self.serif_t = self.hy * 2.0 * 1.30                                             # Dicke am Strich
        self.serif_spitze = 0.45                                                         # Dicke an der Spitze, Anteil
        self.serif_l = interp(w, {200: 40, 400: 54, 700: 62}) * f                      # Ausladung über die Kante
        self.serif_kehle = interp(w, {200: 10, 400: 16, 700: 22}) * f                  # Kehle: Länge auf beiden Geraden
        self.serif_rund = interp(w, {200: 2, 400: 3, 700: 4}) * f                      # Ecken an der Spitze
        self.kopf_steigung = interp(w, {200: 0.22, 400: 0.20, 700: 0.16})             # Oberkante der Kopfserifen
        self.bart_l = interp(w, {200: 46, 400: 58, 700: 66}) * f                       # Bart über die Kante
        self.bart_t = self.serif_t * 1.05
        self.tropfen = interp(w, {200: 1.55, 400: 1.32, 700: 1.12})                    # Radius in halben Stammstärken
        self.duenn_f = interp(w, {200: 0.72, 400: 0.54, 700: 0.46})                   # dünne Schrägen und Stämme
        self.serif_rand = interp(w, {200: 24, 400: 20, 700: 16}) * m                  # kleinste Vor- und Nachbreite
        # Zurichtung: gerade Stämme tragen Serifen und brauchen etwas mehr Raum
        self.sg = self.sg + self.serif_l * 0.30
        self.sd = self.sd + self.serif_l * 0.65

    def klein(self, m, sf):
        return Param(self.gewicht, m, sf)


G = T.G


class Regeln:
    """Wo welche Form sitzt. Schlüssel: (Strich, Ende) in der Reihenfolge, in der das Rezept von
    Moritz Beat die Striche zeichnet; 'a' ist der Anfang, 'e' das Ende des Strichs. Was hier nicht
    steht, entscheidet die Werkstatt: freie Stammenden bekommen Füße und Kopfserifen, Versalien an
    Ecken mit Arm oder Bauch halbe Serifen, freie Schrägen der Zeichen in SCHRAEG_SERIFEN Serifen."""
    ENDEN = {
        "a": {(0, "a"): "tropfen", (0, "e"): "rechts"},
        "b": {(0, "a"): "keine"},
        "c": {(0, "a"): "tropfen"},
        "d": {(0, "a"): "rechts"},
        "f": {(0, "a"): "tropfen"},
        "longs": {(0, "a"): "tropfen"},
        "g": {(1, "e"): "tropfen"},
        "j": {(0, "e"): "tropfen"},
        "uni0237": {(0, "e"): "tropfen"},
        "q": {(0, "e"): "keine"},
        "r": {(1, "e"): "tropfen"},
        "t": {(0, "a"): "keine"},
        "u": {(0, "e"): "rechts"},
        "y": {(0, "e"): "links"},
        "z": {(0, "a"): "bart_unten", (1, "e"): "bart_oben"},
        "florin": {(0, "a"): "tropfen", (0, "e"): "tropfen"},
        "E": {(1, "e"): "bart_unten", (2, "e"): "bart_mitte", (3, "e"): "bart_oben"},
        "F": {(1, "e"): "bart_unten", (2, "e"): "bart_mitte"},
        "G": {(0, "e"): "keine"},
        "J": {(0, "e"): "tropfen"},
        "Q": {},
        "L": {(1, "e"): "bart_oben"},
        "M": {(0, "e"): "links_oben", (1, "e"): "rechts_oben"},
        "N": {(0, "e"): "links_oben", (1, "a"): "keine"},
        "Eng": {(0, "e"): "links_oben"},
        "T": {(0, "a"): "bart_unten", (0, "e"): "bart_unten"},
        "Z": {(0, "a"): "bart_unten", (1, "e"): "bart_oben"},
        "AE": {(2, "e"): "bart_unten", (3, "e"): "bart_mitte", (4, "e"): "bart_oben"},
        "OE": {(2, "e"): "bart_unten", (3, "e"): "bart_mitte", (4, "e"): "bart_oben"},
        "two": {(0, "a"): "tropfen", (1, "e"): "bart_oben"},
        "three": {(0, "a"): "tropfen", (1, "e"): "tropfen"},
        "five": {(2, "e"): "tropfen"},
        "six": {(1, "e"): "tropfen"},
        "seven": {(0, "a"): "bart_unten"},
        "nine": {(1, "e"): "tropfen"},
        "question": {(0, "a"): "tropfen"},
    }
    # Zeichen, deren freie Schrägen Serifen tragen; in ihnen sind die steigenden Schrägen dünn
    SCHRAEG_SERIFEN = set("vwxykAKRVWXY") | {"kgreenlandic", "AE"}
    # dünne Stämme: der linke von M, beide von N und Ŋ; dazu die steigende Schräge von M
    DUENN = {"M": (0, 3), "N": (0, 1), "Eng": (0, 2)}
    # Versalien tragen etwas längere Serifen (auch damit sich I und l deutlich unterscheiden)
    VERSAL_LAENGE = 1.15
    # Buchstaben ohne selbsttätige Serifen
    OHNE = {"eth"}


R = Rezepte()
for _name, _f in T.R.items():
    R[_name] = serifen.werkstatt(_name, _f, Regeln, Param)
z = R.z


def eigen(*namen):
    """Eigenes Rezept dieser Schrift; die Serifen-Werkstatt setzt wie bei allen anderen an."""
    def deko(f):
        for n in namen:
            R[n] = serifen.werkstatt(n, f, Regeln, Param)
        return f
    return deko


# =============================================================== eigene Rezepte
@eigen("l")
def _l(P):
    """l: gerader Stamm mit Kopf- und Fußserife (Moritz Beat endet unten im Bogen)."""
    g = G(P); W = 2 * P.hx
    g.strich(Pfad(P.hx, 0).v(P.asc))
    g.merk["stamm"] = P.hx
    g.ank("top", P.hx, P.asc); g.ank("bottom", P.hx, 0)
    return g.fertig(P.sg, W, P.sg)


# Das a im æ endet unten ohne Serife: Rechts schließt das e an.
_a_verbund = serifen.werkstatt("a", T.R["a"], Regeln, Param, eigen={(0, "a"): "tropfen"})


def _verbund(P, links, rechts, ueberlapp):
    """Zwei Zeichen dieser Schrift zu einem verbunden (wie in Moritz Beat, mit den Formen von Moritz Rhythm)."""
    g = G(P)
    a = (_a_verbund if links == "a" else R[links])(P)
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


@eigen("g")
def _g(P):
    """g: zweistöckig. Oben ein kleiner Bauch mit Ohr, darunter ein breiter, geschlossener Bogen
    unter der Grundlinie; dazwischen ein Hals, der links aus dem Bauch fällt und flach in den
    Bogen einläuft."""
    g = G(P); st = P.stift; W = P.w(520)
    xl, xr = st.hx + W * 0.04, W * 0.80 - st.hx
    yb, yt = P.xh * 0.30 + st.hy, P.xh + P.os - st.hy
    g.strich(T.oval(xl, xr, yb, yt, P.k))
    # Ohr: aus dem Bauch oben rechts flach nach rechts
    xo = xr - st.hx * 0.2
    g.strich(Pfad(xo, P.xh * 0.80).kurve((xr + W * 0.06, P.xh * 0.97), (W * 0.84, P.xh * 1.0), (W - st.hx * 0.5, P.xh * 0.99), s=0.9))
    # unterer Bogen
    ylt, ylb = P.xh * 0.05, P.desc + st.hy
    g.strich(T.oval(st.hx, W - st.hx, ylb, ylt + st.hy * 0.5, P.k))
    # Hals: vom Bauch unten links zur Oberseite des Bogens
    xm = (xl + xr) / 2.0
    g.strich(Pfad(xm - W * 0.10, yb + st.hy * 0.2, s=P.jt).kurve((xl - W * 0.02, yb - P.xh * 0.04), (xl + W * 0.02, ylt + st.hy * 0.5),
                                                                 (W * 0.42, ylt + st.hy * 0.5), s=1.0))
    return g.fertig(P.sr * 0.9, W, P.so * 0.6)


@eigen("J")
def _J(P):
    """J: der Bogen reicht unter die Grundlinie."""
    g = G(P); st = P.stift_v; W = P.w(430)
    xr = W - st.hx
    yb = -P.cap * 0.14 + st.hy
    xm = W * 0.44
    ry = (xr - xm) * 1.05
    p = Pfad(xr, P.cap).v(yb + ry).bogen(xm, yb, "v", P.k)
    p.ell(xm, yb + ry, xm - st.hx * 0.9, ry, 270, 210, P.kf)
    g.strich(p, st)
    g.ank("top", xr, P.cap)
    return g.fertig(P.so, W, P.sg * 1.1)


@eigen("Q")
def _Q(P):
    """Q: der Schwanz setzt unten an, schwingt flach unter der Grundlinie nach rechts aus
    und wird dabei dünn."""
    g = G(P); st = P.stift_v; W = P.w(708)
    yb = -P.os + st.hy                               # Mittellinie des Bogens unten
    g.strich(T.oval(st.hx, W - st.hx, yb, P.cap + P.os - st.hy, P.k + 0.01), st)
    # Der Schwanz beginnt auf der Mittellinie des Bogens und bleibt mit seiner Oberkante unter dessen
    # Innenkante: Er ragt nicht in die Rundung hinein und schließt unten am Bogen ab.
    ss = Stift(st.hx * 0.9, st.hy)
    x0 = W * 0.50                                    # tiefster Punkt des Bogens
    xe = W * 1.04
    # am Ansatz so dünn wie der Bogen unten, dann schwellend, zur Spitze wieder dünn
    xm, ym = W * 0.72, -P.cap * 0.105
    g.strich(Pfad(x0, yb, s=0.80).kurve((W * 0.58, yb - P.cap * 0.01), (W * 0.64, ym + P.cap * 0.045), (xm, ym), s=1.30)
             .kurve((W * 0.82, ym - P.cap * 0.05), (W * 0.92, -P.cap * 0.165), (xe, -P.cap * 0.16), s=0.40), ss,
             a=Kappe(SENKRECHT, 0.0))
    g.fertig(P.sr * 1.1, W, P.sr * 1.1)
    # Der Schwanz darf in den Raum des nächsten Zeichens ragen: Nachbreite ab der Rundung
    rechts = g.koerper[1] + P.sr * 1.1
    g.breite = rechts
    return g


# Winkel der Bogenenden von C und G: weiter herumgezogen als in Moritz Beat (40 Grad). Das Ende
# läuft dadurch flacher aus; das quer geschnittene Ende steht ruhig und ohne Lippe.
C_OBEN, C_UNTEN = 56.0, -52.0


@eigen("C")
def _C(P):
    g = G(P); st = P.stift_v; W = P.w(640)
    g.strich(T.c_pfad(P, W, P.cap, st, C_OBEN, C_UNTEN), st)
    return g.fertig(P.sr * 1.1, W, P.so)


@eigen("G")
def _G(P):
    g = G(P); st = P.stift_v; W = P.w(680)
    xl, xr = st.hx, W - st.hx
    yt, yb = P.cap + P.os - st.hy, -P.os + st.hy
    xm = (xl + xr) / 2.0 + W * 0.02
    ym = P.cap / 2.0
    rx, ry = xr - st.hx * 0.1 - xm, yt - ym
    ybar = P.cap * 0.46
    p = Pfad(*ellpunkt(xm, ym, rx, ry, C_OBEN)).ell(xm, ym, rx, ry, C_OBEN, 90, P.kf)
    p.bogen(xl, ym, "h", P.k).bogen(xm, yb, "v", P.k).bogen(xr, ybar * 0.62, "h", P.k).v(ybar + st.hy * 0.96)
    g.strich(p, st)
    g.strich(Pfad(W * 0.50, ybar).h(xr), Stift(st.hx, st.hy * 0.96))
    return g.fertig(P.sr * 1.1, W, P.sg * 0.95)
