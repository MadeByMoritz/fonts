#!/usr/bin/env python3
# Author: Moritz
# Entwurfsblatt der Kernzeichen (Auftrag Abschnitt 12, Schritt 1): setzt die
# Kernzeichen beider Familien direkt aus den Rezepten. Nur Pfade, kein Text.
#
#   python3 scripts/entwurfsblatt.py
import os
import subprocess
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from entwurf import zeile_svg      # noqa: E402

GROSS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ ÄÖÜ"
KLEIN = "abcdefghijklmnopqrstuvwxyz äöüß"
ZIFF = "0123456789 . , : ; ! ? „Zwölf“ – ™ @"
TEST = "Il1| O0Q B8 S5 rn m cl d"


def blatt(hg, vg, akzent):
    teile = []
    y = 0
    B = 2600

    def titel(text):
        nonlocal y
        y += 120
        svg, _ = zeile_svg("text", 400, text, 80, y, 44, akzent)
        teile.append(svg)
        y += 30

    def zeile(fam, gew, text, groesse):
        nonlocal y
        y += groesse * 1.12
        svg, _ = zeile_svg(fam, gew, text, 80, y, groesse, vg)
        teile.append(svg)
        y += groesse * 0.22

    titel("Moritz Pulse – Display, Bold 700 neben der Wortmarke")
    zeile("display", 700, "MORITZLABS", 190)
    for name, gew in (("ExtraLight 200", 200), ("Regular 400", 400), ("Bold 700", 700), ("Black 900", 900)):
        titel("Moritz Pulse " + name)
        zeile("display", gew, GROSS, 84)
        zeile("display", gew, KLEIN, 84)
        zeile("display", gew, ZIFF, 84)
    titel("Moritz Pulse – Testzeilen")
    zeile("display", 900, "Zwölf Boxkämpfer jagen", 150)
    zeile("display", 700, "Falsches Üben von Xylophonmusik quält jeden Zwerg", 84)
    zeile("display", 400, TEST, 84)
    for name, gew in (("ExtraLight 200", 200), ("Regular 400", 400), ("Bold 700", 700)):
        titel("Moritz Sans " + name)
        zeile("text", gew, GROSS, 84)
        zeile("text", gew, KLEIN, 84)
        zeile("text", gew, ZIFF, 84)
    titel("Moritz Sans – Testzeilen")
    zeile("text", 400, "Falsches Üben von Xylophonmusik quält jeden größeren Zwerg", 76)
    zeile("text", 700, "Zwölf Boxkämpfer jagen Viktor quer über den großen Sylter Deich", 76)
    zeile("text", 400, "HAMBURGEFONSTIV hamburgefonstiv " + TEST, 60)
    zeile("text", 400, "Die Schrift muss bei kleinen Größen sauber lesbar sein: rn gegen m, cl gegen d, Il1|. hallo@moritzsoft.de", 40)
    y += 100
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">'
            '<rect width="100%%" height="100%%" fill="%s"/>%s</svg>' % (B, y, B, y, hg, "".join(teile)))


if __name__ == "__main__":
    ziel = os.path.join(HIER, "..", "specimen", "entwurf")
    os.makedirs(ziel, exist_ok=True)
    for name, hg, vg, ak in (("kernzeichen-dunkel", "#0B0B0F", "#FFFFFF", "#F37B96"),
                             ("kernzeichen-hell", "#FFFFFF", "#0B0B0F", "#7B4DFF")):
        pfad = os.path.join(ziel, name + ".svg")
        with open(pfad, "w") as f:
            f.write(blatt(hg, vg, ak))
        try:
            subprocess.run(["rsvg-convert", "-w", "2600", pfad, "-o", pfad[:-4] + ".png"], check=True)
        except (OSError, subprocess.CalledProcessError):
            print("PNG nicht erzeugt (rsvg-convert fehlt):", name)
