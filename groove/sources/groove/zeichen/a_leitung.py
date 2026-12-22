# Author: Moritz
# Korrekturen der Leitung: Zeichen, die in der Abnahme durchgefallen sind. Diese Datei wird zuerst
# gelesen und hat Vorrang vor den Zeichendateien der Agents.
SCHRIFT = dict(name="Leitung")
Z = {}


def z(zeichen, breite, text, **o):
    Z["U+%04X" % ord(zeichen)] = (breite, text, o)


def bauch(x, W, h):
    """Bauch von Ь: Balken auf Höhe h, rund nach rechts, zurück zur Grundlinie."""
    r = h / 2
    return "M %g %g H %g AH %g %g AV %g 0 H %g" % (x, h, W - r * 1.05, W, r, W - r * 1.05, x)


def paar(gr, kl, f):
    f(gr, 700.0, 1.0)
    f(kl, 520.0, 0.82)


def weich(c, H, b):
    W = 560 * b
    z(c, W, "M 0 %g V 0 " % H + bauch(0, W, H * 0.57))
paar("Ь", "ь", weich)


def hart(c, H, b):
    W, x = 700 * b, 165 * b
    z(c, W, "M 0 %g H %g V 0 " % (H, x) + bauch(x, W, H * 0.57))
paar("Ъ", "ъ", hart)


def jery(c, H, b):
    W, w = 790 * b, 530 * b
    z(c, W, "M 0 %g V 0 " % H + bauch(0, w, H * 0.57) + " M %g 0 V %g" % (W, H))
paar("Ы", "ы", jery)


def jat(c, H, b):
    W, x = 690 * b, 150 * b
    z(c, W, "M %g %g V 0 M 0 %g H %g " % (x, H if H > 600 else 700, H * 0.80, 430 * b) + bauch(x, W, H * 0.53))
paar("Ѣ", "ѣ", jat)


def lje(c, H, b):
    W, x = 960 * b, 520 * b
    z(c, W, "M 0 0 Q %g 0 %g %g L %g %g H %g V 0 " % (95 * b, 120 * b, 0.25 * H, 165 * b, H, x) + bauch(x, W, H * 0.57))
paar("Љ", "љ", lje)


def nje(c, H, b):
    W, x = 980 * b, 540 * b
    z(c, W, "M 0 0 V %g M 0 %g H %g M %g %g V 0 " % (H, H * 0.57, x, x, H) + bauch(x, W, H * 0.57))
paar("Њ", "њ", nje)


def ja(c, H, b):
    W = 560 * b
    h, r = H * 0.56, H * 0.22
    z(c, W, "M %g 0 V %g H %g AH 0 %g AV %g %g H %g M %g %g L 0 0" % (W, H, r * 1.1, H - r, r * 1.1, h, W, W * 0.56, h))
paar("Я", "я", ja)


def e(c, H, b):
    W = 650 * b
    m = 0.47 * W
    z(c, W, "M 0 %g Q %g %g %g %g AH %g %g AV %g 0 Q %g 0 0 %g M %g %g H %g" %
      (H * 0.80, 0.10 * W, H, m, H, W, H / 2, m, 0.10 * W, H * 0.20, W * 0.32, H / 2, W))
    d = "Є" if c == "Э" else "є"
    f = lambda x: W - x
    z(d, W, "M %g %g Q %g %g %g %g AH 0 %g AV %g 0 Q %g 0 %g %g M %g %g H 0" %
      (W, H * 0.80, f(0.10 * W), H, f(m), H, H / 2, f(m), f(0.10 * W), W, H * 0.20, f(W * 0.32), H / 2))
paar("Э", "э", e)
z("Ђ", 740, "M 0 700 H 520 M 190 700 V 0 M 190 270 AV 460 430 AH 740 190 V 30 AV 560 -170 H 480")
z("Ћ", 740, "M 0 700 H 520 M 190 700 V 0 M 190 270 AV 460 430 AH 740 190 V 0")
z("ђ", 560, "M 60 750 V 0 M -50 630 H 300 M 60 312 AV 310 520 AH 560 280 V -40 AV 410 -210 H 350")
z("ћ", 560, "M 60 750 V 0 M -50 630 H 300 M 60 312 AV 310 520 AH 560 280 V 0")


def de(c, H, b):
    W = 700 * b
    z(c, W, "M 0 -150 V 0 H %g V -150 M %g 0 Q %g %g %g %g H %g V 0" % (W, 85 * b, 170 * b, H * 0.25, 185 * b, H, W - 85 * b))
paar("Д", "д", de)


def el(c, H, b):
    W = 640 * b
    z(c, W, "M 0 0 Q %g 0 %g %g L %g %g H %g V 0" % (105 * b, 130 * b, 0.25 * H, 175 * b, H, W))
paar("Л", "л", el)


def se(c, H, b, zusatz=""):
    W = 520 * b
    z(c, W, "M 0 %g Q %g %g %g %g AH %g %g AV %g %g H %g M %g %g AH %g %g AV %g 0 Q %g 0 0 %g" %
      (H * .85, W * .12, H, W * .48, H, W * .95, H * .765, W * .52, H * .53, W * .3, W * .52, H * .53, W, H * .26, W * .48, W * .12, H * .17) + zusatz % ())
for g_, k_ in (("З", "з"),):
    paar(g_, k_, se)
paar("Ҙ", "ҙ", lambda c, H, b: se(c, H, b, " M %g 0 V -150" % (250 * b)))


def schwa(c, H, b):
    W = 680 * b
    z(c, W, "M %g %g H 0 AV %g 0 AH %g %g AV %g %g Q %g %g %g %g" %
      (W, H / 2, W / 2, W, H / 2, W * .48, H, W * .16, H, W * .05, H * .82))
paar("Ә", "ә", schwa)


def zhe(c, H, b, zusatz=""):
    W = 900 * b
    m = W / 2
    z(c, W, "M %g 0 V %g M 0 %g L %g %g L 0 0 M %g %g L %g %g L %g 0" % (m, H, H, m, H / 2, W, H, m, H / 2, W) + zusatz, spitz=False)
paar("Җ", "җ", lambda c, H, b: zhe(c, H, b, " M %g 0 V -150" % (900 * b)))
paar("Ҷ", "ҷ", lambda c, H, b: z(c, 560 * b, "M 0 %g V %g AV %g %g H %g M %g %g V 0 V -150" % (H, .62 * H, 210 * b, .40 * H, 560 * b, 560 * b, H)))
paar("Ҹ", "ҹ", lambda c, H, b: z(c, 560 * b, "M 0 %g V %g AV %g %g H %g M %g %g V 0 M %g %g V %g" % (H, .62 * H, 210 * b, .40 * H, 560 * b, 560 * b, H, 290 * b, .62 * H, .18 * H)))
paar("Ҕ", "ҕ", lambda c, H, b: z(c, 560 * b, "M %g %g H 0 V 0 M 0 %g H %g AH %g %g AV %g -120" % (470 * b, H, .55 * H, 300 * b, 560 * b, .18 * H, 330 * b)))
paar("Ҡ", "ҡ", lambda c, H, b: z(c, 740 * b, "M 0 %g H %g V 0 M %g %g L %g %g L %g 0" % (H, 150 * b, 710 * b, H, 150 * b, .45 * H, 740 * b), spitz=False))
paar("Ӡ", "ӡ", lambda c, H, b: z(c, 520 * b, "M 20 %g H %g L %g %g AH %g %g AV %g 0 Q %g 0 0 %g" % (H, 480 * b, 230 * b, .58 * H, 520 * b, .28 * H, 250 * b, 60 * b, .17 * H)))
paar("Ҽ", "ҽ", lambda c, H, b: z(c, 790 * b, "M 0 %g Q 0 %g %g %g H %g AV %g %g AH %g %g AV %g 0 Q %g 0 %g %g" %
     (.70 * H, .5 * H, 150 * b, .5 * H, 790 * b, 470 * b, H, 150 * b, .5 * H, 480 * b, 690 * b, 760 * b, .18 * H)))

# --- Griechisch
z("Ψ", 740, "M 370 0 V 700 M 0 700 V 480 AV 370 210 AH 740 480 V 700")
z("ψ", 640, "M 320 -210 V 700 M 0 520 V 260 AV 320 0 AH 640 260 V 520")
z("γ", 490, "M 0 520 L 245 40 L 490 520 M 245 40 V -210", spitz=False)
z("ζ", 430, "M 30 750 H 400 Q 0 500 0 230 AV 210 0 H 270 AH 380 -90 AV 270 -190 H 230")
z("ξ", 440, "M 30 750 H 390 M 390 750 H 230 AH 60 590 AV 230 420 H 340 M 230 420 AH 0 200 AV 220 0 H 280 AH 390 -90 AV 280 -190 H 240")
z("λ", 500, "M 30 750 H 60 Q 140 750 180 630 L 500 0 M 262 440 L 0 0", tol=14)
z("ω", 720, "M 130 520 Q 0 430 0 240 AV 175 0 AH 360 200 V 330 M 360 200 AV 545 0 AH 720 240 Q 720 430 590 520")
z("ϖ", 760, "M 0 520 H 760 M 150 520 Q 20 430 20 240 AV 195 0 AH 380 200 V 330 M 380 200 AV 565 0 AH 740 240 Q 740 430 610 520")
z("ν", 470, "M 0 520 L 225 0 M 225 0 Q 470 280 440 520", spitz=False)
z("β", 510, "M 0 -210 V 520 AV 230 750 AH 440 575 AV 250 410 H 170 M 250 410 AH 510 200 AV 260 0 Q 90 0 0 110")
z("δ", 540, "M 440 700 Q 370 750 260 750 AH 100 650 Q 100 590 250 510 M 250 510 Q 540 430 540 240 AV 270 0 AH 0 240 AV 250 500", tol=14)
z("ς", 450, "M 440 420 Q 370 520 250 520 AH 0 270 Q 0 60 220 10 Q 380 -20 380 -110 AV 270 -200 H 220")
z("ϵ", 450, "M 440 440 Q 370 520 250 520 AH 0 260 AV 250 0 Q 370 0 440 80 M 0 260 H 360")
z("ϐ", 490, "M 0 250 Q 0 750 260 750 AH 420 600 AV 250 440 H 170 M 250 440 AH 490 220 AV 245 0 AH 0 250")
z("ϑ", 560, "M 0 420 H 40 AV 270 330 H 560 M 150 330 V 210 AV 330 0 AH 500 330 V 560 AV 350 750 AH 210 600 Q 210 450 420 330")
z("Ϛ", 560, "M 540 600 Q 460 700 320 700 AH 0 370 Q 0 110 270 40 Q 470 0 470 -80 AV 350 -180 H 300")
z("ϛ", 450, "M 450 520 H 250 AH 0 270 Q 0 60 220 10 Q 380 -20 380 -110 AV 270 -200 H 220")
z("Ϝ", 500, "M 500 700 H 0 V 0 M 0 360 H 420")
z("ϝ", 400, "M 400 520 H 0 V -210 M 0 230 H 330")
z("Ϡ", 640, "M 0 560 Q 60 700 230 700 Q 480 700 640 0 M 130 380 L 370 610 M 260 200 L 480 470", tol=14)
z("ϡ", 520, "M 0 420 Q 50 520 190 520 Q 400 520 520 -120 M 110 250 L 300 460 M 210 80 L 390 330", tol=14)
z("ϰ", 520, "M 0 520 Q 120 520 180 380 L 330 130 Q 390 0 520 0 M 500 520 L 20 0")
z("Ξ", 560, "M 0 700 H 560 M 50 350 H 510 M 0 0 H 560")
z("Ю", 900, "M 0 0 V 700 M 0 350 H 270 O 585 350 315 350")
z("ю", 740, "M 0 0 V 520 M 0 260 H 220 O 480 260 260 260")
z("Ф", 800, "O 400 350 400 250 M 400 700 V 0")
z("ф", 720, "O 360 260 360 260 M 360 750 V -210")
z("Ғ", 520, "M 520 700 H 80 V 0 M 0 350 H 360")
z("ғ", 430, "M 430 520 H 70 V 0 M 0 260 H 300")
