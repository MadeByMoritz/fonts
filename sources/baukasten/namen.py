# Author: Moritz
# Benennung der Schnitte: Familien-, Stil-, Datei- und PostScript-Namen aller
# statischen und variablen Fonts. Alle Namen leiten sich aus sources/config.py ab.


def _ohne_leer(s):
    return s.replace(" ", "")


def anzeigename(cfg, art):
    """Name der Schrift, wie er in sources/config.py steht."""
    return {"display": cfg.DISPLAY_NAME, "text": cfg.TEXT_NAME, "cursive": cfg.CURSIVE_NAME}[art]


def dateistamm(cfg, art):
    """Stamm aller Dateinamen einer Schrift: der Name ohne Leerzeichen."""
    return _ohne_leer(anzeigename(cfg, art))


def variabel_datei(cfg, art):
    """Dateiname (ohne Endung) des variablen Fonts."""
    return dateistamm(cfg, art) + "[wght]"


def schnitte(cfg, art, instanzen):
    """Liefert je Instanz ein dict mit allen Namen.
    art: 'display', 'text' oder 'cursive'. instanzen: Liste (Stilname, Gewicht)."""
    out = []
    kursiv = art == "cursive"
    eigene = bool(cfg.CURSIVE_EIGENE_FAMILIE)
    if art == "display":
        fam = cfg.DISPLAY_NAME
    elif art == "text" or (kursiv and not eigene):
        fam = cfg.TEXT_NAME
    else:
        fam = cfg.CURSIVE_NAME
    for stil, gew in instanzen:
        ribbi = stil in ("Regular", "Bold")
        d = dict(gewicht=gew, achsname=stil, kursiv=kursiv and not eigene, fett=(stil == "Bold"))
        if not kursiv:
            d["typo_familie"], d["typo_stil"] = fam, stil
            d["voll"] = "%s %s" % (fam, stil)
            d["ps"] = "%s-%s" % (_ohne_leer(fam), stil)
            d["sm_familie"] = fam if ribbi else "%s %s" % (fam, stil)
            d["sm_stil"] = "bold" if stil == "Bold" else "regular"
        elif not eigene:
            # kursiver Stil der Familie Moritz Beat, mit Regular und Bold stilverknüpft
            d["typo_familie"] = fam
            d["typo_stil"] = "Cursive" if stil == "Regular" else "%s Cursive" % stil
            d["voll"] = cfg.CURSIVE_NAME if stil == "Regular" else "%s %s" % (cfg.CURSIVE_NAME, stil)
            d["ps"] = _ohne_leer(cfg.CURSIVE_NAME) + ("" if stil == "Regular" else stil)
            d["sm_familie"] = fam if ribbi else "%s %s" % (fam, stil)
            d["sm_stil"] = "bold italic" if stil == "Bold" else "italic"
        else:
            # eigene Familie Moritz Beat-Cursive ohne Stilverknüpfung zu Moritz Beat
            d["typo_familie"], d["typo_stil"] = fam, stil
            d["voll"] = fam if stil == "Regular" else "%s %s" % (fam, stil)
            d["ps"] = _ohne_leer(fam) + ("" if stil == "Regular" else stil)
            d["sm_familie"] = fam if ribbi else "%s %s" % (fam, stil)
            d["sm_stil"] = "bold" if stil == "Bold" else "regular"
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
