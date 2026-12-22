# Author: Moritz
# Äthiopisch (Ge'ez-Schrift), gezeichnet nur nach der Wortbeschreibung in nachweis/spezifikation/afrika.md.
# Jede Reihe ist ein Körper mit Beinen; die sieben Ordnungen verlängern Beine oder setzen Arm, Fuß, Ring an.
from .georgisch import strecke
SCHRIFT = dict(name="Äthiopisch", anker=700, oben=(700,), unten=(0,), staerke=0.88, grenze=56)
Z = {}
KURZ = 290
g = lambda *a: " ".join("%g" % x for x in a)


def arm(x, y=340, l=140):
    return "M %s H %g V %g " % (g(x, y), x + l, y - 105)


def ring(x, y, r=70):
    return "O %s " % g(x, y, r, r)


def bein(x, y0, art, x0=None, kurz=KURZ):
    """Bein von (x0, y0) nach unten zu x. art: 0 kurz, 1 lang, r Fuß rechts, l Fuß links, o Fußring, w wa-Balken, W Balken mit Ring."""
    x0 = x if x0 is None else x0
    t = lambda y: x0 + (x - x0) * (y0 - y) / float(y0) if x0 != x else x
    if art == 0:
        return "M %s L %s " % (g(x0, y0), g(t(kurz), kurz))
    if art == 1:
        return "M %s L %s " % (g(x0, y0), g(x, 0))
    if art == "r":
        return "M %s L %s H %g V 0 " % (g(x0, y0), g(t(105), 105), t(105) + 145)
    if art == "l":
        return "M %s L %s H %g V 0 " % (g(x0, y0), g(t(105), 105), t(105) - 145)
    if art == "o":
        return "M %s L %s " % (g(x0, y0), g(t(72), 72)) + ring(t(72) + 72, 72, 72)
    if art in ("w", "W"):
        e = "H %g V 0 " % (x + 125) if art == "w" else "H %g " % (x + 60) + ring(x + 125, 75, 65)
        return "M %s L %s M %g 0 V 75 %s" % (g(x0, y0), g(t(75), 75), x - 125, e)
    raise ValueError(art)


REGEL = {0: (1, 1), 1: (1, 1), 2: (1, "r"), 3: (0, 1), 4: (1, "o"), 5: (1, 1), 6: (1, 0), 7: (0, "w")}
DACH = lambda x, T: "M %s V 700 H %g V 625 M %s V %g " % (g(x - 170, 625), x + 170, g(x, 700), T)
FLACH = 510.0 / 700.0                                     # mit Dach wird der Körper auf diese Höhe gestaucht


def bogen(B, T):
    return lambda l, r: "M %s AV %s AH %s " % (g(0, T - 200), g(B / 2, T), g(B, T - 200)) + bein(0, T - 200, l) + bein(B, T - 200, r)


def be(o, T):
    l, r = REGEL[o]
    s = bogen(430, T)(l, r)
    if o == 1: s += arm(430)
    if o == 5: s += "M 0 400 H -130 V 300 "
    return 430, s, 215


def se(o, T):
    l, r = REGEL[o]
    s = bogen(430, T - 120)(l, r) + ("M 215 %g V %g " % (T, T - 120) if o != 5 else "M 75 %g V %g H 215 V %g " % (T, T - 70, T - 120))
    if o == 1: s += arm(430)
    return 430, s, 215 if o != 5 else 75


def aa(o, T):
    l, r = REGEL[o]
    y = T - 150
    hals = "M 130 %g V %g H 270 " % (T, y) if o != 5 else "M 20 %g V %g H 140 V %g H 270 " % (T, T - 80, y)
    mx = 270 - 270 * (y - 390) / y
    s = hals + bein(0, y, l, 270) + "M %s Q %s " % (g(mx, 390), g(440, 450, 440, 260)) + (bein(440, 262, r) if r != 0 else "V 210 ")
    if o == 1: s += arm(440, 200)
    return 440, s, 130 if o != 5 else 20


def ke(o, T):
    l, r = REGEL[o]
    y = T - 160
    s = "M 0 %g AV %s AH %s M -50 %g V %g H 85 " % (y - 180, g(215, y), g(430, y - 180), T, y - 45)
    s += (bein(0, y - 180, l) if o != 5 else "M 0 %g V 270 H 110 L 0 0 " % (y - 180)) + bein(430, y - 180, r)
    if o == 1: s += arm(430, 250)
    return 430, s, -50


def ze(o, T, haken=False):
    l, r = REGEL[o]
    s = "M 0 %g V 350 M 430 %g V 350 M 0 350 H 430 " % (T, T)
    s += (bein(0, 350, l) if l else "") + (bein(430, 350, r) if r else "")
    if o == 1: s += arm(430, 200)
    if haken or o == 5: s += "M 0 %g H -120 V %g " % (T, T - 100)
    if haken: s += "M 430 %g H 550 V %g " % (T, T - 100)
    if haken and o == 5: s += "M -120 %g H -200 " % (T - 100)
    return 430, s, 215


def pe(o, T, stiel=True):
    l, r = REGEL[o]
    c = T - (215 if stiel else 120)
    s = "O 215 %g 110 110 " % c + ("M 215 %g V %g " % (T, c + 110) if stiel else "") + bein(0, c - 110, l, 215, 175) + bein(430, c - 110, r, 215, 175)
    if o == 1: s += arm(215 + 215 * (c - 110 - 200) / (c - 110), 200, 210)
    if o == 5: s += "M 325 %g H 450 V %g " % (c, c - 100)
    return 430, s, 215


def ha(o, T):
    if o in (0, 1):
        s = "M 0 %g V 215 AV 215 0 AH 430 215 V %g " % (T, T) + (arm(430) if o else "")
    elif o in (2, 3, 4, 7):
        s = "M 0 %g V 500 AV 215 310 AH 430 500 " % T + bein(430, T, {2: "r", 3: 1, 4: "o", 7: "w"}[o])
    elif o == 5:
        s = "M -100 %g V %g H 0 V 215 AV 215 0 AH 430 215 V %g " % (T, T - 110, T)
    else:
        s = "M 0 %g V 215 AV 215 0 AH 430 215 V %g " % (T, T - 70) + ring(500, T - 70)
    return 430, s, 215


def le(o, T):
    y = T - 110
    l, r = REGEL[o] if o < 6 or o == 7 else (1, 1)
    s = "M 215 %g V %g " % (T, y) + bein(30, y, l, 215) + bein(400, y, r, 215)
    if o == 1: s += arm(325, 250, 210)
    if o == 5: s = "M 215 %g V %g M 215 %g L 57 72 " % (T, y, y) + ring(125, 72, 68) + bein(400, y, 1, 215)
    if o == 6: s += "M 320 270 H 440 " + ring(510, 270)
    return 430, s, 215


def dreibein(o, T, stiel):
    h = T - (110 if stiel else 0)
    a = {0: (1, 1, 1), 1: (1, 1, 1), 2: (1, 1, "r"), 3: (0, 0, 1), 4: (1, 1, "o"), 5: (1, 1, 1), 6: (1, 0, 0), 7: (0, 0, "w")}[o]
    s = "M 0 %g AV 235 %g AH 470 %g " % (h - 200, h, h - 200)
    if not stiel and o == 5:
        s += "M 0 %g V 400 M 470 %g V 400 M 235 %g V 330 H 320 V 0 " % (h - 200, h - 200, h)
    else:
        s += bein(0, h - 200, a[0]) + bein(235, h, a[1]) + bein(470, h - 200, a[2])
    if o == 1: s += arm(470)
    if stiel: s += "M 235 %g V %g " % (T, h) if o != 5 else "M 90 %g V %g H 235 V %g " % (T, T - 60, h)
    return 470, s, 235


def me(o, T):
    if o in (0, 1):
        s = "O 120 350 120 350 O 500 350 120 350 M 120 700 H 500 " + ("M 605 200 H 740 V 90 " if o else "")
    else:
        s = "O 120 510 120 190 O 500 510 120 190 M 120 700 H 500 "
        s += {2: bein(620, 510, "r"), 3: bein(620, 510, 1), 4: bein(620, 510, "o"), 5: "M 120 320 L 40 0 ", 6: "M 240 510 V 0 ", 7: bein(620, 510, "w")}[o]
    return 620, s, 310


def sz(o, T):
    if o in (0, 1):
        s = "M 0 %g V 190 AV 145 0 AH 290 190 V %g M 290 190 AV 435 0 AH 580 190 V %g " % (T, T, T) + (arm(580) if o else "")
    else:
        s = "M 0 %g V 480 AV 145 310 AH 290 480 V %g M 290 480 AV 435 310 AH 580 480 V %g " % (T, T, T)
        s += {2: bein(580, 480, "r"), 3: bein(580, 480, 1), 4: bein(580, 480, "o"), 5: bein(0, 480, 1), 6: bein(290, 480, 1), 7: bein(580, 480, "w")}[o]
    return 580, s, 290


def re(o, T):
    A = "M 260 700 L 70 380 Q 0 250 0 200 AV 110 95 "
    s = {0: A + "H 380 V 0", 1: "M 260 700 L 110 440 Q 60 330 170 300 V 0 M 170 300 H 350 V 195", 2: A + "H 380 V 210",
         3: "M 260 700 L 70 380 Q 0 250 0 180 Q 20 40 130 60 Q 280 100 300 340 H 430 V 0", 4: A + "H 320 O 382 95 62 62",
         5: "M 390 590 Q 380 700 240 700 AH 0 400 Q 0 95 170 95 H 400 V 0", 6: "O 330 630 66 66 M 264 630 Q 0 640 0 380 Q 0 95 170 95 H 400 V 0", 7: "M 260 700 L 90 440 Q 40 300 150 270 H 380 V 190 M 180 270 V 75 M 55 0 V 75 H 305 V 0"}[o]
    return 400, s + " ", 200


def stamm(x, y0, o):
    return bein(x, y0, {0: 1, 1: 1, 2: "r", 3: "l", 4: "o", 5: 1, 6: 1, 7: "w", 8: "W"}[o])


def qe(o, T):
    c, r = T - (265 if o != 6 else 290), (150 if o != 6 else 145)
    s = "O 200 %g 200 %g " % (c, r)
    if o == 5: s += "M 60 %g V %g H 200 V %g " % (T, T - 60, c)
    elif o == 6: s += ring(200, T - 60, 60)
    else: s += "M 200 %g V %g " % (T, c)
    s += stamm(200, T - 120 if o == 6 else c, o)
    if o == 1: s += arm(200, 190)
    return 400, s, 200


def te(o, T):
    y = T - 220
    s = "M 0 %g V %g H 400 V %g " % (y - 100, y, y - 100)
    s += "M 60 %g V %g H 200 V %g " % (T, T - 85, T - 150) if o == 5 else ring(200, T - 70) if o == 6 else ""
    s += stamm(200, T if o not in (5, 6) else (T - 120 if o == 5 else T - 140), o)
    if o == 1: s += arm(200, 200)
    return 400, s, 200 if o != 5 else 60


def ne(o, T, ha_=False):
    ext = "M 150 %g H 10 V %g " % (T - 110, T - 210) if ha_ and o != 6 else ""
    if o in (3, 6, 7) and not ha_:
        kopf = "M 330 %g V %g H 180 AH 40 %g V 370 H 200 " % (T - 100, T, T - 140) if o != 6 else ring(300, T - 58) + "M 242 %g AH 40 %g V 370 H 200 " % (T - 58, T - 200)
        return 340, kopf + stamm(200, 370, {3: 0, 6: 0, 7: 7}[o]), 180
    if ha_ and o == 6:
        return 400, ring(330, T - 58) + "M 272 %g AH 110 %g V 370 H 260 V 0 M 110 %g H -20 V %g " % (T - 58, T - 190, T - 210, T - 310), 200
    if o == 5 and not ha_:
        return 300, "M 0 %g V %g H 160 V 380 H 280 V 0 " % (T - 100, T), 80
    kopf = "M 150 %g V 380 H 290 " % T if not (ha_ and o == 5) else "M 60 %g V %g H 150 V 380 H 290 " % (T, T - 60)
    s = ext + kopf + stamm(290, 380, 0 if o == 5 else (o if not (ha_ and o == 3) else 0))
    if ha_ and o == 3: s = ext + kopf + "M 290 380 V 190 Q 280 40 130 0 "
    if o == 1: s += arm(290, 220)
    return 300, s, 150


def wo(o, T):
    if o in (0, 1, 5):
        s = "O 240 350 240 350 M 240 700 V 0 " + ("M 430 130 H 580 V 20 " if o == 1 else "M 480 370 H 620 V 265 " if o == 5 else "")
    elif o == 6:
        s = "O 240 410 240 290 M 240 700 V 120 M 240 120 L 120 0 "
    else:
        s = "O 240 500 240 200 M 240 700 V 300 " + stamm(240, 300, {2: 2, 3: 0, 4: 4, 7: 7}[o])
    return 480, s, 240


def ain(o, T, quer=False):
    q = lambda x, y, w: "M %g %g H %g " % (x - w, y, x + w) if quer else ""
    if o in (0, 1):
        s = "O 170 350 170 350 " + q(170, 350, 170) + (arm(340, 350) if o else "")
    elif o == 5:
        s = "O 170 290 170 290 M 170 700 V 580 " + q(170, 290, 170)
    elif o == 6:
        s = "O 270 550 140 150 M 130 550 L 0 0 " + q(270, 550, 140)
    else:
        s = "O 140 550 140 150 " + q(140, 550, 140) + stamm(280, 550, {2: 2, 3: 0, 4: 4, 7: 7}[o])
    return 380, s, 170


def ye(o, T):
    r = 165
    s = "O 165 %g 165 %g " % (T - r, r)
    if o == 1: s += stamm(0, T, 0) + arm(0, 190)
    elif o == 2: s += stamm(0, T, 0) + "M 0 260 H 130 V 140 H 250 V 30 "
    elif o == 4: s += stamm(0, T, 0) + "M 0 180 H 110 " + ring(168, 180)
    elif o == 5: s += "M 0 %g V 85 M -140 0 V 85 H 140 V 190 " % T
    elif o == 6: s += stamm(0, T, 0) + "M 330 %g H 460 V %g " % (T - r, T - r - 105)
    else: s += stamm(0, T, o)
    return 330, s, 0


def de(o, T):
    r = 150
    s = "O 150 %g 150 %g " % (T - r, r)
    oben = "M 0 %g V 290 M -130 190 V 290 H 140 " % T
    s += {0: "M 0 %g V 85 M -140 0 V 85 H 140 V 0 " % T, 1: oben + "V 0 M 140 170 H 270 V 70 ", 2: oben + "V 105 H 280 V 0 ", 3: oben + "V 0 ", 4: "M 0 %g V 85 M -140 0 V 85 H 105 " % T + ring(163, 85),
          5: "M 0 %g V 85 M -140 0 V 85 H 140 V 0 M 300 %g H 430 V %g " % (T, T - r, T - r - 105), 6: "M 0 %g V 320 L -130 0 M 0 320 H 400 V 210 " % T, 7: oben + "V 75 M 20 0 V 75 H 265 V 0 "}[o]
    return 330, s, 0


def ge(o, T):
    t = T - (100 if o == 6 else 0)
    s = ("M 0 %g V %g H 200 " % (t - 110, t) if o != 5 else ring(60, t - 60, 60) + "M 60 %g H 200 " % t) + "AH 350 %g " % (t - 150) + stamm(350, t - 150, 1 if o in (5, 6) else o)
    if o == 1: s += arm(350)
    if o == 6: s += "M 180 700 V 600 "
    return 350, s, 180


def che(o, T):
    y = {3: (KURZ, KURZ, 0), 5: (KURZ, 0, KURZ), 6: (0, KURZ, KURZ), 7: (KURZ, KURZ, 80)}.get(o, (0, 0, 0))
    s = "M 0 500 AV 250 700 AH 500 500 "
    for i, x in enumerate((0, 250, 500)):
        t = 500 if i != 1 else 700
        if o == 2 and i == 2:
            s += bein(x, t, "r")
        else:
            s += "M %g %g V %g " % (x, t, y[i] + 48) + ring(x + 48, y[i] + 48, 48)
    if o == 1: s += arm(500, 400)
    if o == 4: s += "M 500 420 H 590 " + ring(638, 420, 48)
    if o == 7: s += "M 375 0 V 60 H 625 V 0 "
    return 560, s, 250


def fe(o, T):
    s = {0: "M 270 700 L 60 330 O 140 220 140 130 M 140 90 H 400 V 0", 1: "M 270 700 L 80 520 O 150 430 130 120 M 150 310 L 0 0 M 87 180 H 330 V 70", 2: "M 270 700 L 60 330 O 140 220 140 130 M 140 90 H 400 V 200",
         3: "M 270 700 L 80 520 O 150 430 130 120 M 150 310 V 0 M 150 180 H 240 V 90", 4: "M 270 700 L 60 330 O 140 220 140 130 M 140 90 H 330 O 390 90 60 60", 5: "M 340 600 Q 330 700 210 700 Q 60 690 60 480 O 160 390 110 100 M 160 290 V 0 M 160 170 H 300 V 70",
         6: "O 300 640 60 60 M 240 640 Q 30 640 30 400 V 300 O 140 220 140 130 M 140 90 H 400 V 0", 7: "M 270 700 L 80 520 O 150 430 130 120 M 150 310 V 75 M 25 0 V 75 H 275 V 0"}[o]
    return 400, s + " ", 200


def pp(o, T):
    s = "M 0 590 V 700 H 400 V 590 "
    s += {5: "M 200 700 V 480 H 300 V 0 ", 6: "M 200 700 V 330 L 70 0 "}.get(o) or stamm(200, 700, o)
    if o == 1: s += arm(200, 330)
    return 400, s, 200


def reihe(cp, f, dach=False, acht=True, **k):
    for o in range(8 if acht else 7):
        b, t, x = f(o, 700, **k)
        if dach:
            t = strecke(t, 1, FLACH, 0) + " " + DACH(x, 510)
        Z["U+%04X" % (cp + o)] = (b, t.strip(), dict(spitz=False, tol=14))


def labial(cp, f, x, y, dach=False, x4=None, **k):
    """Labiovelare: Arm mit Ring, Arm mit Häkchen, wa-Balken, Balken mit Ring, Arm mit Strich nach oben."""
    T = 700
    b, t0, sx = f(0, T, **k)
    d = lambda t: strecke(t, 1, FLACH, 0) + " " + DACH(sx, 510) if dach else t
    n = {0: t0 + "M %g %g H %g " % (x, y, x + 95) + ring(x + 165, y), 2: t0 + "M %g %g H %g M %g %g V %g H %g V %g " % (x, y, x + 210, x + 110, y + 95, y - 100, x + 240, y - 190), 5: t0 + "M %g %g H %g V %g M %g %g V %g " % (x, y, x + 170, y - 105, x + 85, y, y + 115)}
    for o, t in n.items():
        Z["U+%04X" % (cp + o)] = (b, d(t).strip(), dict(spitz=False, tol=14))
    for o, art in ((3, 7), (4, 8)):
        if f in (qe, ge):
            t = f(7, T, **k)[1] if art == 7 else f(7, T, **k)[1].replace(bein(x, 1, "w")[-60:], "")
            if art == 8:
                t = t[:t.rindex("H %g V 0" % (x + 125))] + "H %g " % (x + 60) + ring(x + 118, 75)
        elif f is ke:
            t = f(7, T)[1]
            if art == 8:
                t = t[:t.rindex("H %g V 0" % (x + 125))] + "H %g " % (x + 60) + ring(x + 118, 75)
        else:
            t = f(7, T, **k)[1]
            if art == 8:
                t = t[:t.rindex("H %g V 0" % (x + 125))] + "H %g " % (x + 60) + ring(x + 118, 75)
        Z["U+%04X" % (cp + o)] = (b, d(t).strip(), dict(spitz=False, tol=14))


reihe(0x1200, ha, acht=False); reihe(0x1208, le); reihe(0x1210, dreibein, stiel=True); reihe(0x1218, me); reihe(0x1220, sz); reihe(0x1228, re); reihe(0x1230, se); reihe(0x1238, se, dach=True)
reihe(0x1240, qe, acht=False); labial(0x1248, qe, 200, 200); reihe(0x1250, qe, dach=True, acht=False); labial(0x1258, qe, 200, 90 + 100, dach=True)
reihe(0x1260, be); reihe(0x1268, be, dach=True); reihe(0x1270, te); reihe(0x1278, te, dach=True); reihe(0x1280, ne, acht=False, ha_=True); labial(0x1288, ne, 290, 230, ha_=True); reihe(0x1290, ne); reihe(0x1298, ne, dach=True)
reihe(0x12A0, aa, acht=False); reihe(0x12A8, ke, acht=False); labial(0x12B0, ke, 430, 260); reihe(0x12B8, ke, dach=True, acht=False); labial(0x12C0, ke, 430, 240, dach=True); reihe(0x12C8, wo, acht=False); reihe(0x12D0, ain, acht=False)
reihe(0x12D8, ze); reihe(0x12E0, ze, haken=True); reihe(0x12E8, ye, acht=False); reihe(0x12F0, de); reihe(0x1300, de, dach=True); reihe(0x1308, ge, acht=False); labial(0x1310, ge, 350, 330)
reihe(0x1320, dreibein, stiel=False); reihe(0x1328, che); reihe(0x1330, pe); reihe(0x1338, pe, stiel=False); reihe(0x1340, ain, acht=False, quer=True); reihe(0x1348, fe); reihe(0x1350, pp)

_b, _t, _x = aa(0, 700)
Z["U+12A7"] = (_b, strecke(_t, 1, FLACH, 0) + " " + DACH(_x, 510), dict(spitz=False, tol=14))      # Bau aus eigener Kenntnis, nicht aus der Beschreibung


# --- Ziffern zwischen zwei Strichen, Satzzeichen
def ziffer(cp, b, t):
    Z["U+%04X" % cp] = (b, "M 0 700 H %g M 0 0 H %g " % (b, b) + t, dict(spitz=False, tol=8, lsb=18, rsb=18))


for i, (b, t) in enumerate((
        (380, "M 190 590 V 520 Q 60 440 60 300 AV 190 120 AH 320 300 Q 320 440 190 520"), (420, "M 90 590 V 120 M 90 590 H 220 AH 330 475 AV 220 360 H 90 M 220 360 AH 340 240 AV 220 120 H 90"), (400, "M 90 120 V 590 H 310 V 480"), (360, "O 180 355 110 235"),
        (440, "M 260 590 L 110 400 Q 60 330 60 260 Q 70 140 160 150 Q 270 170 280 340 H 370 V 120"), (420, "M 70 590 H 340 L 230 420 M 230 420 L 180 290 M 180 290 L 80 130 H 340 V 60".replace("V 60", "V 200")), (440, "M 70 490 V 590 H 180 L 350 370 L 80 130 H 370 V 200"),
        (420, "M 80 510 V 590 H 340 V 510 M 210 590 V 200 M 90 120 V 200 H 330 V 120"), (400, "O 200 355 130 235 M 70 355 H 330"), (300, "M 150 590 V 120"), (460, "M 90 510 V 590 H 370 V 510 M 230 590 L 70 120 M 170 415 Q 370 440 370 300 V 120"),
        (560, "M 60 590 V 260 AV 170 130 AH 280 260 V 450 AV 390 590 AH 500 450 V 120"), (560, "M 60 590 V 460 AV 170 330 AH 280 460 V 590 M 280 460 AV 390 330 AH 500 460 M 500 590 V 120"), (440, "M 70 590 V 470 AV 220 330 AH 370 470 M 370 590 V 120"),
        (420, "M 80 510 V 590 H 340 V 510 M 210 590 V 420 H 260 V 200 M 90 120 V 200 H 370 V 120"), (440, "O 320 540 52 52 M 268 540 Q 70 540 70 340 Q 70 180 200 180 H 370 V 110"), (500, "M 40 510 V 590 H 460 V 510 M 140 590 V 120 M 360 590 V 120"),
        (420, "M 70 500 V 590 H 190 V 380 H 300 V 120"), (440, "M 110 590 V 120 O 235 465 125 125"), (760, "M 110 590 V 120 O 225 465 115 125 M 480 590 V 120 O 595 465 115 125 M 340 465 H 480"))):
    ziffer(0x1369 + i, b, t)
P = lambda c, b, t: Z.__setitem__("U+%04X" % ord(c), (b, t, dict(spitz=False, lsb=70, rsb=70)))
P("፡", 110, "P 55 480 P 55 150"); P("።", 350, "P 55 480 P 55 150 P 295 480 P 295 150"); P("፣", 260, "M 0 590 H 260 P 130 430 P 130 150"); P("፤", 260, "M 0 590 H 260 P 130 440 P 130 210 M 0 50 H 260"); P("፥", 260, "P 130 520 M 0 330 H 260 P 130 140"); P("፦", 300, "P 55 480 P 55 150 M 150 315 H 300"); P("፧", 110, "P 55 580 P 55 330 P 55 80"); P("፨", 560, "P 280 330 P 280 580 P 280 80 P 60 455 P 500 455 P 60 205 P 500 205"); P("፠", 460, "M 0 330 H 460 M 230 560 V 100 P 70 520 P 390 520 P 70 140 P 390 140")
Z["U+135F"] = (0, "P -90 790 P 90 790", dict(marke=True, anker={"_top": (0, 700), "top": (0, 860)}))
Z["U+135E"] = (0, "M -90 780 H 90", dict(marke=True, anker={"_top": (0, 700), "top": (0, 860)}))
