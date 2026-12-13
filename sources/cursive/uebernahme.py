# Author: Moritz
# Übernahme-Liste der Kursiven: Welche Zeichen neu gezeichnet werden und welche
# eins zu eins (Umriss und Dickte) aus dem gleich schweren Schnitt von Moritz Sans
# stammen. Regel nach Auftrag Abschnitt 5a: neu gezeichnet werden A–Z, a–z, 0–9
# und alle Akzent- und Sonderbuchstaben; alles andere wird übernommen.
from baukasten import zeichensatz

# Varianten der Ziffern 0–9, die ebenfalls neu gezeichnet werden
ZIFFERN_SUFFIXE = (".osf", ".tf", ".osf.tf", ".zero", ".zero.tf", ".zero.osf", ".zero.osf.tf")
# nicht kodierte Hilfsbuchstaben
HILFSBUCHSTABEN = ("dotlessi", "uni0237")


def neu_gezeichnet(name):
    """Wahr für Glyphen, die die Kursive selbst zeichnet."""
    if name in HILFSBUCHSTABEN:
        return True
    basis, punkt, rest = name.partition(".")
    cp = zeichensatz.CODE.get(basis)
    if cp is None:
        return False
    if not zeichensatz.ist_buchstabe_oder_ziffer(cp):
        return False
    if not punkt:
        return True
    if 0x30 <= cp <= 0x39:
        return ("." + rest) in ZIFFERN_SUFFIXE
    return False      # z. B. O.ss01 gibt es in der Kursiven nicht


def liste(glyphen):
    """(neu gezeichnet, übernommen) als sortierte Namenslisten."""
    neu = sorted(n for n in glyphen if neu_gezeichnet(n))
    alt = sorted(n for n in glyphen if not neu_gezeichnet(n))
    return neu, alt
