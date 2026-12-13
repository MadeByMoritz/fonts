# Author: Moritz
# Moritz Beat-Cursive: baut alle Glyphen eines Gewichts.
# Buchstaben und Ziffern entstehen aus den kursiven Rezepten; alle übrigen Glyphen
# werden als dieselben Objekte aus Moritz Beat übernommen (Umriss und Dickte gleich).
from baukasten import familie, akzente, kerning, zeichensatz
from baukasten.familie import ZIFFERN, MEDIAEVAL_KLEIN, MEDIAEVAL_TIEF, MEDIAEVAL_HOCH, _rufe, _verweis, _reihe
from text import bau as textbau
from text import formen as textformen
from . import formen, uebernahme


def baue(gewicht):
    text = textbau.baue(gewicht)
    text_bericht = dict(familie.baue.bericht)
    P = formen.Param(gewicht)
    P.schraeg = formen.SCHRAEG
    P.schraeg_y0 = P.xh / 2.0
    rez = familie.rezepte(formen)
    gl = {}
    N = zeichensatz.NAME
    # 1. Buchstaben und Ziffern zeichnen
    for name, f in rez.items():
        if uebernahme.neu_gezeichnet(name) and "." not in name:
            gl[name] = _rufe(f, P, rez)
    # Zurichtung: wie in Moritz Beat (gleiche Dickten, auch der Ziffern); nur die eigenen
    # kursiven Formen werden neu gegen ihre Umgebung abgeglichen
    regeln = getattr(formen, "KERNREGELN", None) or kerning.Regeln()
    for name, (dl, dr) in text_bericht.items():
        if name in gl and name not in formen.EIGENE_FORMEN:
            kerning.anwenden(gl[name], dl, dr)
    # Sollwerte stammen aus Moritz Beat; Bezug sind Buchstaben, die deren Zurichtung tragen
    # (q und b mit geradem Stamm, o als Rundung)
    kerning.zurichten(gl, P, regeln, kerning.glyphenart(gl), nur=list(formen.EIGENE_FORMEN),
                      soll=kerning.sollwerte(text, textformen.Param(gewicht), regeln),
                      links=("q", "o"), rechts=("b", "o"))
    # Ziffern: exakt die Dickten von Moritz Beat
    for zn in ZIFFERN:
        d = text[zn].breite - gl[zn].breite
        kerning.anwenden(gl[zn], d / 2.0, d / 2.0)
    # 2. Akzente und alle übrigen Zeichen aus Moritz Beat übernehmen
    for name, g in text.items():
        if not uebernahme.neu_gezeichnet(name):
            gl[name] = g
    akzente.standard_anker({n: g for n, g in gl.items() if uebernahme.neu_gezeichnet(n)}, P,
                           getattr(formen, "OGONEK", None))
    # 3. Verbundbuchstaben und Akzentbuchstaben aus kursiven Grundbuchstaben
    L, l = gl["L"], gl["l"]
    g = _verweis(P, gl, "L")
    dy = (P.cap - P.xh) / 2.0
    g.komp.append(("periodcentered", L.koerper[0] + (L.koerper[1] - L.koerper[0]) * 0.60
                   - gl["periodcentered"].breite / 2.0 + (P.cap / 2.0 - P.schraeg_y0) * P.schraeg, dy))
    g.anker = dict(L.anker)
    gl["Ldot"] = g
    g = _verweis(P, gl, "l")
    xpc = max(l.koerper[1], l.merk["stamm"] + P.hx) + P.sr * 0.2 - P.sr * 1.15 + P.asc * 0.25 * P.schraeg
    g.komp.append(("periodcentered", xpc, (P.asc - P.xh) / 2.0 * 0.4))
    g.breite = xpc + gl["periodcentered"].breite - P.sr * 0.3
    gl["ldot"] = g
    gl["IJ"] = _reihe(P, gl, ["I", "J"], -P.sg * 0.3)
    gl["ij"] = _reihe(P, gl, ["i", "j"])
    gl["napostrophe"] = _reihe(P, gl, ["quoteright", "n"], -P.sg * 0.5)
    codes = [c for c in zeichensatz.ALLE if N[c] not in gl and akzente.zerlegung(c)]
    gl.update(akzente.komposite(gl, P, codes))
    # 4. Ziffernvarianten
    for zn in MEDIAEVAL_KLEIN:
        gl[zn + ".osf"] = _rufe(rez[zn], P, rez, y0=0.0, H=P.xh)
    for zn in MEDIAEVAL_TIEF:
        gl[zn + ".osf"] = _verweis(P, gl, zn, 0, P.xh - P.cap)
    for zn in MEDIAEVAL_HOCH:
        gl[zn + ".osf"] = _verweis(P, gl, zn)
    gl["zero.zero"] = _rufe(rez["zero.zero"], P, rez)
    gl["zero.zero.osf"] = _rufe(rez["zero.zero"], P, rez, y0=0.0, H=P.xh)
    for zn in ZIFFERN + ["zero.zero"]:
        for suf in ("", ".osf"):
            b = gl[zn + suf]
            # Ziffern behalten die Dickten von Moritz Beat
            gl[zn + suf + ".tf"] = _verweis(P, gl, zn + suf, (P.tab - b.breite) / 2.0, 0, breite=P.tab)
    # 5. Kontrolle: Kein übernommenes Zeichen darf auf ein neu gezeichnetes verweisen
    for name, g in gl.items():
        if not uebernahme.neu_gezeichnet(name):
            for kn, _, _ in g.komp:
                assert not uebernahme.neu_gezeichnet(kn), (name, kn)
    fehlend = [n for n in text if n not in gl and not n.endswith(".ss01")]
    assert not fehlend, fehlend
    return gl


def soll(gewichte):
    """Sollwerte des Kernings je Master: dieselben wie in der aufrechten Schrift."""
    regeln = getattr(formen, "KERNREGELN", None) or kerning.Regeln()
    return [kerning.sollwerte(textbau.baue(w), textformen.Param(w), regeln) for w in gewichte]
