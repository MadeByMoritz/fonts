# Author: Moritz
# Serifen-Werkstatt von Moritz Rhythm. Sie setzt an die fertig gezeichneten Striche einer
# Glyphe an: Die Rezepte von Moritz Beat zeichnen das Skelett, der Stift von Moritz Rhythm
# zieht es mit Kontrast aus, und hier kommen Serifen, Bärte und Tropfen an die Strichenden.
#
# Jeder Strich wird beim Zeichnen gemerkt (Pfad, Stift, Kappen; siehe Glyphe.strich). Für
# jedes Strichende entscheidet die Werkstatt, was es bekommt:
#   fuss / oben   waagerechte Serife um einen senkrechten Stamm, beidseitig
#   kopf          Kopfserife der Kleinbuchstaben: nur nach links, leicht fallend
#   links/rechts  halbe Serife (a, d, u unten; Versalien an Ecken mit Arm oder Bauch)
#   schraeg       waagerechte Serife am Ende einer Schräge (v, A, K …)
#   bart_*        senkrechte Serife am Ende eines Arms (E, F, L, T, Z)
#   tropfen       runder Tropfen am Ende eines Bogens, mit Kehle angeschlossen (a, c, f, r, j, Ziffern)
# Alle Serifen sind Keile aus Geraden mit kontrolliert gerundeten Ecken (siehe _keil).
# Die Entscheidung fällt einmal je Zeichen am Regular-Schnitt und gilt für alle Gewichte;
# so haben alle Master dieselbe Punktstruktur. Alle Formen sind eigene Geometrie aus
# Geraden und kubischen Kurven; es wird keine fremde Schrift gelesen.
import inspect
import math

from baukasten import zeichensatz
from baukasten.geometrie import (Kappe, ellipse, kontur_abbilden, kontur_flach, kontur_flaeche, kontur_umkehren,
                                 kubik_punkt, vadd, vsub, vmul, vmitte, veinh, vlen, vlinks, vkreuz, _tangenten)
from baukasten.glyphe import Glyphe, WAAGERECHT
from baukasten.rezept import halbbreite

BEZUG = 400          # an diesem Gewicht fallen die Entscheidungen


# ------------------------------------------------------------------ Strichenden
def ende(strich, welches):
    """Punkt, Richtung nach außen und Art eines Strichendes ('a' Anfang, 'e' Ende)."""
    pf = strich["pfad"]
    kn = pf.knoten()
    if welches == "a":
        p, sg = kn[0], pf.seg[0]
        u = vmul(_tangenten(kn[0], sg)[0], -1.0)
        s, nachbar = pf.s[0], (kn[1] if sg[0] == "L" else kubik_punkt(kn[0], sg[1], sg[2], sg[3], 0.5))
    else:
        p, sg = kn[-1], pf.seg[-1]
        u = _tangenten(kn[-2], sg)[1]
        s, nachbar = pf.s[-1], (kn[-2] if sg[0] == "L" else kubik_punkt(kn[-2], sg[1], sg[2], sg[3], 0.5))
    if sg[0] == "C":
        art = "bogen"
    elif abs(u[0]) < 0.02:
        art = "unten" if u[1] < 0 else "oben"
    elif abs(u[1]) < 0.02:
        art = "arm"
    else:
        art = "schraeg_unten" if u[1] < 0 else "schraeg_oben"
    return dict(p=p, u=u, s=s, art=art, nachbar=nachbar)


def _skelett(strich, n=10):
    pf = strich["pfad"]
    kn = pf.knoten()
    pts = [kn[0]]
    for i, sg in enumerate(pf.seg):
        if sg[0] == "L":
            pts.append(sg[1])
        else:
            pts.extend(kubik_punkt(kn[i], sg[1], sg[2], sg[3], j / float(n)) for j in range(1, n + 1))
    return pts


def _abstand_strecke(p, a, b):
    d = vsub(b, a)
    l2 = d[0] * d[0] + d[1] * d[1]
    t = 0.0 if l2 < 1e-9 else max(0.0, min(1.0, ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / l2))
    return vlen(vsub(p, (a[0] + d[0] * t, a[1] + d[1] * t)))


def _breite(strich):
    return max(strich["stift"].hx, strich["stift"].hy)


def _gerade(strich):
    pf = strich["pfad"]
    return not pf.zu and len(pf.seg) == 1 and pf.seg[0][0] == "L"


def anschluss(striche, i, e):
    """Andere Striche, die an diesem Strichende ansetzen (Liste der Indizes)."""
    out = []
    for j, st in enumerate(striche):
        if j == i:
            continue
        pts = _skelett(st)
        d = min(_abstand_strecke(e["p"], a, b) for a, b in zip(pts, pts[1:])) if len(pts) > 1 else 1e9
        if d < _breite(st) + 0.5 * _breite(striche[i]):
            out.append(j)
    return out


def _waagerecht_bedeckt(striche, partner, e, h):
    """Welche Seiten eines Stammendes von einem waagerechten Arm oder Bauch bedeckt sind."""
    links = rechts = waag = False
    for j in partner:
        pf = striche[j]["pfad"]
        kn = pf.knoten()
        for k, sg in enumerate(pf.seg):
            if sg[0] == "L" and abs(sg[1][1] - kn[k][1]) < 0.5:
                waag = True
        for q in _skelett(striche[j]):
            if abs(q[1] - e["p"][1]) > _breite(striche[j]) + h:
                continue
            if q[0] < e["p"][0] - h * 1.2:
                links = True
            if q[0] > e["p"][0] + h * 1.2:
                rechts = True
    return waag, links, rechts


# ------------------------------------------------------------------ Entscheidung
def entscheide(name, striche, regeln, eigen=None):
    """Liefert {(Strich, Ende): Behandlung} und die Menge der dünn zu ziehenden Striche.
    eigen: Behandlungen, die für dieses Rezept statt der Tabelle der Familie gelten."""
    basis = name.split(".")[0]
    cp = zeichensatz.CODE.get(basis)
    klein = cp is not None and chr(cp).islower() or basis in ("dotlessi", "uni0237", "kgreenlandic")
    gross = cp is not None and chr(cp).isupper()
    ziffer = cp is not None and chr(cp).isdigit()
    tab = regeln.ENDEN.get(basis, {}) if eigen is None else eigen
    out = {}
    # Kontrast der Schrägen: Was von links unten nach rechts oben läuft, ist dünn
    duenn = set(regeln.DUENN.get(basis, ()))
    if basis in regeln.SCHRAEG_SERIFEN:
        for i, st in enumerate(striche):
            if _gerade(st):
                p0, p1 = st["pfad"].start, st["pfad"].seg[0][1]
                dx, dy = p1[0] - p0[0], p1[1] - p0[1]
                if abs(dx) > 1 and abs(dy) > 1 and dx * dy > 0:
                    duenn.add(i)
    for i, st in enumerate(striche):
        pf = st["pfad"]
        if pf.zu:
            continue
        for w in ("a", "e"):
            if (i, w) in tab:
                if tab[(i, w)] != "keine":
                    out[(i, w)] = tab[(i, w)]
                continue
            e = ende(st, w)
            partner = anschluss(striche, i, e)
            # Endet ein Strich mitten auf einem dünnen, wird er an dessen Mittellinie abgeschnitten
            # (sonst stünde er über den dünnen Strich hinaus, wie beim y)
            for j in partner:
                if j in duenn and i not in duenn and _gerade(st) and _gerade(striche[j]):
                    a, b = striche[j]["pfad"].start, striche[j]["pfad"].seg[0][1]
                    if min(vlen(vsub(e["p"], a)), vlen(vsub(e["p"], b))) > 2.0 * _breite(striche[j]):
                        out[(i, w)] = ("schnitt", j)
            if (i, w) in out or not (klein or gross or ziffer) or basis in regeln.OHNE:
                continue
            if e["art"] in ("unten", "oben"):
                h = st["stift"].hx
                if not partner:
                    if e["art"] == "unten":
                        out[(i, w)] = "fuss"
                    else:
                        out[(i, w)] = "kopf" if klein else "oben"
                elif gross:
                    waag, l, r = _waagerecht_bedeckt(striche, partner, e, h)
                    if waag and (l != r):
                        out[(i, w)] = ("links" if r else "rechts") + ("_oben" if e["art"] == "oben" else "")
            elif e["art"].startswith("schraeg") and not partner and basis in regeln.SCHRAEG_SERIFEN:
                out[(i, w)] = "schraeg"
    return out, duenn


# ------------------------------------------------------------------ Formen
# Alle Formen sind aus Geraden gebaut; jede Ecke, an der etwas zusammenstößt, ist kontrolliert
# gerundet: Die Rundung beginnt und endet tangential auf den beiden Geraden (kubischer Bogen,
# Griffe zum Eckpunkt hin). So laufen Serifen, Kehlen und Tropfen ohne Knick und ohne Buckel.
RUND = 0.55          # Griff-Anteil der Eckrundungen (nahe am Viertelkreis)


def _ecke(vor, eck, nach, r_vor, r_nach=None):
    """Gerundete Ecke: liefert (Punkt auf der Geraden vor der Ecke, Kurvensegment bis auf die Gerade
    nach der Ecke). vor/nach: Punkte auf den beiden Geraden, eck: der Schnittpunkt."""
    r_nach = r_vor if r_nach is None else r_nach
    a = vadd(eck, vmul(veinh(vsub(vor, eck)), r_vor))
    z = vadd(eck, vmul(veinh(vsub(nach, eck)), r_nach))
    return a, ("C", vmitte(a, eck, RUND), vmitte(z, eck, RUND), z)


def _zug(punkte):
    """Geschlossener Linienzug mit gerundeten Ecken. punkte: Liste (Punkt, Radius);
    Radius 0 = spitze Ecke. Liefert eine Kontur, außen gegen den Uhrzeigersinn."""
    n = len(punkte)
    segs = []
    start = None
    for i in range(n):
        p, r = punkte[i]
        vor, nach = punkte[i - 1][0], punkte[(i + 1) % n][0]
        if r > 0:
            a, c = _ecke(vor, p, nach, r)
            if start is None:
                start = a
            else:
                segs.append(("L", a))
            segs.append(c)
        else:
            if start is None:
                start = p
            else:
                segs.append(("L", p))
    segs.append(("L", start))
    k = {"start": start, "seg": segs}
    return k if kontur_flaeche(k) > 0 else kontur_umkehren(k)


def _schnitt(p, d, q, e):
    den = vkreuz(d, e)
    t = vkreuz(vsub(q, p), e) / den
    return vadd(p, vmul(d, t))


def _keil(n, b, kanten, L, t, spitze, kehle, rund, kopf=None):
    """Keilserife in einem eigenen Rahmen: b läuft entlang der Serife, n zeigt von ihrer Grundlinie in
    den Strich hinein. kanten = ((Punkt, Richtung) links, (Punkt, Richtung) rechts): die Kanten des
    Strichs, Punkt auf der Grundlinie, Richtung in den Strich hinein.
    L = (links, rechts): Ausladung über die Kante hinaus (None = keine Serife auf dieser Seite).
    t = Dicke am Strich, spitze = Dicke an der Spitze als Anteil von t (Paar oder Zahl),
    kehle = Länge der Kehle auf beiden Geraden (Paar oder Zahl), rund = Radius der Ecken an der Spitze.
    Die Unterseite liegt auf der Grundlinie, die Oberseite läuft gerade von der Spitze zum Strich
    und geht dort mit der Kehle tangential in die Kante über.
    kopf = (Ausladung, Steigung): Kopfserife nur links, ihre Oberkante fällt nach links; der Strich
    ist oben in derselben Neigung geschnitten (siehe kopf_schnitt)."""
    paar = lambda w: w if isinstance(w, tuple) else (w, w)
    sp, kl = paar(spitze), paar(kehle)

    def kante(k, hh):
        q, d = kanten[k]
        return vadd(q, vmul(d, hh / (d[0] * n[0] + d[1] * n[1])))

    if kopf:
        Lk, steig = kopf
        h = vlen(vsub(kanten[1][0], kanten[0][0])) / 2.0
        oben_r = vsub(kanten[1][0], vmul(n, steig * h))                 # rechte Ecke des schrägen Schnitts
        spitze_o = vadd(vadd(kanten[0][0], vmul(b, -Lk)), vmul(n, steig * (h + Lk)))
        spitze_u = vadd(spitze_o, vmul(n, t * sp[0]))
        K = kante(0, steig * h + t)                                     # Unterseite trifft die Kante
        tief = steig * h + t + kl[0] * 2.0
        punkte = [(oben_r, 0), (spitze_o, rund), (spitze_u, rund),
                  (K, kl[0]), (kante(0, tief), 0), (kante(1, tief), 0)]
        return _zug(punkte)
    ql, qr = kanten[0][0], kanten[1][0]
    seiten = []
    for k, vz in ((0, -1.0), (1, 1.0)):
        if L[k] is None:
            seiten.append(None)
            continue
        q = kanten[k][0]
        fuss = vadd(q, vmul(b, vz * L[k]))                              # Spitze unten
        kopf_ = vadd(fuss, vmul(n, t * sp[k]))                           # Spitze oben
        seiten.append((fuss, kopf_, kante(k, t)))
    tief = t + 2.0 * max(kl)
    punkte = []
    # links: von der Kante oben über die Kehle zur Spitze und auf die Grundlinie
    if seiten[0]:
        fuss, kopf_, K = seiten[0]
        punkte += [(kante(0, tief), 0), (K, kl[0]), (kopf_, rund), (fuss, rund)]
    else:
        punkte += [(kante(0, tief), 0), (ql, 0)]
    if seiten[1]:
        fuss, kopf_, K = seiten[1]
        punkte += [(fuss, rund), (kopf_, rund), (K, kl[1]), (kante(1, tief), 0)]
    else:
        punkte += [(qr, 0), (kante(1, tief), 0)]
    return _zug(punkte)


def kopf_schnitt(P):
    """Schnittrichtung oben an Stämmen mit Kopfserife: dieselbe Neigung wie deren Oberkante."""
    return veinh((1.0, P.kopf_steigung))


def _halb(stift, e):
    """Halbe waagerechte Breite eines Strichs an seinem Ende."""
    if e["art"] in ("unten", "oben"):
        return stift.hx * e["s"]
    return halbbreite(stift, e["p"], vadd(e["p"], e["u"]), e["s"])


def serife_stamm(P, e, stift, art, laenge=1.0):
    """Serife an einem senkrechten oder schrägen Strichende mit waagerechtem Schnitt.
    laenge: Faktor auf die Ausladung (Versalien tragen etwas längere Serifen)."""
    oben = e["art"] in ("oben", "schraeg_oben")
    n = (0.0, -1.0) if oben else (0.0, 1.0)
    b = (1.0, 0.0)
    h = _halb(stift, e)
    d = vmul(e["u"], -1.0)
    kanten = ((vsub(e["p"], (h, 0.0)), d), (vadd(e["p"], (h, 0.0)), d))
    L, t = P.serif_l * laenge, P.serif_t
    if art == "kopf":
        return _keil(n, b, kanten, None, t, P.serif_spitze, P.serif_kehle, P.serif_rund,
                     kopf=(L * 1.2, P.kopf_steigung))
    if art == "schraeg":
        # Am Ende einer Schräge ist die eine Seite stumpf (die Schräge läuft von der Serife weg),
        # die andere spitz (die Schräge lehnt sich über die Serife). Stumpf: Keil mit voller Kehle.
        # Spitz: kurze, gleich dicke Platte, gemessen ab der Stelle, an der die Schräge auf Höhe der
        # Serifenoberkante steht (sonst verschwände sie unter der überhängenden Kante), knappe Kehle.
        ueber = t * abs(d[0] / d[1])
        lang = (L * 0.72, P.serif_spitze, P.serif_kehle)
        kurz = (L * 0.30 + ueber, 0.92, P.serif_kehle * 0.85)
        li, re = (lang, kurz) if d[0] > 0 else (kurz, lang)
        return _keil(n, b, kanten, (li[0], re[0]), t, (li[1], re[1]), (li[2], re[2]), P.serif_rund)
    Ls = {"links": (L, None), "links_oben": (L, None), "rechts": (None, L), "rechts_oben": (None, L)}.get(art, (L, L))
    return _keil(n, b, kanten, Ls, t, P.serif_spitze, P.serif_kehle, P.serif_rund)


def bart_arm(P, e, stift, art):
    """Senkrechte Keilserife am Ende eines waagerechten Arms (E, F, L, T, Z)."""
    hy = stift.hy * e["s"]
    n = vmul(e["u"], -1.0)
    b = (0.0, 1.0)
    kanten = ((vsub(e["p"], (0.0, hy)), n), (vadd(e["p"], (0.0, hy)), n))
    L = P.bart_l
    Ls = {"bart_unten": (L, None), "bart_oben": (None, L), "bart_mitte": (L * 0.45, L * 0.45)}[art]
    return _keil(n, b, kanten, Ls, P.bart_t, P.serif_spitze, P.serif_kehle * 0.8, P.serif_rund)


def _innen(e):
    """Normale zur Innenseite eines Bogenendes (zur Seite, in die sich der Bogen krümmt)."""
    nl = vlinks(e["u"])
    m = vsub(e["nachbar"], e["p"])
    return nl if vkreuz(e["u"], m) > 0 else vmul(nl, -1.0)


def tropfen(P, e, stift):
    """Tropfen am Bogenende: ein Kreis, dessen Außenkante die Außenkante des Strichs fortsetzt, und
    eine Kehle, die ihn auf der Innenseite tangential an den Strich anschließt (kein angeklebter Ball).
    Liefert zwei Konturen."""
    u, p = e["u"], e["p"]
    ni = _innen(e)
    k = stift.kontakt(ni, e["s"])
    w = abs(k[0] * ni[0] + k[1] * ni[1])
    r = max(stift.hx * P.tropfen, w * 1.05)
    c = vadd(p, vmul(ni, r - w))
    kreis = ellipse(c[0], c[1], r, r, 0.56)
    # Kehle: von der Innenkante des Strichs (ein Stück vor dem Ende) tangential an den Kreis
    innen = vadd(p, vmul(ni, w))                       # Innenkante am Strichende
    E = vsub(innen, vmul(u, r * 1.35))                 # dort beginnt die Kehle
    dv = vsub(E, c)
    dist = vlen(dv)
    alpha = math.acos(min(1.0, r / dist))
    basis = math.atan2(dv[1], dv[0])
    kand = [(c[0] + r * math.cos(basis + s * alpha), c[1] + r * math.sin(basis + s * alpha)) for s in (1, -1)]
    T = max(kand, key=lambda q: (q[0] - p[0]) * ni[0] + (q[1] - p[1]) * ni[1])   # Tangentenpunkt auf der Innenseite
    K = _schnitt(E, u, T, vlinks(veinh(vsub(T, c))))   # Ecke zwischen Innenkante und Kreistangente
    zur_mitte = vsub(p, vmul(u, r * 0.6))              # sicher im Strich
    kehle = {"start": E, "seg": [("C", vmitte(E, K, RUND), vmitte(T, K, RUND), T), ("L", c), ("L", zur_mitte)]}
    if kontur_flaeche(kehle) < 0:
        kehle = kontur_umkehren(kehle)
    return [kreis, kehle]


# ------------------------------------------------------------------ Werkstatt
_entscheidungen = {}


def _schluessel(name, P, args, kw):
    rund = lambda v: round(v, 3) if isinstance(v, float) else v
    return (name, round(P.m, 4), tuple(rund(v) for v in args), tuple(sorted((k, rund(v)) for k, v in kw.items())))


def werkstatt(name, rezept, regeln, param, eigen=None):
    """Umhüllt ein Rezept: zeichnet mit dem Stift von Moritz Rhythm und setzt Serifen an.
    eigen: Behandlungen der Strichenden, die statt der Tabelle der Familie gelten."""
    mit_familie = "R_familie" in inspect.signature(rezept).parameters

    def rufe(P, R_familie, args, kw):
        if mit_familie:
            return rezept(P, *args, R_familie=R_familie, **kw)
        return rezept(P, *args, **kw)

    def neu(P, R_familie, args, kw):
        g = rufe(P, R_familie, args, kw)
        striche = getattr(g, "striche", None)
        if not striche or not hasattr(g, "koerper"):
            return g
        sch = _schluessel(name, P, args, kw) + (eigen is not None,)
        if sch not in _entscheidungen:
            gb = rufe(param(BEZUG, P.m), R_familie, args, kw)
            _entscheidungen[sch] = entscheide(name, gb.striche, regeln, eigen)
        enden, duenn = _entscheidungen[sch]
        if not enden and not duenn:
            return g
        basis = name.split(".")[0]
        cp = zeichensatz.CODE.get(basis)
        laenge = regeln.VERSAL_LAENGE if cp is not None and chr(cp).isupper() else 1.0
        return ansetzen(g, P, enden, duenn, laenge)

    if mit_familie:
        def umhuellt(P, *args, R_familie=None, **kw):
            return neu(P, R_familie, args, kw)
    else:
        def umhuellt(P, *args, **kw):
            return neu(P, None, args, kw)
    umhuellt.__name__ = getattr(rezept, "__name__", name)
    return umhuellt


def _kanten_x(konturen, tan, y0):
    xs = [p[0] - (p[1] - y0) * tan for k in konturen for p in kontur_flach(k, 6)]
    return min(xs), max(xs)


def ansetzen(g, P, enden, duenn, laenge=1.0):
    striche = g.striche
    dx = g.koerper[0]
    tan, y0 = g.tan, g.y0
    x0_alt, x1_alt = _kanten_x(g.konturen, tan, y0)
    schieben = lambda k: kontur_abbilden(k, lambda p: (p[0] + dx, p[1]))
    neu_striche = {}
    zusatz = []
    for i, st in enumerate(striche):
        eigen = {w: enden[(i, w)] for w in ("a", "e") if (i, w) in enden}
        if not eigen and i not in duenn:
            continue
        stift = st["stift"].mal(P.duenn_f) if i in duenn else st["stift"]
        a, e = st["a"], st["e"]
        for w, art in eigen.items():
            if isinstance(art, tuple):
                pj = striche[art[1]]["pfad"]
                kap = Kappe(veinh(vsub(pj.seg[0][1], pj.start)), 0.0)
            elif art == "kopf":
                kap = Kappe(kopf_schnitt(P), 0.0)
            elif art in ("tropfen",):
                kap = None
            else:
                kap = Kappe(WAAGERECHT if art in ("fuss", "oben", "links", "rechts", "links_oben",
                                                  "rechts_oben", "schraeg") else None, 0.0)
            if kap is not None:
                if w == "a":
                    a = kap
                else:
                    e = kap
        h = Glyphe(P)
        h.strich(st["pfad"], stift, a, e, st["rho"], st["weich"])
        neu_striche[i] = [schieben(k) for k in h.konturen]
        for w, art in eigen.items():
            en = ende(st, w)
            if isinstance(art, tuple):
                continue
            if art == "tropfen":
                k = tropfen(P, en, stift)
            elif art.startswith("bart_"):
                k = bart_arm(P, en, stift, art)
            else:
                k = serife_stamm(P, en, stift, art, laenge)
            zusatz.extend(k if isinstance(k, list) else [k])
    # Konturen neu zusammensetzen: umgezeichnete Striche an ihrer Stelle, alles andere wie gehabt
    konturen = []
    belegt = {}
    for i, st in enumerate(striche):
        for j in range(st["von"], st["bis"]):
            belegt[j] = i
    erledigt = set()
    for j, k in enumerate(g.konturen):
        i = belegt.get(j)
        if i is None or i not in neu_striche:
            konturen.append(k)
        elif i not in erledigt:
            konturen.extend(neu_striche[i])
            erledigt.add(i)
    g.konturen = konturen
    for k in zusatz:
        g.flaeche(schieben(k))
    # Zurichtung: Stämme bleiben, wo sie sind; ragt eine Serife zu nah an den Rand, rückt das Zeichen nach
    x0, x1 = _kanten_x(g.konturen, tan, y0)
    links_alt, rechts_alt = x0_alt, g.breite - x1_alt
    mind_l = min(links_alt, P.serif_rand)
    mind_r = min(rechts_alt, P.serif_rand)
    vor = max(0.0, mind_l - x0)
    g.verschiebe(vor)
    g.koerper = (g.koerper[0] + vor, g.koerper[1] + vor)
    g.breite += vor + max(0.0, mind_r - (g.breite - x1))
    return g
