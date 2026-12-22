# Author: Moritz
# Han-Zeichen: Bauteile (Mittellinien auf einem 100er-Feld, y nach unten) und Baupläne
# (Ideographic Description Sequences). Der Satz verteilt den Platz nach dem Strichbedarf der
# Teile, setzt die Mittellinien ein und zieht erst dann mit dem Stift aus: Strichstärken bleiben
# dadurch in jedem Teil gleich, egal wie schmal es steht.
import glob
import importlib
import os

from baukasten.geometrie import Stift
from baukasten.glyphe import Glyphe
from baukasten.rezept import interp
from .. import dsl
from ..buchstaben import bedarf

HIER = os.path.dirname(os.path.abspath(__file__))
ZWEI = "⿰⿱⿴⿵⿶⿷⿸⿹⿺⿻"
DREI = "⿲⿳"
EM = 1000.0
FELD = (44.0, -88.0, 956.0, 848.0)       # Mittellinien-Feld im Geviert

# Platz, den niedrige bzw. schmale Teile im Verbund wirklich einnehmen (Anteile des Fachs)
HOEHE_NEBEN = {"口": (0.17, 0.80), "日": (0.08, 0.92), "山": (0.14, 0.86), "工": (0.14, 0.86), "田": (0.10, 0.90),
               "土": (0.10, 0.92), "白": (0.05, 0.95), "石": (0.05, 0.95), "曰": (0.12, 0.88), "囗": (0.05, 0.95),
               "二": (0.2, 0.8), "厶": (0.15, 0.85), "一": (0.4, 0.6), "丶": (0.25, 0.75), "匕": (0.05, 0.95),
               "⺀": (0.25, 0.75), "十": (0.03, 0.97), "士": (0.10, 0.92), "巳": (0.05, 0.95)}
BREITE_UEBER = {"口": (0.18, 0.82), "日": (0.17, 0.83), "目": (0.20, 0.80), "曰": (0.14, 0.86), "田": (0.12, 0.88),
                "白": (0.17, 0.83), "厶": (0.16, 0.84), "丶": (0.3, 0.7), "丨": (0.4, 0.6), "月": (0.18, 0.82),
                "⺼": (0.18, 0.82), "月:b": (0.18, 0.82), "貝": (0.14, 0.86), "自": (0.18, 0.82), "且": (0.10, 0.90),
                "子": (0.06, 0.94), "巾": (0.10, 0.90), "十": (0.06, 0.94), "山": (0.10, 0.90), "工": (0.08, 0.92),
                "己": (0.12, 0.88), "巳": (0.12, 0.88), "士": (0.10, 0.90), "豆": (0.08, 0.92), "止": (0.08, 0.92),
                "臼": (0.12, 0.88), "王": (0.05, 0.95), "車": (0.05, 0.95), "石": (0.05, 0.95), "羊": (0.05, 0.95),
                "冂": (0.08, 0.92), "⺀": (0.3, 0.7), "丁": (0.06, 0.94), "可": (0.03, 0.97), "寸": (0.05, 0.95),
                "力": (0.10, 0.90), "刀": (0.10, 0.90), "几": (0.08, 0.92), "儿": (0.05, 0.95), "又": (0.06, 0.94),
                "夕": (0.15, 0.85), "吉": (0.06, 0.94), "由": (0.14, 0.86), "甲": (0.14, 0.86), "回": (0.1, 0.9)}


class PlanFehler(ValueError):
    pass


class Teil:
    def __init__(self, name, text, opt):
        self.name, self.opt = name, opt
        st, fl = dsl.lese(text)
        self.striche, self.flaechen = dsl.zerlege(st, False, True), fl
        self.info = dsl.enden(self.striche, opt.get("tol", 2.2))
        b = dsl.grenzen(self.striche, fl)
        if b is None:
            raise dsl.DslFehler("leer")
        self.box = b
        self.nx = opt.get("nx") or bedarf(self.striche, fl, 0, b)
        self.ny = opt.get("ny") or bedarf(self.striche, fl, 1, b)
        # Rahmen: Farbfläche, in schmalen Richtungen auf 40 aufgeweitet
        x0, y0, x1, y1 = b
        if x1 - x0 < 40:
            m = (x0 + x1) / 2
            x0, x1 = m - 20, m + 20
        if y1 - y0 < 40:
            m = (y0 + y1) / 2
            y0, y1 = m - 20, m + 20
        self.rahmen = opt.get("rahmen", (x0, y0, x1, y1))
        self.innen = opt.get("innen")


def lade_teile():
    out, fehler = {}, []
    for f in sorted(glob.glob(os.path.join(HIER, "teile_*.py"))):
        m = importlib.import_module("groove.han." + os.path.basename(f)[:-3])
        for k, v in m.T.items():
            text, opt = (v, {}) if isinstance(v, str) else (v[0], v[1] if len(v) > 1 else {})
            if f.endswith("teile_kana.py"):
                k += ":K"                                       # Kana nicht mit gleichnamigen Han-Bauteilen mischen
            try:
                out[k] = Teil(k, text, opt)
            except (dsl.DslFehler, IndexError, ValueError) as e:
                fehler.append("%s: %s: %s" % (os.path.basename(f), k, e))
    return out, fehler


def lade_plaene():
    out = {}
    for f in sorted(glob.glob(os.path.join(HIER, "plan_*.txt"))):
        for z in open(f, encoding="utf8"):
            z = z.split("#")[0].strip()
            if len(z) >= 2:
                out[z[0]] = z[1:].strip(" =\t").replace(" ", "")
    return out


def baum(plan):
    """Bauplan (Text) -> verschachtelte Tupel (Operator, Teile...) oder Zeichen."""
    pos = 0

    def lies():
        nonlocal pos
        if pos >= len(plan):
            raise PlanFehler("Plan zu kurz: " + plan)
        c = plan[pos]
        pos += 1
        if c in ZWEI:
            return (c, lies(), lies())
        if c in DREI:
            return (c, lies(), lies(), lies())
        if pos < len(plan) and plan[pos] == ":":
            c += plan[pos:pos + 2]
            pos += 2
        return c
    b = lies()
    if pos != len(plan):
        raise PlanFehler("Plan zu lang: " + plan)
    return b


class Satz:
    def __init__(self):
        self.teile, self.fehler = lade_teile()
        self.plaene = lade_plaene()
        self._b = {}

    def aufloesen(self, k, lage="", tiefe=0):
        """Zeichen/Plan -> Baum, dessen Blätter Teil-Objekte sind. lage: l, r, t, b."""
        if tiefe > 18:
            raise PlanFehler("Kreis im Bauplan")
        if isinstance(k, str):
            for kk in ((k + ":" + lage,) if lage else ()) + (k,):
                if kk in self.teile:
                    return self.teile[kk]
            p = self.plaene.get(k[0])
            if not p or p == k[0]:
                raise PlanFehler("Teil fehlt: " + k)
            return self.aufloesen(baum(p), lage, tiefe + 1)
        op = k[0]
        n = len(k) - 1
        lagen = {"⿰": "lr", "⿱": "tb", "⿲": "lmr", "⿳": "tmb"}.get(op, "ei")
        kinder = [self.aufloesen(k[i + 1], lagen[i], tiefe + 1) for i in range(n)]
        return (op,) + tuple(kinder)

    def bedarf(self, b):
        if isinstance(b, Teil):
            return b.nx, b.ny
        k = id(b)
        op = b[0]
        d = [self.bedarf(x) for x in b[1:]]
        if op in "⿰⿲":
            return sum(x[0] for x in d), max(x[1] for x in d)
        if op in "⿱⿳":
            return max(x[0] for x in d), sum(x[1] for x in d)
        if op == "⿻":
            return max(x[0] for x in d), max(x[1] for x in d)
        a, i = b[1], d[1]
        if not isinstance(a, Teil) or not a.innen:
            raise PlanFehler("kein Innenfeld: %s" % (a.name if isinstance(a, Teil) else "Verbund"))
        r = a.rahmen
        bx = (a.innen[2] - a.innen[0]) / (max(r[2], a.innen[2]) - min(r[0], a.innen[0]))
        by = (a.innen[3] - a.innen[1]) / (max(r[3], a.innen[3]) - min(r[1], a.innen[1]))
        return max(a.nx, i[0] / max(bx, 0.3)), max(a.ny, i[1] / max(by, 0.3))

    def setze(self, b, box, out, luecke, neben=None):
        """Verteilt die Blätter auf Felder: out = Liste (Teil, Feld). Felder in Schrift-Einheiten, y nach oben."""
        x0, y0, x1, y1 = box
        if isinstance(b, Teil):
            kurz = b.name[0]
            if neben == "h" and kurz in HOEHE_NEBEN:
                a, e = HOEHE_NEBEN[kurz]
                h = y1 - y0
                y0, y1 = y1 - e * h, y1 - a * h
            if neben == "allein" and kurz in BREITE_UEBER and not feldart(b):
                a, e = BREITE_UEBER[kurz]                          # kastige Zeichen stehen allein nicht randvoll
                w, h = x1 - x0, y1 - y0
                x0, x1 = x0 + a * 0.75 * w, x1 - (1 - e) * 0.75 * w
                r = 0.10 if kurz == "口" else 0.02
                y0, y1 = y0 + r * h, y1 - r * h
            if neben == "v" and (b.name in BREITE_UEBER or kurz in BREITE_UEBER):
                a, e = BREITE_UEBER.get(b.name) or BREITE_UEBER[kurz]
                w = x1 - x0
                x0, x1 = x0 + a * w, x0 + e * w
            out.append((b, (x0, y0, x1, y1)))
            return
        op = b[0]
        d = [self.bedarf(x) for x in b[1:]]
        n = len(b) - 1
        if op in "⿰⿲":
            g = [x[0] + 0.45 for x in d]
            frei = (x1 - x0) - luecke[0] * (n - 1)
            ant = self._anteile(g, 0.25 if n == 2 else 0.2)
            x = x0
            for t, a in zip(b[1:], ant):
                self.setze(t, (x, y0, x + a * frei, y1), out, luecke, "h")
                x += a * frei + luecke[0]
        elif op in "⿱⿳":
            g = [x[1] + 0.35 for x in d]
            frei = (y1 - y0) - luecke[1] * (n - 1)
            ant = self._anteile(g, 0.2 if n == 2 else 0.14)
            y = y1
            for t, a in zip(b[1:], ant):
                self.setze(t, (x0, y - a * frei, x1, y), out, luecke, "v")
                y -= a * frei + luecke[1]
        elif op == "⿻":
            for t in b[1:]:
                self.setze(t, box, out, luecke)
        else:
            a = b[1]
            r, q = a.rahmen, a.innen
            u = (min(r[0], q[0]), min(r[1], q[1]), max(r[2], q[2]), max(r[3], q[3]))
            f = abbildung(a, box, u)
            p, q = f((r[0], r[3])), f((r[2], r[1]))
            out.append((a, (p[0], p[1], q[0], q[1])))
            p, q = f((a.innen[0], a.innen[3])), f((a.innen[2], a.innen[1]))
            self.setze(b[2], (p[0], p[1], q[0], q[1]), out, luecke)

    @staticmethod
    def _anteile(g, mini):
        s = sum(g)
        a = [max(mini, x / s) for x in g]
        s = sum(a)
        return [x / s for x in a]

    def glyphe(self, P, zeichen, feld=FELD):
        b = self.aufloesen(zeichen)
        nx, ny = self.bedarf(b)
        w = P.gewicht
        # Grundstärke: etwas leichter als Moritz Beat, weil Han-Zeichen dichter sind
        tx = interp(w, {200: 34, 400: 70, 700: 116})
        ty = interp(w, {200: 30, 400: 58, 700: 88})
        tx0, ty0 = tx, ty
        bx, by = feld[2] - feld[0], feld[3] - feld[1]
        fuell = interp(w, {200: 0.42, 400: 0.52, 700: 0.62})
        tx = min(tx, fuell * bx / max(nx, 1.0)) if nx > 1 else tx
        ty = min(ty, fuell * by / max(ny, 1.0)) if ny > 1 else ty
        tx, ty = max(tx, 0.62 * tx0), max(ty, 0.62 * ty0)       # nie dünner als 62 % der Grundstärke
        tx = min(tx, ty * 1.45)
        ty = min(ty, tx * 1.0)
        hx, hy = tx / 2, ty / 2
        box = (feld[0] + hx, feld[1] + hy, feld[2] - hx, feld[3] - hy)
        felder = []
        eng = lambda n: max(0.35, min(1.0, 3.6 / max(n, 1)))
        w0 = b[1] if isinstance(b, tuple) and b[0] in "⿴⿵⿶⿷" else b
        if isinstance(w0, Teil) and w0.name[0] in "囗門门匚凵冂鬥":        # Rahmenzeichen wirken größer: etwas einrücken
            box = (box[0] + 34, box[1] + 14, box[2] - 34, box[3] - 14)
        self.setze(b, box, felder, (tx + 46 * eng(nx), ty + 44 * eng(ny)), "allein" if isinstance(b, Teil) else None)
        g = Glyphe(P)
        for t, bo in felder:
            f = abbildung(t, bo)
            fw = 1.0 if feldart(t) else min(1.0, 0.76 * (bo[2] - bo[0]) / max(t.nx - 0.35, 0.5) / tx)
            fh = 1.0 if feldart(t) else min(1.0, 0.76 * (bo[3] - bo[1]) / max(t.ny - 0.35, 0.5) / ty)
            st = Stift(hx * max(fw, 0.5), hy * max(fh, 0.5))
            rho = P.rho * 0.45
            g.konturen.extend(dsl.ziehe(t.striche, t.info, f, st, 1.0, rho, True, None, False))
            for q in t.flaechen:
                raise PlanFehler("Flächen sind in Bauteilen nicht erlaubt: " + t.name)
        g.breite = EM
        g.koerper = (0.0, EM)
        return g


def feldart(t):
    return ":K" in t.name


def abbildung(t, box, rahmen=None):
    r = rahmen or t.rahmen
    sx = (box[2] - box[0]) / (r[2] - r[0])
    sy = (box[3] - box[1]) / (r[3] - r[1])
    return lambda p: (box[0] + (p[0] - r[0]) * sx, box[3] - (p[1] - r[1]) * sy)
