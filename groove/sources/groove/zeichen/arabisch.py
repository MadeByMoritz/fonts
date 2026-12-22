# Author: Moritz
# Arabisch, Persisch, Urdu (Grundbestand): Grundformen mit vier Lagen, Punkte und Hamza werden gesetzt.
SCHRIFT = dict(name="Arabisch", oben=(700, 750), unten=(0, -210), anker=500)
Z = {}
V = -14          # Verbindungsseite: leicht in den Nachbarn hinein
ORT = {}


def hamza(x, y, s=1.0):
    f = lambda a, b: "%g %g" % (x + a * s, y + b * s)
    return "S 0.75 M %s Q %s %s Q %s %s Q %s %s M %s L %s S 1" % (
        f(75, 95), f(20, 130), f(-30, 105), f(-75, 60), f(-20, 20), f(20, 5), f(60, 15), f(-90, -55), f(95, 5))


def punkte(n, x, y, unten=False):
    if n == 1:
        return "P %g %g 0.95" % (x, y)
    zwei = "P %g %g 0.95 P %g %g 0.95" % (x - 68, y, x + 68, y)
    if n == 2:
        return zwei
    d = -112 if unten else 112
    return zwei + " P %g %g 0.95" % (x, y + d)


def setz(cp, form, b, text, l, r, **o):
    n = "U+%04X" % cp if form == "" else "uni%04X.%s" % (cp, form)
    d = dict(spitz=False)
    if l:
        d["lsb"] = V
    if r:
        d["rsb"] = V
    d.update(o)
    Z[n] = (b, text, d)


# Grundformen: Lage -> (Breite, Striche, Mitte oben (x, y), Mitte unten (x, y))
G = {
    "beh": {"": (760, "M 0 240 V 130 AV 130 0 H 630 AH 760 130 V 250", (380, 270), (380, -140)),
            "fina": (820, "M 0 240 V 130 AV 130 0 H 820", (400, 270), (400, -140)),
            "init": (230, "M 0 0 H 110 AH 230 120 V 280", (150, 430), (150, -140)),
            "medi": (300, "M 0 0 H 300 M 160 0 V 270", (160, 430), (160, -140))},
    "hah": {"": (570, "M 20 390 Q 120 470 250 425 L 550 380 M 550 380 Q 40 330 40 20 AV 320 -210 Q 470 -210 560 -150", (330, 570), (330, 40)),
            "fina": (640, "M 30 330 Q 120 370 210 270 L 440 0 H 640 M 330 130 Q 40 60 40 -50 AV 300 -220 Q 440 -220 530 -170", (260, 490), (330, -70)),
            "init": (560, "M 40 400 Q 150 440 260 350 L 540 130 M 540 130 Q 440 0 280 0 H 0", (270, 550), (270, -140)),
            "medi": (640, "M 40 400 Q 150 440 260 350 L 540 130 M 540 130 Q 440 0 280 0 H 0 M 280 0 H 640", (270, 550), (270, -140))},
    "dal": {"": (340, "M 60 480 Q 340 400 340 150 AV 180 0 H 0", (160, 620), (170, -140)),
            "fina": (450, "M 60 480 Q 310 370 310 0 M 0 0 H 450", (170, 620), (170, -140))},
    "reh": {"": (290, "M 290 280 V 70 Q 280 -190 0 -200", (240, 430), (150, -140)),
            "fina": (400, "M 270 170 V 30 Q 250 -190 0 -200 M 268 0 H 400", (250, 320), (150, -140))},
    "seen": {"": (1010, "M 1010 260 V 0 H 600 M 810 0 V 230 M 610 230 V 0 AV 320 -210 AH 40 0 V 120", (810, 400), (810, -140)),
             "fina": (1130, "M 1010 250 V 0 M 1130 0 H 610 M 810 0 V 230 M 610 230 V 0 AV 320 -210 AH 40 0 V 120", (810, 400), (810, -140)),
             "init": (640, "M 0 0 H 640 V 260 M 430 0 V 230 M 220 0 V 230", (430, 400), (430, -140)),
             "medi": (760, "M 0 0 H 760 M 640 0 V 250 M 430 0 V 230 M 220 0 V 230", (430, 400), (430, -140))},
    "sad": {"": (1000, "M 390 220 V 0 AV 215 -210 AH 40 0 V 120 M 390 0 H 880 AH 1000 120 AV 850 290 Q 660 290 510 0", (800, 440), (800, -140)),
            "fina": (1120, "M 390 220 V 0 AV 215 -210 AH 40 0 V 120 M 390 0 H 1120 M 880 0 AH 1000 120 AV 850 290 Q 660 290 510 0", (800, 440), (800, -140)),
            "init": (820, "M 0 0 H 700 AH 820 120 AV 670 290 Q 480 290 330 0 M 200 0 V 220", (620, 440), (620, -140)),
            "medi": (930, "M 0 0 H 930 M 700 0 AH 820 120 AV 670 290 Q 480 290 330 0 M 200 0 V 220", (620, 440), (620, -140))},
    "tah": {"": (640, "M 0 0 H 520 AH 640 120 AV 490 290 Q 320 290 180 0 M 180 750 V 0", (430, 440), (430, -140)),
            "fina": (750, "M 0 0 H 750 M 520 0 AH 640 120 AV 490 290 Q 320 290 180 0 M 180 750 V 0", (430, 440), (430, -140))},
    "ain": {"": (520, "M 420 440 Q 340 500 250 490 AH 110 360 AV 260 230 H 400 M 260 230 AH 40 0 AV 290 -210 Q 430 -210 520 -150", (270, 640), (270, 20)),
            "fina": (640, "M 640 0 H 440 Q 170 200 200 260 Q 330 330 460 260 Q 480 190 320 40 Q 40 -20 40 -90 AV 290 -230 Q 430 -230 510 -180", (330, 440), (300, -90)),
            "init": (470, "M 420 380 Q 340 430 250 420 AH 110 260 Q 110 90 320 0 M 0 0 H 470", (260, 570), (260, -140)),
            "medi": (520, "M 0 0 H 520 M 260 0 Q 70 230 110 280 Q 260 340 410 280 Q 450 230 260 0", (260, 460), (260, -140))},
    "feh": {"": (830, "M 0 240 V 130 AV 130 0 H 710 AH 830 120 V 270 O 710 270 120 105", (710, 520), (420, -140)),
            "fina": (940, "M 0 240 V 130 AV 130 0 H 940 O 710 130 120 130", (710, 410), (420, -140)),
            "init": (340, "M 0 0 H 220 AH 340 120 V 270 O 220 270 120 105", (220, 520), (220, -140)),
            "medi": (460, "M 0 0 H 460 O 230 130 120 130", (230, 410), (230, -140))},
    "qaf": {"": (560, "O 440 230 120 110 M 560 230 V 0 AV 300 -210 AH 40 0 V 130", (440, 490), (300, 0)),
            "fina": (690, "O 440 130 120 130 M 560 130 V 0 AV 300 -210 AH 40 0 V 130 M 440 0 H 690", (440, 410), (300, 0))},
    "kaf": {"": (640, "M 0 240 V 130 AV 130 0 H 510 AH 640 130 V 750 M 440 440 Q 300 470 300 390 Q 310 340 380 330 Q 440 300 390 240 Q 340 210 260 230", (300, 600), (320, -140)),
            "fina": (760, "M 0 240 V 130 AV 130 0 H 760 M 640 0 V 750 M 440 440 Q 300 470 300 390 Q 310 340 380 330 Q 440 300 390 240 Q 340 210 260 230", (300, 600), (320, -140)),
            "init": (520, "M 0 0 H 300 AH 430 120 Q 430 220 320 290 L 130 420 L 520 660", (250, 800), (250, -140)),
            "medi": (560, "M 0 0 H 560 M 300 0 AH 430 120 Q 430 220 320 290 L 130 420 L 520 660", (250, 800), (250, -140))},
    "keheh": {"": (860, "M 0 240 V 130 AV 130 0 H 630 AH 760 120 Q 760 220 650 290 L 460 420 L 850 660", (600, 800), (400, -140)),
              "fina": (890, "M 0 240 V 130 AV 130 0 H 890 M 630 0 AH 760 120 Q 760 220 650 290 L 460 420 L 850 660", (600, 800), (400, -140))},
    "lam": {"": (470, "M 470 750 V 0 AV 255 -210 AH 40 0 V 140", (255, 300), (250, 0)),
            "fina": (590, "M 470 750 V 0 AV 255 -210 AH 40 0 V 140 M 470 0 H 590", (255, 300), (250, 0)),
            "init": (190, "M 0 0 H 70 AH 190 120 V 750", (100, 850), (100, -140)),
            "medi": (300, "M 0 0 H 300 M 160 0 V 750", (160, 850), (160, -140))},
    "meem": {"": (420, "O 290 130 130 130 M 290 0 H 150 AH 30 -120 V -240", (290, 400), (290, -140)),
             "fina": (500, "O 290 130 120 130 M 500 0 H 150 AH 30 -120 V -240", (290, 400), (290, -140)),
             "init": (370, "O 240 130 130 130 M 240 0 H 0", (240, 400), (240, -140)),
             "medi": (470, "M 0 0 H 470 O 235 0 120 120", (235, 260), (235, -260))},
    "noon": {"": (500, "M 500 270 V 20 AV 270 -210 AH 40 20 V 170", (270, 230), (270, -60)),
             "fina": (620, "M 500 170 V 0 AV 270 -210 AH 40 20 V 170 M 500 0 H 620", (270, 190), (270, -60))},
    "heh": {"": (400, "M 180 470 Q 400 380 400 190 AV 200 0 AH 0 180 Q 0 300 200 420", (200, 600), (200, -140)),
            "fina": (470, "M 470 0 H 340 M 340 370 V 0 M 340 350 Q 40 330 40 150 AV 180 0 H 340", (190, 520), (190, -140)),
            "init": (500, "M 0 0 H 330 AH 500 170 AV 320 370 Q 90 370 90 0 M 105 200 Q 310 230 310 0", (300, 530), (250, -140)),
            "medi": (500, "M 0 0 H 500 M 250 0 Q 90 110 90 220 AV 250 340 AH 410 220 Q 410 110 250 0 M 250 0 Q 120 -50 120 -125 AV 250 -210 AH 380 -125 Q 380 -50 250 0", (250, 500), (250, -300))},
    "waw": {"": (400, "O 270 240 130 130 M 400 240 V 70 Q 390 -190 20 -200", (270, 520), (200, -140)),
            "fina": (510, "O 270 130 130 130 M 400 130 V 50 Q 380 -190 20 -200 M 270 0 H 510", (270, 420), (200, -140))},
    "yeh": {"": (590, "M 590 330 Q 540 430 440 420 Q 320 390 350 280 Q 380 210 480 170 Q 570 120 560 10 Q 540 -190 290 -190 AH 40 10 V 130", (300, 570), (290, -300)),
            "fina": (690, "M 690 0 H 480 Q 370 0 370 -40 Q 370 -80 450 -80 Q 570 -80 560 -130 Q 540 -230 290 -230 Q 40 -230 40 -30 V 110", (300, 200), (290, -330))},
    "alef": {"": (80, "M 40 700 V 0", (40, 830), (40, -140)), "fina": (190, "M 40 700 V 0 H 190", (40, 830), (40, -140))},
}
G["tah"]["init"], G["tah"]["medi"] = G["tah"][""], G["tah"]["fina"]
G["keheh"]["init"], G["keheh"]["medi"] = G["kaf"]["init"], G["kaf"]["medi"]
for k in ("qaf",):
    G[k]["init"], G[k]["medi"] = G["feh"]["init"], G["feh"]["medi"]
for k in ("noon", "yeh"):
    G[k]["init"], G[k]["medi"] = G["beh"]["init"], G["beh"]["medi"]


def reihe(cp, art, oben=0, unten=0, extra=None, nur=None):
    """Alle Lagen eines Buchstabens. oben/unten = Zahl der Punkte; extra(form, ox, oy, ux, uy) -> Striche."""
    for form, (b, t, (ox, oy), (ux, uy)) in G[art].items():
        if nur and form not in nur:
            continue
        s = t
        if oben:
            s += " " + punkte(oben, ox, oy)
        if unten:
            s += " " + punkte(unten, ux, uy, True)
        if extra:
            s += " " + extra(form, ox, oy, ux, uy)
        setz(cp, form, b, s, form in ("init", "medi") or (art == "tah" and form == "medi"), form in ("fina", "medi"))


H_O = lambda f, ox, oy, ux, uy: hamza(ox, oy + 20, 0.85)
H_U = lambda f, ox, oy, ux, uy: hamza(ux, uy - 10, 0.8)
MADDA = lambda f, ox, oy, ux, uy: "S 0.8 M %g %g Q %g %g %g %g Q %g %g %g %g S 1" % (ox - 130, oy - 30, ox - 70, oy + 60, ox, oy, ox + 70, oy - 60, ox + 130, oy + 30)
reihe(0x627, "alef"); reihe(0x623, "alef", extra=H_O); reihe(0x625, "alef", extra=H_U); reihe(0x622, "alef", extra=MADDA)
reihe(0x671, "alef", extra=lambda f, ox, oy, ux, uy: "S 0.6 M %g %g Q %g %g %g %g Q %g %g %g %g S 1" % (ox - 60, oy - 20, ox + 10, oy + 100, ox + 40, oy, ox + 60, oy - 40, ox + 110, oy))
reihe(0x628, "beh", unten=1); reihe(0x62A, "beh", 2); reihe(0x62B, "beh", 3); reihe(0x67E, "beh", unten=3)
reihe(0x62D, "hah"); reihe(0x62E, "hah", 1); reihe(0x62C, "hah", unten=1); reihe(0x686, "hah", unten=3)
reihe(0x62F, "dal"); reihe(0x630, "dal", 1); reihe(0x631, "reh"); reihe(0x632, "reh", 1); reihe(0x698, "reh", 3)
reihe(0x633, "seen"); reihe(0x634, "seen", 3); reihe(0x635, "sad"); reihe(0x636, "sad", 1); reihe(0x637, "tah"); reihe(0x638, "tah", 1)
reihe(0x639, "ain"); reihe(0x63A, "ain", 1); reihe(0x641, "feh", 1); reihe(0x642, "qaf", 2); reihe(0x6A4, "feh", 3)
reihe(0x643, "kaf"); reihe(0x6A9, "keheh")
reihe(0x6AF, "keheh", extra=lambda f, ox, oy, ux, uy: "M %g %g L %g %g" % (ox - 100, 580, ox + 230, 790))
reihe(0x644, "lam"); reihe(0x645, "meem"); reihe(0x646, "noon", 1); reihe(0x6BA, "noon")
reihe(0x647, "heh"); reihe(0x6C1, "heh"); reihe(0x629, "heh", 2, nur=("", "fina")); reihe(0x648, "waw"); reihe(0x624, "waw", extra=H_O)
reihe(0x6BE, "heh")
Z["U+06BE"] = Z["uni06BE.init"][:2] + (dict(spitz=False),)
reihe(0x649, "yeh"); reihe(0x6CC, "yeh"); reihe(0x64A, "yeh"); reihe(0x626, "yeh", extra=H_O)
for cp in (0x6CC, 0x64A):
    for f in ("init", "medi"):
        b, t, o_, (ux, uy) = G["beh"][f]
        setz(cp, f, b, t + " " + punkte(2, ux, uy), True, f == "medi")
for f in ("", "fina"):
    b, t, o_, (ux, uy) = G["yeh"][f]
    setz(0x64A, f, b, t + " " + "S 1 P %g %g 0.8 P %g %g 0.8" % (ux - 60, -285 if f == "" else -300, ux + 60, -285 if f == "" else -300), False, f == "fina")
    setz(0x6D2, f, 820 if f == "" else 900, "M 480 330 Q 420 420 320 400 Q 210 360 260 240 Q 300 180 370 120 Q 400 0 240 0 H 60 AH 0 -70 Q 0 -140 80 -140 H 800" if f == "" else
         "M 900 0 H 200 Q 60 0 60 -70 Q 60 -140 160 -140 H 860", False, f == "fina")
Z["U+0621"] = (330, "M 280 350 Q 210 400 140 380 Q 50 340 90 250 Q 130 200 260 220 M 20 110 L 320 230", dict(spitz=False, tol=14))
# Lam-Alef
LA = "M 480 750 V 140 AV 340 0 H 180 M 0 700 L 330 0"
for f in ("", "fina"):
    b, t = (480, LA) if f == "" else (600, LA + " M 340 0 H 600")
    s = "lamalef" if f == "" else "lamalef.fina"
    for zus, ex in (("", ""), ("madda", MADDA(0, 30, 830, 0, 0)), ("hamza", hamza(20, 850, 0.8)), ("hamzaunten", hamza(200, -150, 0.8))):
        Z["lamalef" + zus + ("" if f == "" else ".fina")] = (b, (t + " " + ex).strip(), dict(spitz=False, **({"rsb": V} if f else {})))
Z["U+0640"] = (300, "M 0 0 H 300", dict(lsb=V, rsb=V))
Z["U+060C"] = (140, "M 110 170 Q 0 130 20 0", dict(lsb=60, rsb=60))
Z["U+061B"] = (140, "P 70 60 M 110 370 Q 0 330 20 200", dict(lsb=60, rsb=60))
Z["U+061F"] = (400, "M 380 540 AV 190 700 AH 0 530 Q 0 440 100 380 Q 200 320 200 200 P 200 55", {})
Z["U+066A"] = (520, "M 440 700 L 80 0 P 90 560 P 430 140", {})
Z["U+066D"] = (360, "M 180 420 V 140 M 58 350 L 302 210 M 302 350 L 58 210", dict(spitz=False))
Z["U+066B"] = (140, "M 110 130 Q 100 -20 0 -90", {})
Z["U+066C"] = (120, "M 100 700 L 20 540", {})
ZIFF = {
    0: (130, "P 65 300 1.3"), 1: (80, "M 0 700 Q 80 480 80 0"), 2: (320, "M 0 700 Q 100 480 100 0 M 60 540 Q 300 440 320 700"),
    3: (460, "M 0 700 Q 100 480 100 0 M 60 540 Q 220 420 235 660 M 230 580 Q 420 440 460 700"),
    4: (350, "M 330 700 Q 60 640 80 520 Q 110 440 290 420 M 290 420 Q 20 380 20 200 AV 190 0 Q 270 0 350 40"),
    5: (440, "M 220 640 Q 0 460 0 220 AV 220 0 AH 440 220 Q 440 460 220 640"), 6: (380, "M 0 690 Q 160 610 380 690 Q 380 300 340 0"),
    7: (460, "M 0 700 L 230 0 M 230 0 L 460 700"), 8: (460, "M 0 0 L 230 700 M 230 700 L 460 0"),
    9: (350, "O 175 540 160 160 M 335 540 Q 340 260 350 0")}
for i, (b, t) in ZIFF.items():
    Z["U+%04X" % (0x660 + i)] = (b, t, {})
    if i not in (4, 5, 6):
        Z["U+%04X" % (0x6F0 + i)] = (b, t, {})
Z["U+06F4"] = (440, "M 0 700 Q 100 480 100 0 M 420 680 Q 220 720 230 560 Q 240 440 440 450 M 70 440 Q 160 420 250 480", dict(tol=14))
Z["U+06F5"] = (480, "M 240 680 Q 0 420 0 190 AV 130 0 Q 240 0 240 170 Q 240 0 350 0 AH 480 190 Q 480 420 240 680", dict(spitz=False))
Z["U+06F6"] = (400, "M 380 670 Q 90 740 90 530 Q 110 400 390 430 M 250 420 Q 90 260 60 0", dict(tol=14))
m = lambda t, o=True: (0, t, dict(marke=True, anker={"_top": (0, 560)} if o else {"_bottom": (0, 0)}))
Z["U+064E"] = m("M -110 640 L 110 720"); Z["U+064B"] = m("M -110 630 L 110 700 M -110 740 L 110 810")
Z["U+0650"] = m("M -110 -150 L 110 -70", False); Z["U+064D"] = m("M -110 -130 L 110 -60 M -110 -240 L 110 -170", False)
Z["U+064F"] = m("M -90 610 Q 70 640 90 750 AV 20 810 AH -40 750 Q -30 690 90 710"); Z["U+064C"] = m("M -120 610 Q 40 640 60 750 AV -10 810 AH -70 750 Q -60 690 60 710 M 60 710 Q 130 690 150 780")
Z["U+0651"] = m("M -110 760 V 700 AV -55 640 AH 0 700 V 740 M 0 700 AV 55 640 AH 110 700 V 790"); Z["U+0652"] = m("O 0 710 60 60")
Z["U+0670"] = m("M 0 620 V 820"); Z["U+0653"] = m(MADDA(0, 0, 700, 0, 0).replace("S 0.8 ", "").replace(" S 1", ""))
Z["U+0654"] = m(hamza(0, 700, 0.9).replace("S 0.75 ", "").replace(" S 1", "")); Z["U+0655"] = m(hamza(0, -130, 0.8).replace("S 0.75 ", "").replace(" S 1", ""), False)

# --- Erweiterungen: Urdu, Paschtu, Sindhi, Kurdisch, Uigurisch, Kaschmiri, Panjabi, Belutschisch
KTAH = lambda x, y: "S 0.7 M %g %g H %g Q %g %g %g %g Q %g %g %g %g M %g %g V %g S 1" % (x - 95, y - 60, x + 50, x + 110, y - 50, x + 95, y + 10, x + 40, y + 60, x - 30, y - 60, x - 40, y - 60, y + 150)
KV = lambda x, y: "S 0.75 M %g %g L %g %g L %g %g S 1" % (x - 75, y + 65, x, y - 55, x + 75, y + 65)
KVU = lambda x, y: "S 0.75 M %g %g L %g %g L %g %g S 1" % (x - 75, y - 55, x, y + 65, x + 75, y - 55)
KR_ = lambda x, y, r=58: "S 0.7 O %g %g %g %g S 1" % (x, y, r, r)
SENK = lambda x, y: "P %g %g 0.9 P %g %g 0.9" % (x, y + 58, x, y - 58)
VIER = lambda x, y: "P %g %g 0.9 P %g %g 0.9 P %g %g 0.9 P %g %g 0.9" % (x - 62, y + 58, x + 62, y + 58, x - 62, y - 58, x + 62, y - 58)
DREIU = lambda x, y: "P %g %g 0.9 P %g %g 0.9 P %g %g 0.9" % (x - 66, y + 58, x + 66, y + 58, x, y - 50)
ob = lambda f, dy=30: (lambda form, ox, oy, ux, uy: f(ox, oy + dy))
un = lambda f, dy=-30: (lambda form, ox, oy, ux, uy: f(ux, uy + dy))
beide = lambda *g: (lambda *a: " ".join(q(*a) for q in g))
E1 = lambda n, u=False, dy=0: (lambda form, ox, oy, ux, uy: punkte(n, ux if u else ox, (uy if u else oy) + dy, u))
for cp, art, ex in (
        (0x679, "beh", ob(KTAH, 50)), (0x67A, "beh", ob(SENK, 40)), (0x67B, "beh", un(SENK)), (0x67C, "beh", beide(E1(2), un(KR_, 0))), (0x67D, "beh", ob(DREIU, 40)), (0x67F, "beh", ob(VIER, 40)), (0x680, "beh", un(VIER)),
        (0x681, "hah", H_O), (0x683, "hah", E1(2, True)), (0x684, "hah", un(SENK, -10)), (0x685, "hah", E1(3)), (0x687, "hah", un(VIER, -10)),
        (0x688, "dal", ob(KTAH, 40)), (0x689, "dal", un(KR_, 0)), (0x68A, "dal", E1(1, True)), (0x68C, "dal", E1(2)), (0x68D, "dal", E1(2, True)), (0x68F, "dal", ob(DREIU, 30)),
        (0x691, "reh", ob(KTAH, 50)), (0x693, "reh", lambda f, ox, oy, ux, uy: KR_(ox - 130, 60)), (0x695, "reh", lambda f, ox, oy, ux, uy: KV(ox + 60, -140)), (0x696, "reh", lambda f, ox, oy, ux, uy: punkte(1, ox, oy) + " " + punkte(1, ox + 70, -130)), (0x699, "reh", ob(VIER, 40)),
        (0x69A, "seen", beide(E1(1), E1(1, True))), (0x6A0, "ain", E1(3)), (0x6A2, "feh", E1(1, True)), (0x6A6, "feh", ob(VIER, 40)), (0x6AD, "kaf", E1(3)),
        (0x6B5, "lam", lambda f, ox, oy, ux, uy: KV(ox + (0 if f in ("", "fina") else 130), 560)), (0x6BB, "noon", ob(KTAH, 60)), (0x6BD, "noon", E1(3)),
        (0x6C4, "waw", lambda f, ox, oy, ux, uy: KR_(ux + 130, -120, 50)), (0x6C6, "waw", ob(KV)), (0x6C7, "waw", lambda f, ox, oy, ux, uy: "S 0.75 M %g %g Q %g %g %g %g AV %g %g AH %g %g Q %g %g %g %g S 1" % (ox - 90, oy - 40, ox + 60, oy, ox + 80, oy + 100, ox + 20, oy + 160, ox - 40, oy + 100, ox - 20, oy + 50, ox + 80, oy + 70)),
        (0x6C8, "waw", lambda f, ox, oy, ux, uy: "M %g %g V %g" % (ox, oy, oy + 200)), (0x6C9, "waw", ob(KVU)), (0x6CA, "waw", E1(2)), (0x6CB, "waw", E1(3)), (0x6CF, "waw", E1(1)),
        (0x759, "dal", beide(ob(KTAH, 40), E1(2, True, -20))), (0x75C, "seen", ob(VIER, 40)), (0x762, "keheh", lambda f, ox, oy, ux, uy: punkte(1, ox - 60, oy - 60)), (0x768, "noon", beide(ob(KTAH, 60), lambda f, ox, oy, ux, uy: "")), (0x772, "hah", ob(KTAH, 50)),
        (0x672, "alef", H_O), (0x6C3, "heh", E1(2)), (0x6D5, "heh", None), (0x6AB, "keheh", lambda f, ox, oy, ux, uy: KR_(ox - 120, 520)), (0x6B3, "keheh", lambda f, ox, oy, ux, uy: "M %g %g L %g %g " % (ox - 100, 580, ox + 230, 790) + SENK(ux, uy - 30)), (0x6B1, "keheh", lambda f, ox, oy, ux, uy: "M %g %g L %g %g " % (ox - 100, 580, ox + 230, 790) + punkte(2, ox - 110, 800)),
        (0x6BC, "noon", lambda f, ox, oy, ux, uy: punkte(1, ox, oy) + " " + KR_(ux, uy - (170 if f in ("", "fina") else 0)))):
    nur = ("", "fina") if art in ("dal", "reh", "waw", "alef") or cp in (0x6C3, 0x6D5) else None
    reihe(cp, art, extra=ex, nur=nur)
for cp, ex, zahn in ((0x620, lambda x, y: KR_(x, y), lambda x: KR_(x, -140)), (0x6CE, lambda x, y: "", None), (0x6D0, lambda x, y: "P %g %g 0.8 P %g %g 0.8" % (x, y + 40, x, y - 55), lambda x: SENK(x, -165)), (0x63D, None, None), (0x6CD, None, None)):
    for f in ("", "fina", "init", "medi"):
        zahnform = f in ("init", "medi")
        b, t, (ox, oy), (ux, uy) = G["beh" if zahnform else "yeh"][f]
        if cp in (0x6CE, 0x63D):
            t += " " + (KV if cp == 0x6CE else KVU)(ox, oy + 20)
        elif cp == 0x6CD:
            if zahnform:
                continue
            t += " M 40 %d Q 40 -330 160 -330" % (10 if f == "" else -30)
        else:
            t += " " + (zahn(ux) if zahnform else ex(ux, -275))
        if cp == 0x6CE and zahnform:
            t += " " + punkte(2, ux, uy)
        setz(cp, f, b, t, zahnform, f in ("fina", "medi"))
SW_ = "M 0 240 V 130 AV 130 0 H 700 Q 860 0 840 110 Q 800 200 560 230 L 1000 480"
for f, zus in (("", ""), ("fina", " M 700 0 H 1010")):
    setz(0x6AA, f, 1010, SW_ + zus, False, f == "fina")
for f in ("init", "medi"):
    b, t, _o, _u = G["kaf"][f]
    setz(0x6AA, f, b, t, True, f == "medi")
Z["U+0676"] = (560, G["waw"][""][1] + " " + hamza(490, 560, 0.8), dict(spitz=False)); Z["U+0675"] = (240, "M 40 700 V 0 " + hamza(170, 620, 0.8), dict(spitz=False)); Z["U+0678"] = (690, G["yeh"][""][1] + " " + hamza(630, 560, 0.8), dict(spitz=False))
Z["U+0674"] = (150, hamza(75, 560, 0.85), dict(spitz=False))
Z["U+0659"] = m("M -110 690 H 110"); Z["U+065A"] = m("M -75 760 L 0 640 L 75 760"); Z["U+065B"] = m("M -75 640 L 0 760 L 75 640"); Z["U+0656"] = m("M 0 -60 V -200", False); Z["U+0657"] = m("M 90 760 Q -70 740 -90 640 AV -20 580 AH 40 640 Q 30 700 -90 680"); Z["U+0658"] = m("M -90 720 AV 0 640 AH 90 720 P 0 740 0.7")
Z["U+06E1"] = m("M 80 760 Q -70 760 -70 700 Q -70 640 80 640"); Z["U+0610"] = m("O -110 660 40 40 M -70 660 H 130 V 780 M 30 660 V 740"); Z["U+0615"] = m("M -95 640 H 50 Q 110 650 95 710 Q 40 760 -30 640 M -40 640 V 820")
Z["U+06D4"] = (170, "M 0 0 H 170", {}); Z["U+0609"] = (760, "M 440 700 L 80 0 P 90 560 P 430 140 P 640 140", {}); Z["U+060A"] = (940, "M 440 700 L 80 0 P 90 560 P 430 140 P 640 140 P 850 140", {}); Z["U+0606"] = (560, "M 560 620 H 440 L 290 0 L 190 780 H 0", dict(spitz=False)); Z["U+060D"] = (300, "M 280 520 L 20 -120", {}); Z["U+060E"] = (620, "M 600 520 L 30 -60 Q -20 -150 120 -140 H 420", dict(spitz=False)); Z["U+060F"] = (640, "M 0 160 Q 140 260 240 120 Q 330 10 420 130 Q 520 250 640 160 M 240 120 L 180 -120", dict(spitz=False)); Z["U+061E"] = (300, "P 150 420 P 60 220 P 240 220", {}); Z["U+0600"] = (900, "M 0 0 H 900 M 700 0 V 260 M 560 0 V 200", {})
Z["U+FD3E"] = (380, "M 20 780 Q 330 640 330 310 Q 330 -20 20 -160 M 20 780 Q 200 560 120 310 Q 200 60 20 -160", dict(fix=True, spitz=False)); Z["U+FD3F"] = (380, "M 360 780 Q 50 640 50 310 Q 50 -20 360 -160 M 360 780 Q 180 560 260 310 Q 180 60 360 -160", dict(fix=True, spitz=False))
