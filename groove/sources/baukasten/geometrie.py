# Author: Moritz
# Geometrie-Kern: Skelettlinien (Pfad) werden mit einem elliptischen Stift zu
# geschlossenen Umrissen ausgezogen. Jeder Umriss der Schriften entsteht hier
# aus eigener Geometrie; es werden keine fremden Schriftdaten gelesen.
#
# Wichtig für die Interpolation: Die Punktstruktur eines Umrisses hängt nur vom
# Aufbau des Skeletts ab, nie von Zahlenwerten. So sind alle Master kompatibel.
import math

KREIS = 0.5523          # Griff-Faktor eines Viertelkreises als kubische Kurve


# ---------------------------------------------------------------- Vektoren
def vadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def vsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def vmul(a, s):
    return (a[0] * s, a[1] * s)


def vlen(a):
    return math.hypot(a[0], a[1])


def veinh(a):
    l = vlen(a)
    return (a[0] / l, a[1] / l) if l > 1e-9 else (0.0, 0.0)


def vkreuz(a, b):
    return a[0] * b[1] - a[1] * b[0]


def vlinks(t):
    """Linke Normale einer Richtung."""
    return (-t[1], t[0])


def vmitte(a, b, t=0.5):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def schnitt(p, d, q, e):
    """Schnittpunkt der Geraden p + t*d und q + s*e, None bei Parallelen."""
    den = vkreuz(d, e)
    if abs(den) < 1e-9:
        return None
    t = vkreuz(vsub(q, p), e) / den
    return (p[0] + t * d[0], p[1] + t * d[1])


# ---------------------------------------------------------------- Stift
class Stift:
    """Elliptischer Stift. hx = halbe Stärke senkrechter Striche,
    hy = halbe Stärke waagerechter Striche."""

    def __init__(self, hx, hy=None):
        self.hx = float(hx)
        self.hy = float(hx if hy is None else hy)

    def mal(self, f, fy=None):
        return Stift(self.hx * f, self.hy * (f if fy is None else fy))

    def kontakt(self, n, s=1.0):
        """Berührpunkt der Stift-Ellipse in Normalenrichtung n."""
        h = math.hypot(self.hx * n[0], self.hy * n[1])
        if h < 1e-9:
            return (0.0, 0.0)
        return (self.hx * self.hx * n[0] / h * s, self.hy * self.hy * n[1] / h * s)

    def staerke(self, t):
        """Volle Strichstärke quer zu einer Strichrichtung t."""
        n = vlinks(veinh(t))
        return 2 * math.hypot(self.hx * n[0], self.hy * n[1])


# ---------------------------------------------------------------- Pfad
class Pfad:
    """Skelettlinie aus Geraden und kubischen Kurven. Jeder Knoten trägt einen
    Faktor s für die Strichstärke an dieser Stelle (1 = volle Stärke)."""

    def __init__(self, x, y, s=1.0):
        self.start = (float(x), float(y))
        self.s = [s]
        self.seg = []
        self.zu = False

    @property
    def pos(self):
        return self.seg[-1][-1] if self.seg else self.start

    def linie(self, x, y, s=1.0):
        self.seg.append(("L", (float(x), float(y))))
        self.s.append(s)
        return self

    def h(self, x, s=1.0):
        return self.linie(x, self.pos[1], s)

    def v(self, y, s=1.0):
        return self.linie(self.pos[0], y, s)

    def kurve(self, c1, c2, p, s=1.0):
        self.seg.append(("C", tuple(map(float, c1)), tuple(map(float, c2)), tuple(map(float, p))))
        self.s.append(s)
        return self

    def bogen(self, x, y, erst, k=KREIS, k2=None, s=1.0):
        """Viertelbogen zum Punkt (x, y). erst='h': verlässt den aktuellen Punkt
        waagerecht, erst='v': senkrecht. k spannt den Bogen (0.5523 = Kreis,
        größer = eckiger)."""
        cx, cy = self.pos
        e = (x, cy) if erst == "h" else (cx, y)
        k2 = k if k2 is None else k2
        c1 = (cx + k * (e[0] - cx), cy + k * (e[1] - cy))
        c2 = (x + k2 * (e[0] - x), y + k2 * (e[1] - y))
        return self.kurve(c1, c2, (x, y), s)

    def ell(self, cx, cy, rx, ry, w0, w1, kf=1.0, s=1.0):
        """Ellipsenbogen um (cx, cy) vom Winkel w0 bis w1 (Grad, höchstens 90 Grad
        Spanne). Der aktuelle Punkt muss am Winkel w0 liegen. kf > 1 spannt eckiger."""
        a0, a1 = math.radians(w0), math.radians(w1)
        h = 4.0 / 3.0 * math.tan((a1 - a0) / 4.0) * kf
        p0 = self.pos
        p1 = (cx + rx * math.cos(a1), cy + ry * math.sin(a1))
        c1 = (p0[0] - h * rx * math.sin(a0), p0[1] + h * ry * math.cos(a0))
        c2 = (p1[0] + h * rx * math.sin(a1), p1[1] - h * ry * math.cos(a1))
        return self.kurve(c1, c2, p1, s)

    def schliesse(self):
        if vlen(vsub(self.pos, self.start)) > 1e-6:
            self.linie(self.start[0], self.start[1], self.s[0])
        else:
            self.s[-1] = self.s[0]
        self.zu = True
        return self

    def knoten(self):
        return [self.start] + [sg[-1] for sg in self.seg]

    def transformiert(self, f):
        p = Pfad(*f(self.start), s=self.s[0])
        p.s = list(self.s)
        p.zu = self.zu
        for sg in self.seg:
            p.seg.append((sg[0],) + tuple(f(q) for q in sg[1:]))
        return p

    def umgekehrt(self):
        kn = self.knoten()
        p = Pfad(*kn[-1], s=self.s[-1])
        for i in range(len(self.seg) - 1, -1, -1):
            sg = self.seg[i]
            if sg[0] == "L":
                p.linie(kn[i][0], kn[i][1], self.s[i])
            else:
                p.kurve(sg[2], sg[1], kn[i], self.s[i])
        p.zu = self.zu
        return p


def ellpunkt(cx, cy, rx, ry, w):
    a = math.radians(w)
    return (cx + rx * math.cos(a), cy + ry * math.sin(a))


def rundzug(pkt, k=KREIS, zu=False):
    """Linienzug mit abgerundeten Ecken. pkt: Liste (x, y[, r[, s]]).
    r = Eckradius an der Mittellinie (0 = spitze Ecke), s = Stärkefaktor."""
    pts = [(float(q[0]), float(q[1])) for q in pkt]
    rad = [(q[2] if len(q) > 2 else 0.0) for q in pkt]
    sk = [(q[3] if len(q) > 3 else 1.0) for q in pkt]
    n = len(pts)

    def ecke(i):
        v = pts[i]
        din = veinh(vsub(v, pts[(i - 1) % n]))
        dout = veinh(vsub(pts[(i + 1) % n], v))
        r = rad[i]
        return vsub(v, vmul(din, r)), vadd(v, vmul(dout, r))

    def lin(p, x, y, s):
        if vlen(vsub((x, y), p.pos)) > 0.01:
            p.linie(x, y, s)

    if zu:
        if rad[0] > 0:
            pa0, pb0 = ecke(0)
            p = Pfad(pb0[0], pb0[1], s=sk[0])
        else:
            p = Pfad(pts[0][0], pts[0][1], s=sk[0])
        folge = list(range(1, n)) + [0]
    else:
        p = Pfad(pts[0][0], pts[0][1], s=sk[0])
        folge = list(range(1, n))
    for i in folge:
        offen_ende = (not zu) and i == n - 1
        if rad[i] > 0 and not offen_ende:
            pa, pb = ecke(i)
            v = pts[i]
            lin(p, pa[0], pa[1], sk[i])
            p.kurve(vmitte(pa, v, k), vmitte(pb, v, k), pb, sk[i])
        else:
            lin(p, pts[i][0], pts[i][1], sk[i])
    if zu:
        p.schliesse()
    return p


# ---------------------------------------------------------------- Kurven-Hilfen
def _tangenten(p0, sg):
    if sg[0] == "L":
        t = veinh(vsub(sg[1], p0))
        return t, t
    c1, c2, p1 = sg[1], sg[2], sg[3]
    t0 = vsub(c1, p0)
    if vlen(t0) < 1e-6:
        t0 = vsub(c2, p0)
    if vlen(t0) < 1e-6:
        t0 = vsub(p1, p0)
    t1 = vsub(p1, c2)
    if vlen(t1) < 1e-6:
        t1 = vsub(p1, c1)
    if vlen(t1) < 1e-6:
        t1 = vsub(p1, p0)
    return veinh(t0), veinh(t1)


def kubik_punkt(p0, c1, c2, p1, t):
    m = 1 - t
    a, b, c, d = m * m * m, 3 * m * m * t, 3 * m * t * t, t * t * t
    return (a * p0[0] + b * c1[0] + c * c2[0] + d * p1[0],
            a * p0[1] + b * c1[1] + c * c2[1] + d * p1[1])


def kubik_richtung(p0, c1, c2, p1, t):
    m = 1 - t
    a, b, c = 3 * m * m, 6 * m * t, 3 * t * t
    return (a * (c1[0] - p0[0]) + b * (c2[0] - c1[0]) + c * (p1[0] - c2[0]),
            a * (c1[1] - p0[1]) + b * (c2[1] - c1[1]) + c * (p1[1] - c2[1]))


def kubik_teilen(p0, c1, c2, p1, t):
    """Teilt eine kubische Kurve am Parameter t (de Casteljau). Liefert zwei Kurven
    als (p0, c1, c2, p1)."""
    a = vmitte(p0, c1, t); b = vmitte(c1, c2, t); c = vmitte(c2, p1, t)
    d = vmitte(a, b, t); e = vmitte(b, c, t)
    m = vmitte(d, e, t)
    return (p0, a, d, m), (m, e, c, p1)


def kubik_laenge(p0, c1, c2, p1):
    """Näherung der Bogenlänge: Mittel aus Sehne und Kontrollpolygon."""
    return (vlen(vsub(p1, p0)) + vlen(vsub(c1, p0)) + vlen(vsub(c2, c1)) + vlen(vsub(p1, c2))) / 2.0


def _passe(qa, qb, t0, t1, m, a0, b0, verh):
    """Kubische Kurve von qa nach qb mit den Tangenten t0/t1, die bei t=0.5
    durch m läuft. Liefert die beiden Griffpunkte."""
    d = vmul(vsub(m, vmitte(qa, qb)), 8.0 / 3.0)
    det = -vkreuz(t0, t1)
    a = b = -1.0
    if abs(det) > 0.08:
        a = (d[0] * (-t1[1]) + t1[0] * d[1]) / det
        b = (t0[0] * d[1] - t0[1] * d[0]) / det
    sehne = vlen(vsub(qb, qa))
    if a <= 0.02 * sehne or b <= 0.02 * sehne or a > 1.5 * sehne or b > 1.5 * sehne:
        a, b = a0 * verh, b0 * verh
    return vadd(qa, vmul(t0, a)), vsub(qb, vmul(t1, b))


# ---------------------------------------------------------------- Strich -> Umriss
class Kappe:
    """Strichende. richtung = Schnittrichtung (None: quer zum Strich),
    rho = Rundung der beiden Ecken (None: Vorgabe des Strichs)."""

    def __init__(self, richtung=None, rho=None):
        self.richtung = richtung
        self.rho = rho


GEHRUNG = 4.0     # Begrenzung spitzer Ecken in Vielfachen der halben Strichstärke


def strichumriss(pfad, stift, anfang=None, ende=None, rho=0.0, weich=False):
    """Zieht eine Skelettlinie zum Umriss aus. Liefert eine Liste von Konturen
    (dict mit 'start' und 'seg'), außen gegen den Uhrzeigersinn.
    weich=True erzeugt an offenen Enden je zwei Eckrundungen (Struktur!)."""
    anfang = anfang or Kappe()
    ende = ende or Kappe()
    seg = pfad.seg
    n = len(seg)
    P = pfad.knoten()
    S = pfad.s
    tang = [_tangenten(P[i], seg[i]) for i in range(n)]
    hmax = max(stift.hx, stift.hy)

    def seite(vz):
        A = [vadd(P[i], stift.kontakt(vlinks(tang[i][0]), vz * S[i])) for i in range(n)]
        B = [vadd(P[i + 1], stift.kontakt(vlinks(tang[i][1]), vz * S[i + 1])) for i in range(n)]
        Q = [None] * (n + 1)

        def stoss(j, bi, ai):
            tin, tout = tang[bi][1], tang[ai][0]
            if abs(vkreuz(tin, tout)) < 0.02 and (tin[0] * tout[0] + tin[1] * tout[1]) > 0:
                return vmitte(B[bi], A[ai])
            x = schnitt(B[bi], tin, A[ai], tout)
            if x is None:
                return vmitte(B[bi], A[ai])
            d = vsub(x, P[j])
            grenze = GEHRUNG * hmax * max(S[j], 0.2)
            if vlen(d) > grenze:
                x = vadd(P[j], vmul(veinh(d), grenze))
            return x

        for j in range(1, n):
            Q[j] = stoss(j, j - 1, j)
        if pfad.zu:
            Q[0] = Q[n] = stoss(0, n - 1, 0)
        else:
            u0 = anfang.richtung or vlinks(tang[0][0])
            u1 = ende.richtung or vlinks(tang[n - 1][1])
            Q[0] = schnitt(A[0], tang[0][0], P[0], u0) or A[0]
            Q[n] = schnitt(B[n - 1], tang[n - 1][1], P[n], u1) or B[n - 1]
        return Q

    def strecke(Q, vz, i, qa=None, qb=None):
        """Versetztes Segment i von qa nach qb (Vorgabe Q[i], Q[i+1])."""
        qa = qa or Q[i]
        qb = qb or Q[i + 1]
        sg = seg[i]
        if sg[0] == "L":
            return ("L", qb)
        p0, c1, c2, p1 = P[i], sg[1], sg[2], sg[3]
        t0, t1 = tang[i]
        mp = kubik_punkt(p0, c1, c2, p1, 0.5)
        mt = veinh(kubik_richtung(p0, c1, c2, p1, 0.5))
        m = vadd(mp, stift.kontakt(vlinks(mt), vz * 0.5 * (S[i] + S[i + 1])))
        sehne0 = vlen(vsub(p1, p0)) or 1.0
        verh = vlen(vsub(qb, qa)) / sehne0
        h1, h2 = _passe(qa, qb, t0, t1, m, vlen(vsub(c1, p0)), vlen(vsub(p1, c2)), verh)
        return ("C", h1, h2, qb)

    def rueckwaerts(start, segs):
        """Kehrt eine Segmentfolge um. Liefert (neuer Start, Segmente)."""
        pts = [start] + [s[-1] for s in segs]
        out = []
        for i in range(len(segs) - 1, -1, -1):
            s = segs[i]
            if s[0] == "L":
                out.append(("L", pts[i]))
            else:
                out.append(("C", s[2], s[1], pts[i]))
        return pts[-1], out

    QL = seite(+1)
    QR = seite(-1)

    if pfad.zu:
        fl = 0.0
        for i in range(n):
            fl += vkreuz(P[i], P[i + 1])
        segL = [strecke(QL, +1, i) for i in range(n)]
        segR = [strecke(QR, -1, i) for i in range(n)]
        if fl >= 0:      # Skelett gegen den Uhrzeigersinn: rechts ist außen
            aussen = {"start": QR[0], "seg": segR}
            st, sg = rueckwaerts(QL[0], segL)
            innen = {"start": st, "seg": sg}
        else:
            st, sg = rueckwaerts(QL[0], segL)
            aussen = {"start": st, "seg": sg}
            innen = {"start": QR[0], "seg": segR}
        return [aussen, innen]

    # offener Strich: rechte Seite vorwärts, Endkappe, linke Seite rückwärts, Anfangskappe
    def radius(Q, i_knoten):
        """Rundungsradius einer Kappen-Ecke, begrenzt auf die verfügbaren Strecken."""
        q, p = Q[i_knoten], P[i_knoten]
        kap = anfang if i_knoten == 0 else ende
        r = rho if kap.rho is None else kap.rho
        nachbar = Q[1] if i_knoten == 0 else Q[n - 1]
        return max(0.0, min(r, 0.9 * vlen(vsub(p, q)), 0.45 * vlen(vsub(nachbar, q))))

    def gestutzt(Q, vz):
        """Versetzte Seite mit gestutzten Enden. Die Eckrundung setzt auf der Kurve selbst an
        (die Kurve wird am Parameter geteilt), nicht auf ihrer Tangente – so entsteht an engen
        Bögen keine Kerbe. Liefert (Startpunkt, Segmente, Kappenpunkt Anfang, Kappenpunkt Ende)."""
        segs = [strecke(Q, vz, i) for i in range(n)]
        r0, r1 = radius(Q, 0), radius(Q, n)
        start = Q[0]
        # Anfang stutzen
        if segs[0][0] == "L":
            start = vadd(Q[0], vmul(tang[0][0], r0))
        elif r0 > 0:
            k = (Q[0], segs[0][1], segs[0][2], segs[0][3])
            t = min(r0 / max(kubik_laenge(*k), 1e-6), 0.45)
            _, rechts = kubik_teilen(*k, t)
            start = rechts[0]
            segs[0] = ("C", rechts[1], rechts[2], rechts[3])
        # Ende stutzen
        anf = start if n == 1 else Q[n - 1]
        if segs[-1][0] == "L":
            segs[-1] = ("L", vsub(Q[n], vmul(tang[n - 1][1], r1)))
        elif r1 > 0:
            k = (anf, segs[-1][1], segs[-1][2], segs[-1][3])
            t = min(r1 / max(kubik_laenge(*k), 1e-6), 0.45)
            links, _ = kubik_teilen(*k, 1.0 - t)
            segs[-1] = ("C", links[1], links[2], links[3])
        k0 = vadd(Q[0], vmul(veinh(vsub(P[0], Q[0])), r0))
        k1 = vadd(Q[n], vmul(veinh(vsub(P[n], Q[n])), r1))
        return start, segs, k0, k1

    kontur = []
    if weich:
        rs, rsegs, rk0, rk1 = gestutzt(QR, -1)
        ls, lsegs, lk0, lk1 = gestutzt(QL, +1)
        re, le = rsegs[-1][-1], lsegs[-1][-1]
        start = rs
        kontur.extend(rsegs)
        kontur.append(("C", vmitte(re, QR[n], KREIS), vmitte(rk1, QR[n], KREIS), rk1))
        kontur.append(("L", lk1))
        kontur.append(("C", vmitte(lk1, QL[n], KREIS), vmitte(le, QL[n], KREIS), le))
        st, sg = rueckwaerts(ls, lsegs)
        kontur.extend(sg)
        kontur.append(("C", vmitte(ls, QL[0], KREIS), vmitte(lk0, QL[0], KREIS), lk0))
        kontur.append(("L", rk0))
        kontur.append(("C", vmitte(rk0, QR[0], KREIS), vmitte(rs, QR[0], KREIS), rs))
    else:
        start = QR[0]
        for i in range(n):
            kontur.append(strecke(QR, -1, i))
        kontur.append(("L", QL[n]))
        links = [strecke(QL, +1, i) for i in range(n)]
        st, sg = rueckwaerts(QL[0], links)
        kontur.extend(sg)
        kontur.append(("L", QR[0]))
    return [{"start": start, "seg": kontur}]


# ---------------------------------------------------------------- Flächen
def vieleck(pkt):
    """Geschlossene Fläche aus Eckpunkten (gegen den Uhrzeigersinn angeben)."""
    return {"start": pkt[0], "seg": [("L", p) for p in pkt[1:]]}


def rundrechteck(x0, y0, x1, y1, r, k=KREIS):
    """Gefülltes Rechteck mit runden Ecken, gegen den Uhrzeigersinn."""
    r = min(r, (x1 - x0) / 2.0, (y1 - y0) / 2.0)
    segs = []
    start = (x0 + r, y0)
    ecken = [((x1 - r, y0), (x1, y0), (x1, y0 + r)),
             ((x1, y1 - r), (x1, y1), (x1 - r, y1)),
             ((x0 + r, y1), (x0, y1), (x0, y1 - r)),
             ((x0, y0 + r), (x0, y0), (x0 + r, y0))]
    for pa, e, pb in ecken:
        segs.append(("L", pa))
        segs.append(("C", vmitte(pa, e, k), vmitte(pb, e, k), pb))
    return {"start": start, "seg": segs}


def ellipse(cx, cy, rx, ry, k=KREIS):
    """Gefüllte (Super-)Ellipse, gegen den Uhrzeigersinn."""
    start = (cx + rx, cy)
    q = [((cx + rx, cy), (cx + rx, cy + ry), (cx, cy + ry)),
         ((cx, cy + ry), (cx - rx, cy + ry), (cx - rx, cy)),
         ((cx - rx, cy), (cx - rx, cy - ry), (cx, cy - ry)),
         ((cx, cy - ry), (cx + rx, cy - ry), (cx + rx, cy))]
    segs = [("C", vmitte(pa, e, k), vmitte(pb, e, k), pb) for pa, e, pb in q]
    return {"start": start, "seg": segs}


def kontur_umkehren(k):
    pts = [k["start"]] + [s[-1] for s in k["seg"]]
    segs = list(k["seg"])
    # geschlossene Kontur: fehlt die Schlusslinie, ergänzen
    if vlen(vsub(pts[-1], pts[0])) > 1e-6:
        segs.append(("L", pts[0]))
        pts.append(pts[0])
    out = []
    for i in range(len(segs) - 1, -1, -1):
        s = segs[i]
        if s[0] == "L":
            out.append(("L", pts[i]))
        else:
            out.append(("C", s[2], s[1], pts[i]))
    return {"start": pts[-1], "seg": out}


def kontur_abbilden(k, f):
    return {"start": f(k["start"]),
            "seg": [(s[0],) + tuple(f(q) for q in s[1:]) for s in k["seg"]]}


def kontur_flach(k, schritte=8):
    """Kontur als Vieleck (für Messungen und Prüfungen)."""
    pts = [k["start"]]
    cur = k["start"]
    for s in k["seg"]:
        if s[0] == "L":
            pts.append(s[1])
        else:
            for j in range(1, schritte + 1):
                pts.append(kubik_punkt(cur, s[1], s[2], s[3], j / schritte))
        cur = s[-1]
    return pts


def kontur_flaeche(k):
    pts = kontur_flach(k)
    f = 0.0
    for i in range(len(pts)):
        f += vkreuz(pts[i], pts[(i + 1) % len(pts)])
    return f / 2.0
