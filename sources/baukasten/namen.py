# Author: Moritz
# Benennung der Schnitte: Familien-, Stil-, Datei- und PostScript-Namen aller
# statischen und variablen Fonts. Alle Namen leiten sich aus sources/config.py ab.


# Alle Familien in der Reihenfolge, in der sie gebaut, geprüft und gezeigt werden
ARTEN = ("display", "text", "cursive", "mono", "serif", "serifcursive")
# Die Kursiven und ihre aufrechte Schrift
KURSIV_VON = {"cursive": "text", "serifcursive": "serif"}


def _ohne_leer(s):
    return s.replace(" ", "")


def ist_kursiv(art):
    return art in KURSIV_VON


def hat_kursive(art):
    return art in KURSIV_VON.values()


def anzeigename(cfg, art):
    """Name der Schrift, wie er in sources/config.py steht."""
    return {"display": cfg.DISPLAY_NAME, "text": cfg.TEXT_NAME, "cursive": cfg.CURSIVE_NAME, "mono": cfg.MONO_NAME,
            "serif": cfg.SERIF_NAME, "serifcursive": cfg.SERIF_KURSIV_NAME}[art]


def version(cfg, art):
    """Versionsnummer in den Font-Dateien einer Familie. Familien, an denen sich seit ihrer letzten
    Veröffentlichung nichts geändert hat, behalten ihre Nummer (config.FONT_VERSION)."""
    return getattr(cfg, "FONT_VERSION", {}).get(art, cfg.VERSION)


def dateistamm(cfg, art):
    """Stamm aller Dateinamen einer Schrift: der Name ohne Leerzeichen. Eine Kursive ist ein
    Stil ihrer aufrechten Schrift und hängt ihren Stilnamen mit Bindestrich an (MoritzBeat-Italic)."""
    if ist_kursiv(art):
        return "%s-%s" % (_ohne_leer(anzeigename(cfg, KURSIV_VON[art])), _ohne_leer(cfg.CURSIVE_STIL))
    return _ohne_leer(anzeigename(cfg, art))


def variabel_datei(cfg, art):
    """Dateiname (ohne Endung) des variablen Fonts."""
    return dateistamm(cfg, art) + "[wght]"


def schnitte(cfg, art, instanzen):
    """Liefert je Instanz ein dict mit allen Namen.
    art: eine der ARTEN. instanzen: Liste (Stilname, Gewicht)."""
    out = []
    kursiv = ist_kursiv(art)
    fam = anzeigename(cfg, KURSIV_VON.get(art, art))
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
