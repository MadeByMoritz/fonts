# Author: Moritz
# Die Kursive: baut alle Glyphen eines Gewichts.
# Sie ist Moritz Beat eins zu eins, nur geneigt – jede Glyphe, auch Satzzeichen,
# Symbole und Akzente. Dickten, Vor- und Nachbreiten und Anker sind dieselben.
#
# Geneigt wird auf zwei Wegen, das Ergebnis liegt an derselben Stelle:
#   1. Skelett geneigt, dann zieht der Stift aus. So bleiben die Strichstärken in den
#      Rundungen gleichmäßig. Das ist der Weg für alle Glyphen mit eigenem Rezept,
#      deren Rezept die Neigung verträgt (Buchstaben, Ziffern, die meisten Zeichen).
#   2. Fertiger Umriss von Moritz Beat geneigt (Scherung). Das ist der Weg für Glyphen,
#      deren Rezept spiegelt oder dreht und mit geneigtem Skelett falsch herauskäme.
# Welcher Weg gilt, entscheidet ein Vergleich in allen Master-Gewichten: Weg 1 nur,
# wenn sein Umriss überall dicht am gescherten Umriss von Moritz Beat liegt.
from baukasten import familie
from baukasten.geometrie import kontur_abbilden, kontur_flach
from baukasten.glyphe import Glyphe
from text import bau as textbau
from text import formen as textformen
from . import formen

GRENZE = 0.11      # zulässiger Abstand zum gescherten Umriss, als Anteil der Stammstärke
HOEHE = 2.5        # zulässige Abweichung der Ober- und Unterkante in Einheiten
_wege = None       # Name -> True (Skelett geneigt) / False (Umriss geneigt), für alle Gewichte gleich
_bauten = {}       # Gewicht -> (Glyphen von Moritz Beat, Glyphen mit geneigtem Skelett, Parameter)


def _paar(gewicht):
    """Moritz Beat aufrecht und derselbe Bau mit geneigtem Skelett, gleiche Zurichtung."""
    if gewicht not in _bauten:
        text = textbau.baue(gewicht)
        bericht = dict(familie.baue.bericht)
        skelett = familie.baue(formen, gewicht, schraeg=formen.SCHRAEG, zurichtung=bericht)
        P = formen.Param(gewicht)
        P.schraeg = formen.SCHRAEG
        P.schraeg_y0 = P.xh / 2.0
        _bauten[gewicht] = (text, skelett, P)
    return _bauten[gewicht]


def _scheren(P):
    return lambda p: (p[0] + (p[1] - P.schraeg_y0) * P.schraeg, p[1])


def _abstand(a, b):
    """Größter Abstand eines Punktes aus a zur Punktmenge b."""
    m = 0.0
    for p in a:
        m = max(m, min((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 for q in b))
    return m ** 0.5


def _punkte(konturen):
    return [p for k in konturen for p in kontur_flach(k, 4)]


def _mittig(s, t):
    """Umriss mit geneigtem Skelett, in die Dickte von Moritz Beat eingemittet. Geneigte Stämme
    sind waagerecht gemessen eine Spur breiter; die Dickte bleibt trotzdem die von Moritz Beat."""
    dx = (t.breite - s.breite) / 2.0
    return [kontur_abbilden(k, lambda p: (p[0] + dx, p[1])) for k in s.konturen]


def wege():
    """Entscheidet je Glyphe, ob das geneigte Skelett gilt. Geprüft wird in allen Mastern;
    die Wahl muss in allen Gewichten dieselbe sein, sonst wären die Master nicht mischbar."""
    global _wege
    if _wege is not None:
        return _wege
    gut = None
    for w in formen.MASTER:
        text, skelett, P = _paar(w)
        f = _scheren(P)
        grenze = GRENZE * 2.0 * P.vx + 2.0      # so viel verschiebt der Stift eine Kante höchstens
        ok = set()
        for name, t in text.items():
            s = skelett.get(name)
            if s is None or t.komp or not t.konturen or s.komp or not s.konturen:
                continue
            a = _punkte(_mittig(s, t))
            b = _punkte(kontur_abbilden(k, f) for k in t.konturen)
            hoehe = max(abs(min(p[1] for p in a) - min(p[1] for p in b)), abs(max(p[1] for p in a) - max(p[1] for p in b)))
            if hoehe <= HOEHE and max(_abstand(a, b), _abstand(b, a)) <= grenze:
                ok.add(name)
        gut = ok if gut is None else gut & ok
    _wege = {name: name in gut for name in _paar(formen.MASTER[0])[0]}
    return _wege


def baue(gewicht):
    weg = wege()
    text, skelett, P = _paar(gewicht)
    f = _scheren(P)
    t = P.schraeg
    gl = {}
    for name, a in text.items():
        if name.endswith(".ss01"):
            continue                              # die Zeitmarke gibt es nur in Moritz Pulse
        g = Glyphe(P)
        if weg.get(name):
            g.konturen = _mittig(skelett[name], a)
        else:
            g.konturen = [kontur_abbilden(k, f) for k in a.konturen]
        # Komponenten: Eine Verschiebung nach oben wandert mit der Neigung nach rechts
        g.komp = [(kn, dx + dy * t, dy) for kn, dx, dy in a.komp]
        g.anker = {an: f(p) for an, p in a.anker.items()}
        # alles Übrige gilt unverändert: Dickte, Körper, Merkpunkte, Kennzeichen wie Marke oder Codepunkte
        for attr, wert in a.__dict__.items():
            if attr not in ("P", "konturen", "komp", "anker", "tan", "y0"):
                setattr(g, attr, dict(wert) if isinstance(wert, dict) else wert)
        gl[name] = g
    return gl


def kerning_von():
    """Das Kerning stammt aus Moritz Beat: Eine Neigung lässt alle waagerechten Abstände zwischen
    zwei Zeichen in jeder Höhe gleich, also gelten dieselben Werte. Liefert Rezept-Modul,
    Glyphen und Parameter der aufrechten Master."""
    return (textformen, [_paar(w)[0] for w in formen.MASTER], [textformen.Param(w) for w in formen.MASTER])
