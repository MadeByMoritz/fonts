# Author: Moritz
# Kleine Zeichensprache: Ein Zeichen ist eine Folge von Mittellinien. Dieser Kern macht daraus mit
# dem Stift von Moritz Beat Umrisse. Alle Entscheidungen (Ecken, Kappen, Anschlüsse) fallen an den
# Entwurfskoordinaten, nie an Werten des Schnitts; darum sind alle Master punktgleich aufgebaut.
#
#   M x y   Strich beginnen           L x y    Gerade            H x / V y   waagerecht / senkrecht
#   R x y r Ecke bei (x,y) mit Radius r, danach geht es weiter (L, H, V oder R)
#   AH x y  Viertelbogen zu (x,y), Start waagerecht      AV x y  Viertelbogen, Start senkrecht
#   Q cx cy x y   quadratische Kurve  C a b c d x y  kubische Kurve     Z  schließen
#   O cx cy rx ry   Ring (Mittellinie)      P cx cy [d]  Punkt (d = Faktor, 1 = i-Punkt)
#   F x y x y x y ...   gefülltes Vieleck    ~  vor M: Strich mit stumpfen Enden ohne Verlängerung
#   S f     Strichstärke-Faktor für die folgenden Striche (S 1 = normal)
import math
import re

from baukasten.geometrie import (Pfad, Stift, Kappe, KREIS, ellipse, strichumriss, kubik_punkt,
                                 vsub, vlen, veinh, vmitte, _tangenten, vkreuz)

W = (1.0, 0.0)
SK = (0.0, 1.0)
_TOK = re.compile(r"[A-Z]+|~|-?\d*\.?\d+")
_ARG = {"M": 2, "L": 2, "H": 1, "V": 1, "R": 3, "AH": 2, "AV": 2, "Q": 4, "C": 6, "Z": 0, "O": 4, "S": 1}


class DslFehler(ValueError):
    pass


class Strich:
    __slots__ = ("start", "seg", "zu", "s", "stumpf")

    def __init__(self, x, y, s, stumpf):
        self.start, self.seg, self.zu, self.s, self.stumpf = (x, y), [], False, s, stumpf

    @property
    def pos(self):
        return self.seg[-1][-1] if self.seg else self.start

    def knoten(self):
        return [self.start] + [g[-1] for g in self.seg]


def lese(text):
    """Text -> (Striche, Flächen). Flächen: ('P', x, y, d) oder ('F', punkte)."""
    t = _TOK.findall(text)
    rest = _TOK.sub("", text)
    if rest.strip(" ,\n\t;"):
        raise DslFehler("unbekannte Zeichen %r" % rest.strip()[:20])
    i, striche, flaechen, cur, ecke, sf, stumpf = 0, [], [], None, None, 1.0, False

    def linie(x, y):
        nonlocal ecke
        if ecke is not None:
            (ex, ey), r = ecke
            ecke = None
            a = cur.pos
            v = (ex, ey)
            r1, r2 = min(r, vlen(vsub(v, a))), min(r, vlen(vsub((x, y), v)))
            din, dout = veinh(vsub(v, a)), veinh(vsub((x, y), v))
            pa = (ex - din[0] * r1, ey - din[1] * r1)
            pb = (ex + dout[0] * r2, ey + dout[1] * r2)
            gerade(pa)
            cur.seg.append(("C", vmitte(pa, v, 0.6), vmitte(pb, v, 0.6), pb))
        gerade((x, y))

    def gerade(p):
        if vlen(vsub(p, cur.pos)) > 0.5:
            cur.seg.append(("L", p))

    while i < len(t):
        c = t[i]
        i += 1
        if c == "~":
            stumpf = True
            continue
        if not c.isalpha():
            raise DslFehler("Zahl %s ohne Befehl" % c)
        z = []
        while i < len(t) and not t[i].isalpha() and t[i] != "~":
            z.append(float(t[i]))
            i += 1
        if c == "P":
            if len(z) not in (2, 3):
                raise DslFehler("P braucht 2 oder 3 Zahlen")
            flaechen.append(("P", z[0], z[1], z[2] if len(z) == 3 else 1.0))
            continue
        if c == "F":
            if len(z) < 6 or len(z) % 2:
                raise DslFehler("F braucht mindestens 3 Punkte")
            flaechen.append(("F", list(zip(z[::2], z[1::2]))))
            continue
        n = _ARG.get(c)
        if n is None:
            raise DslFehler("unbekannter Befehl %s" % c)
        if (n == 0 and z) or (n and (not z or len(z) % n)):
            raise DslFehler("%s braucht %d Zahlen, hat %d" % (c, n, len(z)))
        if c == "S":
            sf = z[0]
            continue
        if c == "O":
            for k in range(0, len(z), 4):
                x, y, rx, ry = z[k:k + 4]
                s = Strich(x + rx, y, sf, False)
                q = 0.60
                for (px, py), e, (nx, ny) in (((x + rx, y), (x + rx, y + ry), (x, y + ry)),
                                              ((x, y + ry), (x - rx, y + ry), (x - rx, y)),
                                              ((x - rx, y), (x - rx, y - ry), (x, y - ry)),
                                              ((x, y - ry), (x + rx, y - ry), (x + rx, y))):
                    s.seg.append(("C", vmitte((px, py), e, q), vmitte((nx, ny), e, q), (nx, ny)))
                s.zu = True
                striche.append(s)
            continue
        if c == "M":
            cur = Strich(z[0], z[1], sf, stumpf)
            stumpf = False
            ecke = None
            striche.append(cur)
            for k in range(2, len(z), 2):
                linie(z[k], z[k + 1])
            continue
        if cur is None:
            raise DslFehler("%s vor M" % c)
        if c == "Z":
            linie(*cur.start)
            cur.zu = True
            cur = None
            continue
        for k in range(0, len(z), n):
            a = z[k:k + n]
            if c == "L":
                linie(*a)
            elif c == "H":
                linie(a[0], ecke[0][1] if ecke else cur.pos[1])
            elif c == "V":
                linie(ecke[0][0] if ecke else cur.pos[0], a[0])
            elif c == "R":
                if ecke:
                    e2 = ecke[0]
                    m = vmitte(e2, (a[0], a[1]))
                    linie(*m)
                ecke = ((a[0], a[1]), a[2])
            else:
                if ecke:
                    linie(*ecke[0])
                p0 = cur.pos
                if c in ("AH", "AV"):
                    e = (a[0], p0[1]) if c == "AH" else (p0[0], a[1])
                    cur.seg.append(("C", vmitte(p0, e, 0.6), vmitte((a[0], a[1]), e, 0.6), (a[0], a[1])))
                elif c == "Q":
                    q = (a[0], a[1])
                    e = (a[2], a[3])
                    cur.seg.append(("C", vmitte(p0, q, 2 / 3), vmitte(e, q, 2 / 3), e))
                else:
                    cur.seg.append(("C", (a[0], a[1]), (a[2], a[3]), (a[4], a[5])))
    striche = [s for s in striche if s.seg]
    return striche, flaechen


# ---------------------------------------------------------------- Auswertung im Entwurfsraum
def _flach(s):
    p = [s.start]
    for g in s.seg:
        a = p[-1]
        if g[0] == "L":
            p.append(g[1])
        else:
            p.extend(kubik_punkt(a, g[1], g[2], g[3], j / 8) for j in range(1, 9))
    return p


def _abstand(q, a, b):
    d = vsub(b, a)
    l2 = d[0] * d[0] + d[1] * d[1]
    t = 0.0 if l2 < 1e-9 else max(0.0, min(1.0, ((q[0] - a[0]) * d[0] + (q[1] - a[1]) * d[1]) / l2))
    return math.hypot(q[0] - a[0] - t * d[0], q[1] - a[1] - t * d[1]), d


class Ende:
    __slots__ = ("fest", "ecke", "duenn", "partner")

    def __init__(self):
        self.fest = False       # liegt mitten auf einem anderen Strich: nicht verlängern
        self.ecke = False       # trifft das Ende eines anderen Strichs: Ecke füllen
        self.partner = None     # Richtung des anderen Strichs an einer Ecke
        self.duenn = False      # Bogen läuft tangential in einen Stamm: ausdünnen


def zerlege(striche, spitz=True, scharf=False):
    """Teilt spitze Scheitel (v, Λ) in zwei Striche; die Enden werden dann waagerecht geschnitten."""
    out = []
    for s in striche:
        if s.zu or not (spitz or scharf):
            out.append(s)
            continue
        cur = Strich(s.start[0], s.start[1], s.s, s.stumpf)
        for i, g in enumerate(s.seg):
            cur.seg.append(g)
            if scharf and i + 1 < len(s.seg):                 # sehr spitze Ecken (auch an Bögen): keine langen Dornen
                v = s.start if i == 0 else s.seg[i - 1][-1]
                a, b = _tangenten(v, g)[1], _tangenten(g[-1], s.seg[i + 1])[0]
                if a[0] * b[0] + a[1] * b[1] < -0.45:
                    out.append(cur)
                    cur = Strich(g[-1][0], g[-1][1], s.s, s.stumpf)
                    continue
            if spitz and i + 1 < len(s.seg) and g[0] == "L" and s.seg[i + 1][0] == "L":
                a = veinh(vsub(g[1], s.start if i == 0 else s.seg[i - 1][-1]))
                b = veinh(vsub(s.seg[i + 1][1], g[1]))
                if a[1] * b[1] < -0.15 and a[0] * b[0] + a[1] * b[1] < 0.17:
                    out.append(cur)
                    cur = Strich(g[1][0], g[1][1], s.s, s.stumpf)
        out.append(cur)
    return out


def enden(striche, tol):
    """Klassifiziert die offenen Enden aller Striche."""
    fl = [_flach(s) for s in striche]
    erg = []
    for i, s in enumerate(striche):
        paar = (Ende(), Ende())
        erg.append(paar)
        if s.zu:
            continue
        kn = s.knoten()
        for e, (q, g, p0) in enumerate(((s.start, s.seg[0], s.start), (s.pos, s.seg[-1], kn[-2]))):
            t = _tangenten(p0, g)[e]
            if s.stumpf:
                paar[e].fest = True
                continue
            for j, o in enumerate(striche):
                if j == i:
                    continue
                if not o.zu and min(vlen(vsub(q, o.start)), vlen(vsub(q, o.pos))) <= tol:
                    paar[e].ecke = True
                    paar[e].fest = False
                    vorn = vlen(vsub(q, o.start)) <= vlen(vsub(q, o.pos))
                    ko = o.knoten()
                    paar[e].partner = _tangenten(ko[0] if vorn else ko[-2], o.seg[0 if vorn else -1])[0 if vorn else 1]
                    break
                for a, b in zip(fl[j], fl[j][1:]):
                    d, r = _abstand(q, a, b)
                    if d <= tol:
                        paar[e].fest = True
                        if g[0] == "C" and abs(vkreuz(t, veinh(r))) < 0.35:
                            paar[e].duenn = True
                        break
                if paar[e].fest:
                    break
    return erg


# ---------------------------------------------------------------- Umriss
def ziehe(striche, info, f, stift, jt=1.0, rho=0.0, weich=True, zonen=None, verlaengern=True, runde=None):
    """Striche (Entwurf) -> Konturen. f bildet Entwurfspunkte auf Mittellinien des Schnitts ab.
    zonen: Höhen, an denen Schrägen waagerecht geschnitten werden. runde: Überhang-Funktion."""
    konturen = []
    for s, (ea, ee) in zip(striche, info):
        st = stift if s.s == 1.0 else stift.mal(s.s)
        p = Pfad(*f(s.start), s=jt if ea.duenn else 1.0)
        for g in s.seg:
            if g[0] == "L":
                p.linie(*f(g[1]))
            else:
                p.kurve(f(g[1]), f(g[2]), f(g[3]))
        if ee.duenn:
            p.s[-1] = jt
        if s.zu:
            p.zu = True
            if p.pos != p.start and vlen(vsub(p.pos, p.start)) > 1e-6:
                p.linie(*p.start)
            konturen.extend(strichumriss(p, st, None, None, rho, weich))
            continue
        kn = s.knoten()
        kappen = []
        for e, end in enumerate((ea, ee)):
            g = s.seg[0] if e == 0 else s.seg[-1]
            td = _tangenten(kn[0] if e == 0 else kn[-2], g)[e]
            y = kn[0][1] if e == 0 else kn[-1][1]
            pk = p.knoten()
            t = _tangenten(pk[0] if e == 0 else pk[-2], p.seg[0] if e == 0 else p.seg[-1])[e]
            schnitt = None
            laenge = 0.0
            if not end.fest and verlaengern:
                if g[0] == "L" and zonen and any(abs(y - z) < 1.5 for z in zonen) and 0.30 < abs(td[1]) < 0.995:
                    schnitt = W
                    laenge = st.hy / max(abs(t[1]), 0.25)
                    if end.ecke:
                        # Ecke mit einem anderen Strich: Ende senkrecht auf die Außenkante rücken; neben einem
                        # geraden Strich so weit einrücken, dass die Schräge nicht über ihn hinausragt
                        hz = -1.0 if t[1] < 0 else 1.0
                        if e == 0:
                            hz = -hz
                        dx = 0.0
                        if abs(end.partner[0]) < 0.1 or abs(end.partner[1]) < 0.1:
                            hw = math.hypot(st.hx * t[1], st.hy * t[0]) / max(abs(t[1]), 0.25)
                            inn = (-1.0 if e else 1.0) * (1.0 if t[0] > 0 else -1.0)
                            dx = inn * max(0.0, hw - st.hx)
                        alt = p.start if e == 0 else p.pos
                        neu = (alt[0] + dx, alt[1] + hz * st.hy)
                        if e == 0:
                            p.start = neu
                        else:
                            p.seg[-1] = ("L", neu)
                        kappen.append(Kappe(schnitt))
                        continue
                else:
                    laenge = math.hypot(st.hx * t[0], st.hy * t[1])
            elif end.ecke and not verlaengern:
                laenge = math.hypot(st.hx * t[0], st.hy * t[1])
            if laenge:
                if e == 0:
                    q = (p.start[0] - t[0] * laenge, p.start[1] - t[1] * laenge)
                    if g[0] == "L":
                        p.start = q
                    else:
                        p.seg.insert(0, ("L", p.start))
                        p.s.insert(0, p.s[0])
                        p.start = q
                else:
                    q = (p.pos[0] + t[0] * laenge, p.pos[1] + t[1] * laenge)
                    if g[0] == "L":
                        p.seg[-1] = ("L", q)
                    else:
                        p.linie(q[0], q[1], p.s[-1])
            kappen.append(Kappe(schnitt))
        konturen.extend(strichumriss(p, st, kappen[0], kappen[1], rho, weich))
    return konturen


def grenzen(striche, flaechen, punkt=0.0):
    xs, ys = [], []
    for s in striche:
        for x, y in _flach(s):
            xs.append(x)
            ys.append(y)
    for fl in flaechen:
        if fl[0] == "P":
            xs += [fl[1] - punkt * fl[3], fl[1] + punkt * fl[3]]
            ys += [fl[2] - punkt * fl[3], fl[2] + punkt * fl[3]]
        else:
            xs += [q[0] for q in fl[1]]
            ys += [q[1] for q in fl[1]]
    return (min(xs), min(ys), max(xs), max(ys)) if xs else None
