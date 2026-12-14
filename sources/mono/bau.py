# Author: Moritz
# Moritz Code: baut alle Glyphen eines Gewichts.
# Jede Glyphe wird einzeln in die Zelle eingepasst: Die ganze Schrift wird für eine Reihe
# von Zugwerten gebaut (Stift vorab breiter, siehe formen.Param), und je Glyphe gilt der Bau,
# dessen zusammengeschobene Dickte der Zelle am nächsten kommt. Rechnerisch ist das dasselbe,
# als würde das Skelett schmaler gezeichnet und mit dem normalen Stift ausgezogen.
from baukasten import familie, zeichensatz
from baukasten.geometrie import kontur_abbilden
from baukasten.glyphe import Glyphe
from . import formen

ZUEGE = [round(0.44 + 0.01 * i, 2) for i in range(77)]      # 0,44 … 1,20
ZUG_BUCHSTABE = 1.16      # so weit dürfen Buchstaben und Ziffern breiter gezogen werden
_bauten = {}


def _familie(gewicht, zug):
    key = (gewicht, zug)
    if key not in _bauten:
        P = formen.Param(gewicht, zug=zug, duenn=duenn(zug))
        _bauten[key] = (familie.baue(formen, gewicht, zurichtung={}, param=P), P)
    return _bauten[key]


def duenn(zug):
    """Stark zusammengeschobene Zeichen (m, w, M, W, æ, œ, ‰) bekommen leichtere Striche,
    damit ihre Innenräume offen bleiben: ab Zug 0,74 abnehmend bis auf 76 % bei Zug 0,44."""
    if zug >= 0.74:
        return 1.0
    return 1.0 - (0.74 - zug) / 0.30 * 0.24


def _dehnbar(name):
    basis = name.split(".")[0]
    cp = zeichensatz.CODE.get(basis)
    return basis in ("dotlessi", "uni0237") or (cp is not None and zeichensatz.ist_buchstabe_oder_ziffer(cp))


def baue(gewicht):
    D = formen.DICKTE
    namen = list(_familie(gewicht, 1.0)[0])
    gl = {}
    for name in namen:
        a1 = _familie(gewicht, 1.0)[0][name]
        if getattr(a1, "marke", False) or a1.breite == 0:
            zug = 1.0                                   # kombinierende Akzente: Dickte null, unverändert
        else:
            grenze = ZUG_BUCHSTABE if _dehnbar(name) else 1.0
            zug = min((z for z in ZUEGE if z <= grenze),
                      key=lambda z: abs(z * _familie(gewicht, z)[0][name].breite - D))
        fam, P = _familie(gewicht, zug)
        a = fam[name]
        breite = 0.0 if a.breite == 0 else D
        dx = (breite - zug * a.breite) / 2.0            # Rest gleichmäßig auf beide Seiten
        f = lambda p: (p[0] * zug + dx, p[1])
        g = Glyphe(P)
        for attr, wert in a.__dict__.items():
            if attr not in ("P", "konturen", "komp", "anker", "tan", "y0"):
                setattr(g, attr, dict(wert) if isinstance(wert, dict) else wert)
        g.konturen = [kontur_abbilden(k, f) for k in a.aufgeloest(fam)]
        g.komp = []
        g.anker = {an: f(p) for an, p in a.anker.items()}
        g.breite = breite
        g.zug = zug
        gl[name] = g
    return gl
