# Author: Moritz
# Benennung der Schnitte: Familien-, Stil-, Datei- und PostScript-Namen aller
# statischen und variablen Fonts. Alle Namen leiten sich aus sources/config.py ab.


def _ohne_leer(s):
    return s.replace(" ", "")


def anzeigename(cfg, art):
    """Name der Schrift, wie er in sources/config.py steht."""
    return {"display": cfg.DISPLAY_NAME, "text": cfg.TEXT_NAME, "cursive": cfg.CURSIVE_NAME, "mono": cfg.MONO_NAME}[art]


def dateistamm(cfg, art):
    """Stamm aller Dateinamen einer Schrift: der Name ohne Leerzeichen. Die Kursive ist ein
    Stil der Text-Schrift und hängt ihren Stilnamen mit Bindestrich an (MoritzBeat-Italic)."""
    if art == "cursive":
        return "%s-%s" % (_ohne_leer(cfg.TEXT_NAME), _ohne_leer(cfg.CURSIVE_STIL))
    return _ohne_leer(anzeigename(cfg, art))


def variabel_datei(cfg, art):
    """Dateiname (ohne Endung) des variablen Fonts."""
    return dateistamm(cfg, art) + "[wght]"


def schnitte(cfg, art, instanzen):
    """Liefert je Instanz ein dict mit allen Namen.
    art: 'display', 'text', 'cursive' oder 'mono'. instanzen: Liste (Stilname, Gewicht)."""
    out = []
    kursiv = art == "cursive"
    fam = {"display": cfg.DISPLAY_NAME, "mono": cfg.MONO_NAME}.get(art, cfg.TEXT_NAME)
    for stil, gew in instanzen:
        ribbi = stil in ("Regular", "Bold")
        d = dict(gewicht=gew, achsname=stil, kursiv=kursiv, fett=(stil == "Bold"))
        # Stilname: "Bold" aufrecht, "Bold Italic" kursiv; der normale kursive Schnitt heißt nur "Italic"
        if kursiv:
            typo = cfg.CURSIVE_STIL if stil == "Regular" else "%s %s" % (stil, cfg.CURSIVE_STIL)
        else:
            typo = stil
        d["typo_familie"], d["typo_stil"] = fam, typo
        d["voll"] = "%s %s" % (fam, typo)
        d["ps"] = "%s-%s" % (_ohne_leer(fam), _ohne_leer(typo))
        # Stilverknüpfung in Vierergruppen: Regular, Italic, Bold, Bold Italic je Gewichtsfamilie
        d["sm_familie"] = fam if ribbi else "%s %s" % (fam, stil)
        d["sm_stil"] = ("bold italic" if kursiv else "bold") if stil == "Bold" else ("italic" if kursiv else "regular")
        d["datei"] = d["ps"]
        d["stil"] = stil
        out.append(d)
    return out


def namenstabelle(d):
    """Einträge der name-Tabelle (Windows/Unicode, englisch) für einen statischen Schnitt."""
    sm = {"regular": "Regular", "bold": "Bold", "italic": "Italic", "bold italic": "Bold Italic"}[d["sm_stil"]]
    n = {1: d["sm_familie"], 2: sm, 4: d["voll"], 6: d["ps"]}
    if d["sm_familie"] != d["typo_familie"] or sm != d["typo_stil"]:
        n[16], n[17] = d["typo_familie"], d["typo_stil"]
    return n
