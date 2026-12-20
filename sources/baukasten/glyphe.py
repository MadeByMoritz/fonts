# Author: Moritz
# Glyphen-Behälter: sammelt Striche, Flächen, Komponenten und Anker eines Zeichens.
# Die Rezepte der Familien zeichnen aufrecht; eine Neigung (Kursive) wird hier
# auf das Skelett angewendet, bevor der Stift es auszieht. So bleiben die
# Strichstärken nach dem Neigen gleichmäßig.
from .geometrie import (Pfad, Stift, Kappe, rundzug, strichumriss, kontur_abbilden,
                        kontur_flach, KREIS)

WAAGERECHT = (1.0, 0.0)     # Schnittrichtung: waagerechter Schnitt
SENKRECHT = (0.0, 1.0)      # Schnittrichtung: senkrechter Schnitt


class Glyphe:
    def __init__(self, P):
        self.P = P
        self.konturen = []
        self.komp = []          # (Name, dx, dy)
        self.anker = {}         # Name -> (x, y)
        self.breite = 0.0
        self.merk = {}          # gemerkte x-Lagen (z. B. Stammmitte) für abgeleitete Zeichen
        self.tan = getattr(P, "schraeg", 0.0)
        self.y0 = getattr(P, "schraeg_y0", 0.0)

    # --- Neigung
    def _f(self, p):
        return (p[0] + (p[1] - self.y0) * self.tan, p[1])

    def _fv(self, v):
        return (v[0] + v[1] * self.tan, v[1])

    # --- Zeichnen
    def strich(self, pfad, stift=None, a=None, e=None, rho=None, weich=None):
        P = self.P
        stift = stift or P.stift
        if isinstance(a, tuple):
            a = Kappe(a)
        if isinstance(e, tuple):
            e = Kappe(e)
        a = a or Kappe()
        e = e or Kappe()
        merken = getattr(P, "striche_merken", False)
        if merken:
            # Familien, die nachträglich an den Strichenden ansetzen (Serifen von Moritz Rhythm),
            # merken sich jeden Strich so, wie das Rezept ihn aufrecht gezeichnet hat
            strich = dict(pfad=pfad, stift=stift, a=a, e=e, rho=rho, weich=weich, von=len(self.konturen))
            self.__dict__.setdefault("striche", []).append(strich)
        if self.tan and not pfad.zu:
            # Schnittrichtungen mitneigen; ohne Angabe gilt der aufrechte Querschnitt
            from .geometrie import _tangenten, vlinks
            kn = pfad.knoten()
            if a.richtung is None:
                a = Kappe(vlinks(_tangenten(kn[0], pfad.seg[0])[0]), a.rho)
            if e.richtung is None:
                e = Kappe(vlinks(_tangenten(kn[-2], pfad.seg[-1])[1]), e.rho)
            a = Kappe(self._fv(a.richtung), a.rho)
            e = Kappe(self._fv(e.richtung), e.rho)
        if self.tan:
            pfad = pfad.transformiert(self._f)
        rho = P.rho if rho is None else rho
        weich = P.weich if weich is None else weich
        self.konturen.extend(strichumriss(pfad, stift, a, e, rho, weich))
        if merken:
            strich["bis"] = len(self.konturen)
        return self

    def zug(self, pkt, stift=None, a=None, e=None, zu=False, k=None, rho=None, weich=None):
        k = self.P.k if k is None else k
        return self.strich(rundzug(pkt, k=k, zu=zu), stift, a, e, rho, weich)

    def flaeche(self, kontur):
        if self.tan:
            kontur = kontur_abbilden(kontur, self._f)
        self.konturen.append(kontur)
        return self

    def einfuegen(self, andere, dx=0.0, dy=0.0):
        """Übernimmt die Konturen einer anderen (bereits fertigen) Glyphe, verschoben.
        Bei geneigten Schriften wandert die Verschiebung nach oben mit der Neigung mit."""
        dx = dx + dy * self.tan
        f = lambda p: (p[0] + dx, p[1] + dy)
        self.konturen.extend(kontur_abbilden(k, f) for k in andere.konturen)
        return self

    def wie(self, andere):
        """Übernimmt Dickte, Körper und Merkpunkte einer eingefügten Glyphe."""
        self.breite = andere.breite
        self.koerper = andere.koerper
        self.merk = dict(andere.merk)
        for n, p in andere.anker.items():
            self.anker.setdefault(n, p)
        return self

    def komponente(self, name, dx=0.0, dy=0.0):
        self.komp.append((name, dx, dy))
        return self

    def ank(self, name, x, y):
        self.anker[name] = self._f((x, y))
        return self

    # --- Abschluss
    def verschiebe(self, dx, dy=0.0):
        f = lambda p: (p[0] + dx, p[1] + dy)
        self.konturen = [kontur_abbilden(k, f) for k in self.konturen]
        self.komp = [(n, x + dx, y + dy) for n, x, y in self.komp]
        self.anker = {n: f(p) for n, p in self.anker.items()}
        self.merk = {n: x + dx for n, x in self.merk.items()}
        return self

    def fertig(self, lsb, w, rsb, kanten=True):
        """Setzt Vor- und Nachbreite. Das Zeichen wurde ab x=0 mit der Nennbreite w
        gezeichnet. Mit kanten=True gelten lsb/rsb ab den tatsächlichen äußersten
        Kanten des Umrisses (bei geneigten Zeichen: des aufgerichteten Umrisses)."""
        x0, x1 = 0.0, w
        if kanten and self.konturen:
            xs = []
            for k in self.konturen:
                for p in kontur_flach(k, 6):
                    xs.append(p[0] - (p[1] - self.y0) * self.tan)
            x0, x1 = min(xs), max(xs)
        dx = lsb - x0
        self.verschiebe(dx)
        self.breite = lsb + (x1 - x0) + rsb
        self.koerper = (dx, dx + w)
        return self

    # --- Auskunft
    def struktur(self):
        """Punktstruktur für die Kompatibilitätsprüfung der Master."""
        return (tuple("".join(s[0] for s in k["seg"]) for k in self.konturen),
                tuple(n for n, _, _ in self.komp), tuple(sorted(self.anker)))

    def grenzen(self, glyphen=None):
        xs, ys = [], []
        for k in self.aufgeloest(glyphen):
            for p in kontur_flach(k, 6):
                xs.append(p[0])
                ys.append(p[1])
        if not xs:
            return None
        return min(xs), min(ys), max(xs), max(ys)

    def aufgeloest(self, glyphen=None):
        """Alle Konturen einschließlich der Komponenten."""
        out = list(self.konturen)
        if glyphen:
            for n, dx, dy in self.komp:
                f = lambda p, dx=dx, dy=dy: (p[0] + dx, p[1] + dy)
                out.extend(kontur_abbilden(k, f) for k in glyphen[n].aufgeloest(glyphen))
        return out


def svg_pfad(konturen, dx=0.0, dy=0.0, s=1.0):
    """SVG-Pfaddaten (y nach unten) aus Konturen in Schrift-Koordinaten."""
    out = []
    f = lambda p: "%.2f %.2f" % (dx + p[0] * s, dy - p[1] * s)
    for k in konturen:
        out.append("M" + f(k["start"]))
        for sg in k["seg"]:
            if sg[0] == "L":
                out.append("L" + f(sg[1]))
            else:
                out.append("C" + f(sg[1]) + " " + f(sg[2]) + " " + f(sg[3]))
        out.append("Z")
    return "".join(out)
