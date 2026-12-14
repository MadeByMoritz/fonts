# Author: Moritz
# Setzt den vollständigen Glyphensatz einer Familie für ein Gewicht zusammen:
# Rezepte der Familie, gemeinsame Rezepte, Akzente, Akzentbuchstaben und alle
# abgeleiteten Zeichen (Tabellen- und Mediävalziffern, Hoch-/Tiefstellungen,
# Brüche, Versal-Satzzeichen).
import inspect

from . import zeichen, akzente, zeichensatz, kerning
from .glyphe import Glyphe

ZIFFERN = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
HOCH = ["uni2070", "uni00B9", "uni00B2", "uni00B3", "uni2074", "uni2075", "uni2076", "uni2077", "uni2078", "uni2079"]
TIEF = ["uni2080", "uni2081", "uni2082", "uni2083", "uni2084", "uni2085", "uni2086", "uni2087", "uni2088", "uni2089"]
BRUECHE = {"onequarter": (1, 4), "onehalf": (1, 2), "threequarters": (3, 4), "onethird": (1, 3), "twothirds": (2, 3)}
# Satzzeichen mit Versalfassung (Feature case) und ihre Anhebung als Anteil von (Versalhöhe - x-Höhe)
VERSAL = {"hyphen": 0.5, "uni2010": 0.5, "uni2011": 0.5, "endash": 0.5, "emdash": 0.5, "uni2015": 0.5,
          "guilsinglleft": 0.5, "guilsinglright": 0.5, "guillemotleft": 0.5, "guillemotright": 0.5,
          "periodcentered": 0.5, "bullet": 0.5, "exclamdown": 1.0, "questiondown": 1.0,
          "parenleft": 0.3, "parenright": 0.3, "bracketleft": 0.3, "bracketright": 0.3,
          "braceleft": 0.3, "braceright": 0.3, "at": 0.36}
MEDIAEVAL_KLEIN = ("zero", "one", "two")                         # x-Höhe
MEDIAEVAL_TIEF = ("three", "four", "five", "seven", "nine")      # hängen unter die Grundlinie
MEDIAEVAL_HOCH = ("six", "eight")                                # wie Versalziffern


def _rufe(f, P, rez, **kw):
    if "R_familie" in inspect.signature(f).parameters:
        return f(P, R_familie=rez, **kw)
    return f(P, **kw)


def _verweis(P, gl, basis, dx=0.0, dy=0.0, breite=None):
    """Glyphe, die eine andere als Komponente übernimmt."""
    g = Glyphe(P)
    b = gl[basis]
    g.komponente(basis, dx + dy * g.tan, dy)
    g.breite = b.breite if breite is None else breite
    if hasattr(b, "koerper"):
        g.koerper = (b.koerper[0] + dx, b.koerper[1] + dx)
    return g


def _reihe(P, gl, teile, abstand=0.0):
    g = Glyphe(P)
    x = 0.0
    for n in teile:
        g.komponente(n, x, 0)
        x += gl[n].breite + abstand
    g.breite = x - abstand
    return g


def rezepte(formen):
    rez = dict(zeichen.R)
    rez.update(formen.R)
    return rez


def baue(formen, gewicht, schraeg=0.0, zurichtung=None, param=None):
    """zurichtung: Korrekturen der Vor- und Nachbreiten aus einem anderen Bau (Name -> (links, rechts)).
    Damit übernimmt die geneigte Schrift exakt die Zurichtung der aufrechten.
    param: fertige Parameter statt formen.Param(gewicht)."""
    P = param or formen.Param(gewicht)
    P.schraeg = schraeg
    P.schraeg_y0 = P.xh / 2.0
    rez = rezepte(formen)
    gl = {}
    for name, f in rez.items():
        gl[name] = _rufe(f, P, rez)
    if zurichtung is None:
        regeln = getattr(formen, "KERNREGELN", None) or kerning.Regeln()
        bericht = kerning.zurichten(gl, P, regeln, kerning.glyphenart(gl))
    else:
        bericht = dict(zurichtung)
        for name, (dl, dr) in bericht.items():
            if name in gl:
                kerning.anwenden(gl[name], dl, dr)
    ergaenze(gl, P, rez, formen)
    baue.bericht = bericht
    return gl


def ergaenze(gl, P, rez, formen):
    """Akzente, Akzentbuchstaben und abgeleitete Zeichen."""
    N = zeichensatz.NAME
    gl.update(akzente.marken(P))
    akzente.standard_anker(gl, P, getattr(formen, "OGONEK", None))
    gl.update(akzente.freistehend(P, gl))

    # --- Verbundzeichen
    d = P.pg
    L, l = gl["L"], gl["l"]
    g = _verweis(P, gl, "L")
    g.komponente("periodcentered", L.koerper[0] + (L.koerper[1] - L.koerper[0]) * 0.60 - gl["periodcentered"].breite / 2.0,
                 (P.cap - P.xh) / 2.0)
    g.anker = dict(L.anker)
    gl["Ldot"] = g
    g = _verweis(P, gl, "l")
    xpc = max(l.koerper[1], l.merk["stamm"] + P.hx) + P.sr * 0.2 - P.sr * 1.15
    g.komponente("periodcentered", xpc, (P.asc - P.xh) / 2.0 * 0.4)
    g.breite = xpc + gl["periodcentered"].breite - P.sr * 0.3
    gl["ldot"] = g
    gl["IJ"] = _reihe(P, gl, ["I", "J"], -P.sg * 0.3)
    gl["ij"] = _reihe(P, gl, ["i", "j"])
    gl["napostrophe"] = _reihe(P, gl, ["quoteright", "n"], -P.sg * 0.9)
    g = Glyphe(P)
    g.einfuegen(gl["N"])
    g.einfuegen(gl["ordmasculine"], gl["N"].breite - P.sr * 0.6, 0)
    g.breite = gl["N"].breite - P.sr * 0.6 + gl["ordmasculine"].breite
    gl["uni2116"] = g

    # --- Akzentbuchstaben
    codes = [c for c in zeichensatz.ALLE if N[c] not in gl and akzente.zerlegung(c)]
    komp = akzente.komposite(gl, P, codes)
    gl.update(komp)
    if "O.ss01" in gl:
        gl["O.ss01"].anker = dict(gl["O"].anker)
        for name, g in list(komp.items()):
            if g.komp and g.komp[0][0] == "O":
                h = Glyphe(P)
                h.komp = [("O.ss01",) + g.komp[0][1:]] + list(g.komp[1:])
                h.breite, h.koerper, h.anker = g.breite, g.koerper, dict(g.anker)
                gl[name + ".ss01"] = h

    # --- kleine Ziffern: Nenner (gezeichnet), Zähler, Hoch- und Tiefstellung (Verweise)
    Pk = zeichen.klein_param(P)
    Pk.schraeg = getattr(P, "schraeg", 0.0)                 # kleine Ziffern neigen sich mit
    Pk.schraeg_y0 = getattr(P, "schraeg_y0", 0.0)
    for i, zn in enumerate(ZIFFERN):
        gl[zn + ".dnom"] = _rufe(rez[zn], Pk, rez)
        gl[zn + ".numr"] = _verweis(P, gl, zn + ".dnom", 0, P.cap - Pk.cap)
        gl[HOCH[i]] = _verweis(P, gl, zn + ".dnom", 0, P.cap * 1.07 - Pk.cap)
        gl[TIEF[i]] = _verweis(P, gl, zn + ".dnom", 0, -P.cap * 0.20)
    for name, (a, b) in BRUECHE.items():
        gl[name] = _reihe(P, gl, [ZIFFERN[a] + ".numr", "fraction", ZIFFERN[b] + ".dnom"])

    # --- Ziffernvarianten: Mediäval (.osf), durchgestrichene Null (.zero), Tabellenbreite (.tf)
    for zn in MEDIAEVAL_KLEIN:
        gl[zn + ".osf"] = _rufe(rez[zn], P, rez, y0=0.0, H=P.xh)
    for zn in MEDIAEVAL_TIEF:
        gl[zn + ".osf"] = _verweis(P, gl, zn, 0, P.xh - P.cap)
    for zn in MEDIAEVAL_HOCH:
        gl[zn + ".osf"] = _verweis(P, gl, zn)
    gl["zero.zero.osf"] = _rufe(rez["zero.zero"], P, rez, y0=0.0, H=P.xh)
    for zn in ZIFFERN + ["zero.zero"]:
        for suf in ("", ".osf"):
            b = gl[zn + suf]
            gl[zn + suf + ".tf"] = _verweis(P, gl, zn + suf, (P.tab - b.breite) / 2.0, 0, breite=P.tab)

    # --- Versalfassungen der Satzzeichen
    for name, anteil in VERSAL.items():
        gl[name + ".case"] = _verweis(P, gl, name, 0, (P.cap - P.xh) * anteil)
    return gl


def reihenfolge(gl):
    """Glyphenreihenfolge: .notdef, Leerzeichen, kodierte Zeichen nach Gruppen, Rest."""
    N = zeichensatz.NAME
    vorn = [".notdef", "space"]
    kodiert = [N[c] for c in zeichensatz.ALLE if N[c] in gl and N[c] not in vorn]
    rest = sorted(n for n in gl if n not in vorn and n not in set(kodiert))
    return vorn + kodiert + rest


def kategorien(gl):
    """GDEF-Klassen: kombinierende Akzente sind Marken, alle übrigen Zeichen Grundzeichen."""
    return {n: ("mark" if getattr(g, "marke", False) else "base") for n, g in gl.items() if n != ".notdef"}


def kerning_berechnen(formen, master_gl, master_P, soll=None):
    """Klassen-Kerning einer Familie über alle Master. soll: fremde Sollwerte je Master
    (die Kursive übernimmt die der aufrechten Schrift)."""
    regeln = getattr(formen, "KERNREGELN", None) or kerning.Regeln()
    art = kerning.glyphenart(master_gl[0])
    namen = [n for n in reihenfolge(master_gl[0]) if n in art]
    return kerning.berechne(master_gl, master_P, namen, art, regeln, soll)
