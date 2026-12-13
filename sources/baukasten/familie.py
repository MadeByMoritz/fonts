# Author: Moritz
# Setzt den vollständigen Glyphensatz einer Familie für ein Gewicht zusammen:
# Rezepte der Familie, gemeinsame Rezepte, Akzente, Akzentbuchstaben.
import inspect

from . import zeichen, akzente, zeichensatz


def baue(formen, gewicht, schraeg=0.0):
    P = formen.Param(gewicht)
    P.schraeg = schraeg
    P.schraeg_y0 = P.xh / 2.0
    rez = dict(zeichen.R)
    rez.update(formen.R)
    gl = {}
    for name, f in rez.items():
        if "R_familie" in inspect.signature(f).parameters:
            gl[name] = f(P, R_familie=rez)
        else:
            gl[name] = f(P)
    gl.update(akzente.marken(P))
    akzente.standard_anker(gl, P, getattr(formen, "OGONEK", None))
    gl.update(akzente.freistehend(P, gl))
    gl.update(akzente.komposite(gl, P, [c for c in zeichensatz.ALLE if zeichensatz.NAME[c] not in gl
                                         and akzente.zerlegung(c) and _da(gl, c)]))
    return gl


def _da(gl, cp):
    z = akzente.zerlegung(cp)
    n = zeichensatz.NAME.get(z[0]) or zeichensatz.glyphname(z[0])
    return n in gl
