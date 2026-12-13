# Author: Moritz
# Erzeugt den OpenType-Feature-Code (features.fea) einer Familie aus dem
# Glyphensatz. kern, mark und mkmk erzeugt der Bau aus Kerning und Ankern.
# Der Code ist selbst geschrieben; es wurde kein Feature-Code übernommen.
from . import akzente, zeichensatz
from .familie import ZIFFERN, HOCH, TIEF, VERSAL


def _kl(name, glyphen):
    return "@%s = [%s];" % (name, " ".join(glyphen))


def erzeuge(gl, zeitmarke=False):
    da = lambda n: n in gl
    z = ZIFFERN
    osf = [n + ".osf" for n in z]
    tf = [n + ".tf" for n in z]
    osf_tf = [n + ".osf.tf" for n in z]
    numr = [n + ".numr" for n in z]
    dnom = [n + ".dnom" for n in z]
    oben = [m for m in akzente.OBEN]
    oben_v = [m + ".case" for m in oben]
    versalien = sorted(n for n, g in gl.items()
                       if n in zeichensatz.CODE and chr(zeichensatz.CODE[n]).isupper())
    vers = sorted(VERSAL)
    out = []
    w = out.append
    w("# Automatisch erzeugt von sources/baukasten/features.py – nicht von Hand ändern.")
    w("languagesystem DFLT dflt;")
    w("languagesystem latn dflt;")
    w("")
    w(_kl("Ziffern", z)); w(_kl("Mediaeval", osf)); w(_kl("Tabelle", tf)); w(_kl("MediaevalTabelle", osf_tf))
    w(_kl("Zaehler", numr)); w(_kl("Nenner", dnom)); w(_kl("Hoch", HOCH)); w(_kl("Tief", TIEF))
    w(_kl("AkzentOben", oben)); w(_kl("AkzentObenVersal", oben_v)); w(_kl("Versalien", versalien))
    w(_kl("SatzKlein", vers)); w(_kl("SatzVersal", [n + ".case" for n in vers]))
    w("")
    w("# Zusammensetzung: i und j verlieren vor einem Akzent den Punkt; über Versalien stehen flache Akzente")
    w("feature ccmp {")
    w("    lookup ccmp_punktlos {")
    w("        sub i' @AkzentOben by dotlessi;")
    w("        sub j' @AkzentOben by uni0237;")
    w("    } ccmp_punktlos;")
    w("    lookup ccmp_versal {")
    w("        sub @Versalien @AkzentOben' by @AkzentObenVersal;")
    w("        sub @AkzentObenVersal @AkzentOben' by @AkzentObenVersal;")
    w("    } ccmp_versal;")
    w("} ccmp;")
    w("")
    w("# Ziffern: Versal-/Mediävalziffern, proportional/tabellarisch")
    w("feature lnum {")
    w("    sub @Mediaeval by @Ziffern;")
    w("    sub @MediaevalTabelle by @Tabelle;")
    w("    sub zero.zero.osf by zero.zero;")
    w("    sub zero.zero.osf.tf by zero.zero.tf;")
    w("} lnum;")
    w("feature pnum {")
    w("    sub @Tabelle by @Ziffern;")
    w("    sub @MediaevalTabelle by @Mediaeval;")
    w("    sub zero.zero.tf by zero.zero;")
    w("    sub zero.zero.osf.tf by zero.zero.osf;")
    w("} pnum;")
    w("feature onum {")
    w("    sub @Ziffern by @Mediaeval;")
    w("    sub @Tabelle by @MediaevalTabelle;")
    w("    sub zero.zero by zero.zero.osf;")
    w("    sub zero.zero.tf by zero.zero.osf.tf;")
    w("} onum;")
    w("feature tnum {")
    w("    sub @Ziffern by @Tabelle;")
    w("    sub @Mediaeval by @MediaevalTabelle;")
    w("    sub zero.zero by zero.zero.tf;")
    w("    sub zero.zero.osf by zero.zero.osf.tf;")
    w("} tnum;")
    w("feature zero {")
    w("    sub zero by zero.zero;")
    w("    sub zero.tf by zero.zero.tf;")
    w("    sub zero.osf by zero.zero.osf;")
    w("    sub zero.osf.tf by zero.zero.osf.tf;")
    w("} zero;")
    w("")
    w("# Brüche: Schrägstrich wird Bruchstrich, Ziffern davor Zähler, danach Nenner")
    w("feature frac {")
    w("    lookup frac_strich { sub slash by fraction; } frac_strich;")
    w("    lookup frac_zaehler { sub @Ziffern by @Zaehler; } frac_zaehler;")
    w("    lookup frac_nenner { sub [fraction @Nenner] @Zaehler' by @Nenner; } frac_nenner;")
    w("} frac;")
    w("feature numr { sub @Ziffern by @Zaehler; } numr;")
    w("feature dnom { sub @Ziffern by @Nenner; } dnom;")
    w("feature sups { sub @Ziffern by @Hoch; } sups;")
    w("feature subs { sub @Ziffern by @Tief; } subs;")
    w("feature sinf { sub @Ziffern by @Tief; } sinf;")
    w("feature ordn {")
    w("    sub [@Ziffern @Mediaeval] [a o]' by [ordfeminine ordmasculine];")
    w("    sub N o period by uni2116;")
    w("} ordn;")
    w("")
    w("# Versalsatz: höher gestellte Satzzeichen")
    w("feature case { sub @SatzKlein by @SatzVersal; } case;")
    if zeitmarke:
        zm = sorted(n for n in gl if n.endswith(".ss01"))
        w("")
        w("# Stilvariante 1: O mit Zeitmarke (12-Uhr-Strich) wie in der MoritzLabs-Wortmarke")
        w("feature ss01 {")
        w("    featureNames { name \"Zeitmarken-O\"; name 3 1 0x0407 \"Zeitmarken-O\"; };")
        w("    sub [%s] by [%s];" % (" ".join(n[:-5] for n in zm), " ".join(zm)))
        w("} ss01;")
    w("")
    return "\n".join(out)
