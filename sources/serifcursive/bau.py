# Author: Moritz
# Moritz Rhythm Italic: baut alle Glyphen eines Gewichts.
# Sie ist Moritz Rhythm eins zu eins, nur geneigt – jede Glyphe, auch Serifen, Tropfen,
# Satzzeichen, Symbole und Akzente. Dickten, Vor- und Nachbreiten und Anker sind dieselben.
#
# Geneigt wird wie bei Moritz Beat Italic (cursive/bau.py) auf zwei Wegen:
#   1. Skelett geneigt, dann zieht der Stift aus; die Serifen-Werkstatt setzt an den geneigten
#      Strichen an. So bleiben die Strichstärken in den Rundungen gleichmäßig.
#   2. Fertiger Umriss von Moritz Rhythm geneigt (Scherung), für Glyphen, deren Rezept spiegelt
#      oder dreht und mit geneigtem Skelett falsch herauskäme.
# Welcher Weg gilt, entscheidet derselbe Vergleich in allen Master-Gewichten wie bei Moritz Beat Italic.
from baukasten import familie
from baukasten.geometrie import kontur_abbilden
from baukasten.glyphe import Glyphe
from cursive.bau import GRENZE, HOEHE, _scheren, _abstand, _punkte, _mittig
from serif import bau as serifbau
from serif import formen as serifformen
from . import formen

_wege = None       # Name -> True (Skelett geneigt) / False (Umriss geneigt), für alle Gewichte gleich
_bauten = {}       # Gewicht -> (Glyphen von Moritz Rhythm, Glyphen mit geneigtem Skelett, Parameter)


def _paar(gewicht):
    """Moritz Rhythm aufrecht und derselbe Bau mit geneigtem Skelett, gleiche Zurichtung."""
    if gewicht not in _bauten:
        aufrecht = serifbau.baue(gewicht)
        bericht = dict(familie.baue.bericht)
        skelett = familie.baue(formen, gewicht, schraeg=formen.SCHRAEG, zurichtung=bericht)
        P = formen.Param(gewicht)
        P.schraeg = formen.SCHRAEG
        P.schraeg_y0 = P.xh / 2.0
        _bauten[gewicht] = (aufrecht, skelett, P)
    return _bauten[gewicht]


def wege():
    """Entscheidet je Glyphe, ob das geneigte Skelett gilt. Geprüft wird in allen Mastern;
    die Wahl muss in allen Gewichten dieselbe sein, sonst wären die Master nicht mischbar."""
    global _wege
    if _wege is not None:
        return _wege
    gut = None
    for w in formen.MASTER:
        aufrecht, skelett, P = _paar(w)
        f = _scheren(P)
        grenze = GRENZE * 2.0 * P.vx + 2.0      # so viel verschiebt der Stift eine Kante höchstens
        ok = set()
        for name, t in aufrecht.items():
            s = skelett.get(name)
            if s is None or t.komp or not t.konturen or s.komp or not s.konturen:
                continue
            if len(s.konturen) != len(t.konturen):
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
    aufrecht, skelett, P = _paar(gewicht)
    f = _scheren(P)
    t = P.schraeg
    gl = {}
    for name, a in aufrecht.items():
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
            if attr not in ("P", "konturen", "komp", "anker", "tan", "y0", "striche"):
                setattr(g, attr, dict(wert) if isinstance(wert, dict) else wert)
        gl[name] = g
    return gl


def kerning_von():
    """Das Kerning stammt aus Moritz Rhythm: Eine Neigung lässt alle waagerechten Abstände zwischen
    zwei Zeichen in jeder Höhe gleich, also gelten dieselben Werte. Liefert Rezept-Modul,
    Glyphen und Parameter der aufrechten Master."""
    return (serifformen, [_paar(w)[0] for w in formen.MASTER], [serifformen.Param(w) for w in formen.MASTER])
