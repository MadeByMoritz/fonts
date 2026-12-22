# Author: Moritz
# Syrisch (Estrangela), gezeichnet nur nach der Wortbeschreibung in nachweis/spezifikation/syrisch-adlam.md.
# Zeichen, die dort nur mit einer gesetzten Vorlage oder unsicher belegt sind, fehlen mit Absicht.
from .georgisch import versetze
SCHRIFT = dict(name="Syrisch", anker=560)
Z = {}
V, L, R = -14, 100, 80


def setz(c, form, b, t, l, r):
    d = dict(spitz=False, tol=12)
    if l: d["lsb"] = V
    if r: d["rsb"] = V
    Z["U+%04X" % ord(c) if not form else "uni%04X.%s" % (ord(c), form)] = (b, t, d)


def beid(c, b, t, r=None, iso=None, ende=None):
    """Beidseitig verbunden: Körper t endet links auf der Grundlinie bei x=0, rechter Fuß bei x=r."""
    r = b if r is None else r
    re = " M %g 0 H %g" % (r, b + R)
    if iso is None:
        k = versetze(t, L) + " M %g 0 H 0 V 75" % L
        setz(c, "", b + L, k, 0, 0)
        setz(c, "fina", b + L + R, k + versetze(re, L), 0, 1)
    else:
        setz(c, "", iso[0], iso[1], 0, 0)
        setz(c, "fina", ende[0], ende[1], 0, 1)
    setz(c, "init", b, t, 1, 0)
    setz(c, "medi", b + R, t + re, 1, 1)


def rechts(c, b, t, r=None):
    r = b if r is None else r
    setz(c, "", b, t, 0, 0)
    setz(c, "fina", b + R, t + " M %g 0 H %g" % (r, b + R), 0, 1)


rechts("ܐ", 500, "M 480 640 Q 330 480 40 470 V 0 M 255 497 L 420 0 H 500", 420)
beid("ܒ", 460, "M 130 520 H 460 V 0 H 0"); beid("ܓ", 460, "M 40 600 L 460 -200 M 0 0 Q 160 10 290 125", 355)
rechts("ܕ", 330, "M 0 520 H 330 V 0 P 170 -110"); rechts("ܖ", 330, "M 0 520 H 330 V 0"); rechts("ܪ", 330, "M 0 520 H 330 V 0 P 165 690")
rechts("ܗ", 560, "M 100 520 H 560 V 0 M 330 520 V 0 M 100 520 Q 0 500 0 250 Q 0 10 120 10 Q 200 30 190 130"); rechts("ܘ", 440, "M 440 0 V 300 AV 220 520 AH 0 260 AV 200 0 H 290"); rechts("ܙ", 140, "M 0 520 Q 130 440 140 0")
beid("ܚ", 480, "M 480 380 V 0 H 0 M 240 380 V 0"); beid("ܛ", 480, "M 130 750 L 290 -40 Q 320 -210 440 -190 Q 560 -150 480 0 H 0")
beid("ܝ", 160, "M 160 270 V 0 H 0", iso=(180, "M 170 300 Q 170 90 0 0"), ende=(330, "M 170 270 V 0 M 330 0 H 0 V 75"))
KE = "M 20 480 Q 50 330 170 340 Q 260 360 300 440 Q 350 530 420 440 Q 480 330 600 -200"
beid("ܟ", 460, "M 60 330 Q 80 520 250 520 Q 440 500 460 0 H 0", iso=(600, KE), ende=(700, KE + " M 552 0 H 700"))
beid("ܠ", 460, "M 120 750 L 460 0 H 0")
ME = "M 0 550 L 70 520 H 500 V 0 H 170 V 520 M 170 0 L 60 -190"
beid("ܡ", 500, "M 0 550 L 70 520 H 500 V 0 H 330 M 300 520 Q 240 200 110 0 H 0", iso=(500, ME), ende=(580, ME + " M 500 0 H 580"))
beid("ܢ", 240, "M 240 520 V 0 H 0", iso=(660, "M 0 150 L 90 80 L 660 -200"), ende=(460, "M 10 150 L 330 -210 M 143 0 H 460"))
beid("ܣ", 640, "O 170 290 170 290 O 490 215 150 215 M 640 0 H 0", 640); beid("ܥ", 380, "M 70 520 L 380 0 H 0"); beid("ܦ", 480, "O 170 400 140 140 M 170 540 Q 480 460 480 0 H 0")
rechts("ܨ", 480, "M 440 580 V 520 H 150 L 440 90 Q 510 -50 380 -120 Q 240 -190 0 -200", 465); beid("ܩ", 500, "M 120 520 H 500 V 0 H 120 Z M 120 0 H 0"); beid("ܫ", 520, "M 100 520 Q 110 270 260 270 Q 410 270 420 520 M 260 270 V 0 M 520 0 H 0"); rechts("ܬ", 480, "O 150 260 150 260 M 120 750 L 195 505 Q 480 540 480 280 V 0")
s = lambda c, b, t: Z.__setitem__("U+%04X" % c, (b, t, dict(spitz=False, lsb=60, rsb=60)))
s(0x700, 440, "P 220 480 P 220 60 P 40 270 P 400 270"); s(0x701, 90, "P 45 500"); s(0x702, 90, "P 45 50"); s(0x703, 90, "P 45 690 P 45 480"); s(0x704, 90, "P 45 50 P 45 -150"); s(0x705, 300, "P 45 270 P 255 270"); s(0x706, 260, "P 45 380 P 215 180"); s(0x707, 260, "P 215 380 P 45 180"); s(0x708, 260, "P 45 700 P 215 500"); s(0x709, 260, "P 45 50 P 215 -150"); 
o = lambda c, t: Z.__setitem__("U+%04X" % c, (0, t, dict(marke=True, spitz=False, anker={"_top": (0, 560), "top": (0, 800)})))
u = lambda c, t: Z.__setitem__("U+%04X" % c, (0, t, dict(marke=True, spitz=False, anker={"_bottom": (0, 0), "bottom": (0, -200)})))
o(0x735, "P -65 640 0.8 P 65 730 0.8"); u(0x738, "P -70 -120 0.8 P 70 -120 0.8"); u(0x739, "P -65 -170 0.8 P 65 -80 0.8"); u(0x73C, "P 0 -120 0.85"); o(0x73F, "P 0 680 0.9"); o(0x740, "P -330 640 0.85"); o(0x741, "P 0 680 0.65"); u(0x742, "P 0 -120 0.65"); o(0x743, "P 0 640 0.7 P 0 770 0.7"); u(0x744, "P 0 -80 0.7 P 0 -200 0.7"); o(0x745, "P 0 770 0.7 P -65 660 0.7 P 65 660 0.7"); u(0x746, "P 0 -200 0.7 P -65 -90 0.7 P 65 -90 0.7"); o(0x747, "M -50 610 L 50 770")
