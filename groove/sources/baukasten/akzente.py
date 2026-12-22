# Author: Moritz
# Akzente: kombinierende Zeichen (mit Ankern), freistehende Akzente und die
# Akzentbuchstaben als Komponenten aus Grundbuchstabe und Akzent.
# Die Zerlegung der Akzentbuchstaben stammt aus den Unicode-Daten der
# Python-Standardbibliothek (unicodedata), nicht aus einer Schrift.
import math
import unicodedata

from .geometrie import Pfad, Stift, KREIS
from .glyphe import Glyphe, WAAGERECHT, SENKRECHT
from .rezept import interp
from . import zeichensatz

OBEN = ["gravecomb", "acutecomb", "uni0302", "tildecomb", "uni0304", "uni0306", "uni0307",
        "uni0308", "uni030A", "uni030B", "uni030C"]
UNTEN = ["uni0326", "uni0327", "uni0328"]
CODE_MARKE = {0x300: "gravecomb", 0x301: "acutecomb", 0x302: "uni0302", 0x303: "tildecomb",
              0x304: "uni0304", 0x306: "uni0306", 0x307: "uni0307", 0x308: "uni0308",
              0x30A: "uni030A", 0x30B: "uni030B", 0x30C: "uni030C", 0x326: "uni0326",
              0x327: "uni0327", 0x328: "uni0328"}
FREI = {0x60: "gravecomb", 0xB4: "acutecomb", 0x2C6: "uni0302", 0x2DC: "tildecomb", 0xAF: "uni0304",
        0x2D8: "uni0306", 0x2D9: "uni0307", 0xA8: "uni0308", 0x2DA: "uni030A", 0x2DD: "uni030B",
        0x2C7: "uni030C", 0xB8: "uni0327", 0x2DB: "uni0328"}

KOMMA_UNTEN = {0x122, 0x136, 0x137, 0x13B, 0x13C, 0x145, 0x146, 0x156, 0x157}
HAKEN_NEBEN = {0x10F, 0x13E, 0x165, 0x13D}       # ď ľ ť Ľ
OBERLAENGE = set("bdfhklt") | {"germandbls", "longs", "thorn", "lslash", "hbar", "dcroat"}


def _mass(P, gross):
    """Abstand, Höhe und Stift der Akzente. Über Versalien flacher."""
    w = P.gewicht
    fa = interp(w, {200: 0.96, 400: 0.84, 700: 0.74, 900: 0.64})
    st = P.stift.mal(fa)
    if gross:
        return P.cap, 40.0 * P.m + st.hy * 0.25, 96.0 * P.m, st
    return P.xh, 50.0 * P.m + st.hy * 0.3, (P.asc - P.xh) * 0.50 + st.hy * 0.5, st


def _marke(P):
    g = Glyphe(P)
    g.breite = 0.0
    g.marke = True
    return g


def _akut(g, P, gross, x0, vz, hb, ab, ho, st):
    dx = (0.36 if gross else 0.26) * ho + st.hx * 0.6
    if gross:
        dx *= 1.5
    g.strich(Pfad(x0 - vz * dx, hb + ab).linie(x0 + vz * dx, hb + ab + ho), st, a=WAAGERECHT, e=WAAGERECHT)


def marken(P):
    """Alle kombinierenden Akzente eines Schnitts: Name -> Glyphe."""
    out = {}
    for gross in (False, True):
        suf = ".case" if gross else ""
        hb, ab, ho, st = _mass(P, gross)

        def neu(name, oben=True):
            g = _marke(P)
            if oben:
                g.ank("_top", 0, hb)
                g.ank("top", 0, hb + ab + ho + 10 * P.m)
            out[name + suf] = g
            return g

        g = neu("acutecomb"); _akut(g, P, gross, 0, +1, hb, ab, ho, st)
        g = neu("gravecomb"); _akut(g, P, gross, 0, -1, hb, ab, ho, st)
        g = neu("uni030B")
        ab2 = (0.30 if gross else 0.24) * ho + st.hx * 1.25
        _akut(g, P, gross, -ab2, +1, hb, ab, ho, st); _akut(g, P, gross, ab2, +1, hb, ab, ho, st)
        # Zirkumflex und Hatschek: Winkel mit Gehrung
        wz = ho * (1.15 if gross else 0.92) + st.hx
        hz = ho * (0.86 if gross else 0.80)
        sz = st.mal(0.94)
        g = neu("uni0302")
        g.strich(Pfad(-wz, hb + ab).linie(0, hb + ab + hz).linie(wz, hb + ab), sz, a=WAAGERECHT, e=WAAGERECHT)
        g = neu("uni030C")
        g.strich(Pfad(-wz, hb + ab + hz + sz.hy).linie(0, hb + ab + sz.hy).linie(wz, hb + ab + hz + sz.hy), sz,
                 a=WAAGERECHT, e=WAAGERECHT)
        # Tilde
        g = neu("tildecomb")
        wt = ho * (1.5 if gross else 1.25) + st.hx
        y0 = hb + ab + st.hy
        am = ho * (0.30 if gross else 0.36)
        ymid = y0 + am
        st_t = Stift(st.hx * 0.9, st.hy * 1.02)
        p = Pfad(-wt, ymid - am * 0.85)
        p.kurve((-wt, ymid + am * 0.2), (-wt * 0.80, ymid + am), (-wt * 0.52, ymid + am))
        p.kurve((-wt * 0.22, ymid + am), (wt * 0.22, ymid - am), (wt * 0.52, ymid - am))
        p.kurve((wt * 0.80, ymid - am), (wt, ymid - am * 0.2), (wt, ymid + am * 0.85))
        g.strich(p, st_t)
        # Makron
        g = neu("uni0304")
        wm = ho * (1.3 if gross else 1.05) + st.hx
        ym = hb + ab + st.hy + ho * 0.22
        g.strich(Pfad(-wm, ym).h(wm), Stift(st.hx, st.hy * 1.05))
        # Breve
        g = neu("uni0306")
        wb = ho * (1.12 if gross else 0.95) + st.hx * 0.6
        hbv = ho * (0.62 if gross else 0.70)
        yb = hb + ab + st.hy
        g.strich(Pfad(-wb, yb + hbv).bogen(0, yb, "v", 0.58).bogen(wb, yb + hbv, "h", 0.58), st.mal(0.95))
        # Punkt und Trema
        d = P.pg * (0.84 if gross else 0.90)
        yp = hb + ab + (0 if gross else ho * 0.12)
        g = neu("uni0307"); g.flaeche(P.punkt(0, yp, d))
        g = neu("uni0308")
        ap = d * 0.5 + max(d * 0.42, 34 * P.m)
        g.flaeche(P.punkt(-ap, yp, d)); g.flaeche(P.punkt(ap, yp, d))
        # Ring
        g = neu("uni030A")
        sr = st.mal(0.86)
        rr = ho * (0.50 if gross else 0.56) + sr.hx * 0.5
        yr = hb + ab * (0.55 if gross else 0.8) + rr + sr.hy * 0.3
        k = 0.57 if P.familie == "text" else KREIS
        g.strich(Pfad(rr, yr).bogen(0, yr + rr, "v", k).bogen(-rr, yr, "h", k).bogen(0, yr - rr, "v", k)
                 .bogen(rr, yr, "h", k).schliesse(), sr)
        if gross:
            g.anker["top"] = (0, yr + rr + sr.hy + 10 * P.m)

    # --- Unterzeichen (keine Versalfassung nötig)
    hb, ab, ho, st = _mass(P, False)
    # Komma unten
    g = _marke(P); g.ank("_bottom", 0, 0); out["uni0326"] = g
    hk = ho * 1.05
    yk = -ab * 1.05
    dx = hk * 0.17
    g.strich(Pfad(dx, yk).linie(-dx, yk - hk), st.mal(1.05), a=WAAGERECHT, e=WAAGERECHT)
    # gewendetes Komma oben (für ģ)
    g = _marke(P); g.ank("_top", 0, P.xh); out["commaturnedabovecomb"] = g
    g.strich(Pfad(dx, P.xh + ab + hk).linie(-dx, P.xh + ab), st.mal(1.05), a=WAAGERECHT, e=WAAGERECHT)
    # Haken neben dem Buchstaben (ď ľ ť Ľ): Anker an der linken oberen Ecke
    g = _marke(P); g.ank("_caronalt", 0, 0); out["caroncomb.alt"] = g
    ha = (P.asc - P.xh) * 0.82
    da = ha * 0.2
    sa = st.mal(1.05)
    g.strich(Pfad(sa.hx + 2 * da, 0).linie(sa.hx, -ha), sa, a=WAAGERECHT, e=WAAGERECHT)
    g.haken_breite = 2 * sa.hx + 2 * da
    # Cedille: kurzer Stiel, Bauch nach rechts, Auslauf nach links
    g = _marke(P); g.ank("_bottom", 0, 0); out["uni0327"] = g
    sc = st.mal(0.92)
    tiefe = -P.desc * 0.88
    a = tiefe * 0.30
    r = (tiefe - a - sc.hy) / 2.0
    rx = r * 1.25
    p = Pfad(0, sc.hy).v(-a).h(rx * 0.25).bogen(rx * 1.1, -a - r, "h", 0.58).bogen(rx * 0.2, -a - 2 * r, "v", 0.58).h(-rx * 0.75)
    g.strich(p, sc)
    # Ogonek: Bogen nach links unten, Auslauf nach rechts
    g = _marke(P); g.ank("_ogonek", 0, 0); out["uni0328"] = g
    so = st.mal(0.92)
    to = -P.desc * 0.86
    ro = to * 0.62
    p = Pfad(0, so.hy * 1.2).kurve((-ro * 0.55, -to * 0.12), (-ro, -to * 0.32), (-ro, -to * 0.58))
    p.bogen(-ro + ro * 0.72, -to + so.hy, "v", 0.58).h(ro * 0.25)
    g.strich(p, so)
    return out


def freistehend(P, marken_gl):
    """Freistehende Akzente als Komponenten der kombinierenden Zeichen."""
    out = {}
    for cp, mn in FREI.items():
        g = Glyphe(P)
        m = marken_gl[mn]
        gr = m.grenzen()
        w = gr[2] - gr[0]
        sb = P.sr * 1.1
        g.komponente(mn, sb - gr[0], 0)
        g.breite = w + 2 * sb
        out[zeichensatz.NAME[cp]] = g
    return out


def zerlegung(cp):
    """(Grundzeichen, [Akzente]) nach Unicode, oder None."""
    d = unicodedata.decomposition(chr(cp))
    if not d or d.startswith("<"):
        return None
    teile = [int(x, 16) for x in d.split()]
    basis, marken_ = teile[0], teile[1:]
    tiefer = zerlegung(basis)
    if tiefer:
        basis, marken_ = tiefer[0], tiefer[1] + marken_
    if any(m not in CODE_MARKE for m in marken_):
        return None
    return basis, marken_


def standard_anker(gl, P, eigene=None):
    """Setzt fehlende Anker top/bottom/ogonek der Grundbuchstaben."""
    og = {"A": 0.90, "a": 0.90, "E": 0.80, "e": 0.62, "I": 0.5, "dotlessi": 0.5, "i": 0.5,
          "U": 0.52, "u": 0.86}
    if eigene:
        og.update(eigene)
    for name, g in gl.items():
        if getattr(g, "marke", False) or not hasattr(g, "koerper"):
            continue
        x0, x1 = g.koerper
        if name[0].isupper() and name not in ("Delta", "Omega", "Euro"):
            h = P.cap
        elif name in OBERLAENGE:
            h = P.asc
        else:
            h = P.xh
        if len(name) == 1 or name in ("dotlessi", "uni0237", "AE", "ae", "Oslash", "oslash", "germandbls"):
            t = g.tan
            if "top" not in g.anker:
                g.anker["top"] = ((x0 + x1) / 2.0 + (h - g.y0) * t, h)
            if "bottom" not in g.anker:
                g.anker["bottom"] = ((x0 + x1) / 2.0 + (0 - g.y0) * t, 0.0)
            if name in og and "ogonek" not in g.anker:
                g.anker["ogonek"] = (x0 + (x1 - x0) * og[name] + (0 - g.y0) * t, 0.0)
            if name in ("d", "l", "t", "L") and "caronalt" not in g.anker:
                hh = P.cap if name == "L" else P.asc
                xr = x1 if name in ("d", "l") else x0 + (x1 - x0) * (0.58 if name == "t" else 0.42)
                g.anker["caronalt"] = (xr + 26 * P.m + (hh - g.y0) * t, hh)


def komposite(gl, P, codes):
    """Baut alle zerlegbaren Akzentbuchstaben als Komponenten-Glyphen."""
    out = {}
    N = zeichensatz.NAME
    for cp in codes:
        z = zerlegung(cp)
        if not z:
            continue
        basis, ms = z
        bn = N.get(basis) or zeichensatz.glyphname(basis)
        oben = any(m not in (0x326, 0x327, 0x328) for m in ms)
        if bn == "i" and oben:
            bn = "dotlessi"
        if bn == "j" and oben:
            bn = "uni0237"
        if bn not in gl:
            raise KeyError("Grundzeichen fehlt: %s für U+%04X" % (bn, cp))
        b = gl[bn]
        g = Glyphe(P)
        g.komponente(bn, 0, 0)
        g.breite = b.breite
        g.koerper = b.koerper
        g.anker = dict(b.anker)
        gross = chr(basis).isupper() or bn in OBERLAENGE
        for m in ms:
            mn = CODE_MARKE[m]
            if cp in KOMMA_UNTEN and m == 0x327:
                mn = "uni0326"
            if cp == 0x123:
                mn = "commaturnedabovecomb"
            if cp in HAKEN_NEBEN:
                mn = "caroncomb.alt"
                ax, ay = b.anker["caronalt"]
                g.komponente(mn, ax, ay)
                if bn in ("d", "l"):
                    g.breite = b.breite + gl[mn].haken_breite * 0.55
                continue
            if mn in OBEN and gross:
                mn += ".case"
            mg = gl[mn]
            if "_top" in mg.anker:
                an, mk = "top", "_top"
            elif "_ogonek" in mg.anker:
                an, mk = "ogonek", "_ogonek"
            else:
                an, mk = "bottom", "_bottom"
            if an not in g.anker:
                raise KeyError("Anker %s fehlt an %s" % (an, bn))
            bx, by = g.anker[an]
            mx, my = mg.anker[mk]
            g.komponente(mn, bx - mx, by - my)
            if an == "top" and "top" in mg.anker:
                g.anker["top"] = (bx - mx + mg.anker["top"][0], by - my + mg.anker["top"][1])
        out[N[cp]] = g
    return out
