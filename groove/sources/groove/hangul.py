# Author: Moritz
# Hangul: alle 11172 Silben aus eigenen Jamo-Mittellinien. Jede Silbe besteht aus Komponenten
# (Anlaut, Vokal, Auslaut), die für die Lage in der Silbe eigens ausgezogen sind. Die Zerlegung ist
# die Rechenvorschrift des Unicode-Standards (S = 0xAC00 + (L*21 + V)*28 + T).
from baukasten.geometrie import Stift
from baukasten.glyphe import Glyphe
from baukasten.rezept import interp
from . import dsl
from .han.satz import Teil, abbildung

L = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"
V = "ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ"
T = ["", "ㄱ", "ㄲ", "ㄳ", "ㄴ", "ㄵ", "ㄶ", "ㄷ", "ㄹ", "ㄺ", "ㄻ", "ㄼ", "ㄽ", "ㄾ", "ㄿ", "ㅀ", "ㅁ", "ㅂ", "ㅄ",
     "ㅅ", "ㅆ", "ㅇ", "ㅈ", "ㅊ", "ㅋ", "ㅌ", "ㅍ", "ㅎ"]
FORM = {
    "ㄱ": "M 6 8 H 92 V 94", "ㄱ:v": "M 6 8 H 90 Q 88 66 34 96",
    "ㄴ": "M 8 4 V 92 H 96", "ㄷ": "M 94 8 H 8 V 92 H 96",
    "ㄹ": "M 6 6 H 92 V 49 H 8 V 94 H 96", "ㅁ": "M 8 8 H 92 V 92 H 8 Z",
    "ㅂ": "M 10 4 V 94 H 90 V 4 M 10 48 H 90",
    "ㅅ": "M 50 4 Q 48 62 4 96 M 50 36 Q 62 78 97 96", "ㅇ": "O 50 50 44 44",
    "ㅈ": "M 8 8 H 92 M 50 8 Q 47 64 4 96 M 51 40 Q 63 80 97 96",
    "ㅊ": "M 30 3 H 70 M 6 26 H 94 M 50 26 Q 47 74 4 97 M 51 50 Q 63 84 97 97",
    "ㅋ": "M 6 8 H 92 V 94 M 6 48 H 92", "ㅋ:v": "M 6 8 H 90 Q 88 66 34 96 M 6 46 H 82",
    "ㅌ": "M 94 6 H 8 V 94 H 96 M 8 49 H 90", "ㅍ": "M 5 8 H 95 M 3 92 H 97 M 29 8 V 92 M 71 8 V 92",
    "ㅎ": "M 30 3 H 70 M 4 25 H 96 M 82 69 AV 50 97 AH 18 69 AV 50 42 AH 82 69 Z",
}
PAAR = {"ㄲ": "ㄱㄱ", "ㄸ": "ㄷㄷ", "ㅃ": "ㅂㅂ", "ㅆ": "ㅅㅅ", "ㅉ": "ㅈㅈ", "ㄳ": "ㄱㅅ", "ㄵ": "ㄴㅈ", "ㄶ": "ㄴㅎ", "ㄺ": "ㄹㄱ",
        "ㄻ": "ㄹㅁ", "ㄼ": "ㄹㅂ", "ㄽ": "ㄹㅅ", "ㄾ": "ㄹㅌ", "ㄿ": "ㄹㅍ", "ㅀ": "ㄹㅎ", "ㅄ": "ㅂㅅ"}
_teile = {}


def teil(k):
    if k not in _teile:
        _teile[k] = Teil(k, FORM[k], {})
    return _teile[k]


# --- Lage: Vokal -> Art und Fach des Anlauts (x0, y0, x1, y1), Mittellinien, y nach oben
STAMM = {"ㅣ": (820,), "ㅏ": (735,), "ㅑ": (735,), "ㅓ": (835,), "ㅕ": (835,), "ㅐ": (680, 862), "ㅒ": (680, 862),
         "ㅔ": (706, 870), "ㅖ": (706, 870)}
ANLAUT_X1 = {"ㅣ": 640, "ㅏ": 580, "ㅑ": 580, "ㅓ": 560, "ㅕ": 560, "ㅐ": 540, "ㅒ": 540, "ㅔ": 500, "ㅖ": 500}
MISCH = {"ㅘ": "ㅗㅏ", "ㅙ": "ㅗㅐ", "ㅚ": "ㅗㅣ", "ㅝ": "ㅜㅓ", "ㅞ": "ㅜㅔ", "ㅟ": "ㅜㅣ", "ㅢ": "ㅡㅣ"}
OBEN, TIEF, LI, RE = 838.0, -78.0, 60.0, 940.0


def anlautfach(v, t):
    if v in STAMM:
        return ("v", (LI + 20, 400 if t else 110, ANLAUT_X1[v], 800 if t else 770))
    if v in MISCH:
        h, s = MISCH[v]
        x1 = {"ㅣ": 590, "ㅏ": 550, "ㅓ": 545, "ㅐ": 510, "ㅔ": 500}[s]
        y0 = {"ㅗ": 590, "ㅜ": 610, "ㅡ": 500}[h] if t else {"ㅗ": 400, "ㅜ": 420, "ㅡ": 330}[h]
        return ("h", (LI + 40, y0, x1, 815))
    y0 = {"ㅗ": 575, "ㅛ": 575, "ㅜ": 585, "ㅠ": 585, "ㅡ": 520}[v] if t else {"ㅗ": 380, "ㅛ": 380, "ㅜ": 400, "ㅠ": 400, "ㅡ": 290}[v]
    return ("h", (190, y0, 810, 828))


def auslautfach(v):
    if v in STAMM:
        return (170, TIEF, 850, 235)
    if v in MISCH:
        return (170, TIEF, 850, 205)
    return (180, TIEF, 820, 200)


def _senkrecht(s, y0, y1, m, d):
    x = STAMM[s]
    out = ["M %g %g V %g" % (q, y1, y0) for q in x]
    doppelt = s in "ㅑㅕㅒㅖ"
    ys = (m + d, m - d) if doppelt else (m,)
    for y in ys:
        if s in "ㅏㅑ":
            out.append("M %g %g H %g" % (x[0], y, RE))
        elif s in "ㅓㅕ":
            out.append("M %g %g H %g" % (x[0] - 175, y, x[0]))
        elif s in "ㅐㅒ":
            out.append("M %g %g H %g" % (x[0], y, x[1]))
        elif s in "ㅔㅖ":
            out.append("M %g %g H %g" % (x[0] - 145, y, x[0]))
    return out


def _waagerecht(h, x0, x1, t, misch):
    m = (x0 + x1) / 2
    a = (x1 - x0) * 0.17
    if h in "ㅗㅛ":
        y, o = (350, 500) if t else ((130, 325) if misch else (30, 290))
        if misch and t:
            y, o = 385, 520
        return ["M %g %g H %g" % (x0, y, x1)] + ["M %g %g V %g" % (q, o, y) for q in ((m,) if h == "ㅗ" else (m - a, m + a))]
    if h in "ㅜㅠ":
        y, o = (470, 300) if t else ((290, -50) if misch else (235, TIEF))
        if misch and t:
            y, o = 485, 320
        return ["M %g %g H %g" % (x0, y, x1)] + ["M %g %g V %g" % (q, y, o) for q in ((m,) if h == "ㅜ" else (m - a, m + a))]
    y = (385 if t else 190) if misch else (365 if t else 90)
    return ["M %g %g H %g" % (x0, y, x1)]


def vokal_text(v, t):
    y0 = 310 if t else TIEF
    if v in STAMM:
        return _senkrecht(v, y0, OBEN, 590 if t else 400, 62 if t else 105)
    if v in MISCH:
        h, s = MISCH[v]
        x1 = {"ㅣ": 690, "ㅏ": 640, "ㅓ": 700, "ㅐ": 590, "ㅔ": 600}[s]
        if h == "ㅜ" and s in "ㅓㅔ":
            m = 395 if t else 130
        else:
            m = 640 if t else 470
        return _waagerecht(h, 50, x1, t, True) + _senkrecht(s, y0, OBEN, m, 60)
    return _waagerecht(v, LI, RE, t, False)


def stift(P, f=1.0):
    w = P.gewicht
    return Stift(interp(w, {200: 18, 400: 38, 700: 64}) * f, interp(w, {200: 17, 400: 32, 700: 51}) * f)


def _setze(P, g, k, box, art=""):
    """Jamo k (auch doppelt) in ein Fach."""
    st0 = stift(P)
    if k in PAAR:
        a, b = PAAR[k]
        x0, y0, x1, y1 = box
        l = 2 * st0.hx * 0.8 + 38
        fa = teil(a).nx + 0.8
        fb = teil(b).nx + 0.8
        m = x0 + (x1 - x0 - l) * fa / (fa + fb)
        _setze(P, g, a, (x0, y0, m, y1), art)
        _setze(P, g, b, (m + l, y0, x1, y1), art)
        return
    t = teil(k + ":" + art if k + ":" + art in FORM else k)
    bw, bh = box[2] - box[0], box[3] - box[1]
    if k == "ㅇ":                                     # Ring nicht zu breit ziehen
        d = min(bw, bh * 1.25)
        m = (box[0] + box[2]) / 2
        box = (m - d / 2, box[1], m + d / 2, box[3])
    fx = min(1.0, 0.60 * bw / max(t.nx - 0.4, 0.6) / (2 * st0.hx))
    fy = min(1.0, 0.60 * bh / max(t.ny - 0.4, 0.6) / (2 * st0.hy))
    st = Stift(st0.hx * max(0.55, fx), st0.hy * max(0.55, fy))
    f = abbildung(t, (box[0] + st.hx * 0, box[1], box[2], box[3]))
    g.konturen.extend(dsl.ziehe(t.striche, t.info, f, st, 1.0, P.rho * 0.6, True, None, False))


def _glyphe(P):
    g = Glyphe(P)
    g.breite, g.koerper = 1000.0, (0.0, 1000.0)
    return g


def anlaut(P, k, fach):
    g = _glyphe(P)
    _setze(P, g, k, fach[1], fach[0])
    return g


def auslaut(P, k, fach):
    g = _glyphe(P)
    _setze(P, g, k, fach)
    return g


def vokal(P, v, t):
    g = _glyphe(P)
    st, _ = dsl.lese(" ".join(vokal_text(v, t)))
    f = lambda p: p
    s = stift(P, 1.0 if len(v) and v not in "ㅙㅞㅒㅖ" else 0.92)
    g.konturen.extend(dsl.ziehe(st, dsl.enden(st, 3.0), f, s, 1.0, P.rho * 0.6, True, None, False))
    return g


def baue(P):
    """Liefert (Komponenten, Silben): Name -> Glyphe."""
    komp, silben = {}, {}
    namen = {}
    for vi, v in enumerate(V):
        for t in (0, 1):
            n = "hg.v%02d%s" % (vi, "t" if t else "")
            komp[n] = vokal(P, v, t)
            fach = anlautfach(v, t)
            if fach not in namen:
                namen[fach] = "f%02d" % len(namen)
                for li, l in enumerate(L):
                    komp["hg.l%02d%s" % (li, namen[fach])] = anlaut(P, l, fach)
    fa = {}
    for v in V:
        q = auslautfach(v)
        if q not in fa:
            fa[q] = "abc"[len(fa)]
            for ti in range(1, 28):
                komp["hg.t%02d%s" % (ti, fa[q])] = auslaut(P, T[ti], q)
    for li in range(19):
        for vi, v in enumerate(V):
            for ti in range(28):
                t = 1 if ti else 0
                g = _glyphe(P)
                g.komponente("hg.l%02d%s" % (li, namen[anlautfach(v, t)]))
                g.komponente("hg.v%02d%s" % (vi, "t" if t else ""))
                if ti:
                    g.komponente("hg.t%02d%s" % (ti, fa[auslautfach(v)]))
                silben[0xAC00 + (li * 21 + vi) * 28 + ti] = g
    # einzelne Jamo (U+3131 ff.), dazu die verbindbaren Codepunkte auf dieselben Formen
    einzel = {}
    for k in set(L) | set(T[1:]):
        einzel[ord(k)] = auslaut(P, k, (170, 30, 830, 740))
    for v in V:
        g = _glyphe(P)
        g.konturen = [c for c in vokal(P, v, 0).konturen]
        einzel[ord(v)] = g
    return komp, silben, einzel
