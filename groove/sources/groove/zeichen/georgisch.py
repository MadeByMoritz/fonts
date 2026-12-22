# Author: Moritz
# Georgisch (Mchedruli und Mtavruli), gezeichnet nur nach der Wortbeschreibung in
# nachweis/spezifikation/georgisch-armenisch.md. Die Großform entsteht durch Strecken auf A bis B.
from .. import dsl
SCHRIFT = dict(name="Georgisch", staerke=0.96, grenze=62)
Z = {}
K = {}


def strecke(text, sx, sy, dy):
    """Pfadtext linear strecken: x' = x*sx, y' = (y+dy)*sy."""
    t = dsl._TOK.findall(text)
    out, i = [], 0
    while i < len(t):
        c = t[i]
        out.append(c)
        i += 1
        z = []
        while i < len(t) and not t[i].isalpha() and t[i] != "~":
            z.append(float(t[i]))
            i += 1
        if c == "H":
            z = [v * sx for v in z]
        elif c == "V":
            z = [(v + dy) * sy for v in z]
        elif c == "O":
            z = [v for k in range(0, len(z), 4) for v in (z[k] * sx, (z[k + 1] + dy) * sy, z[k + 2] * sx, z[k + 3] * sy)]
        elif c == "P":
            z = [z[0] * sx, (z[1] + dy) * sy] + z[2:]
        elif c != "S":
            z = [v * sx if k % 2 == 0 else (v + dy) * sy for k, v in enumerate(z)]
        out += ["%g" % round(v, 1) for v in z]
    return " ".join(out)


BB = "M 0 333 AV 230 520 AH 460 260 AV 230 0 AH 0 187"
DB = "M 460 333 AV 230 520 AH 0 260 AV 230 0 AH 460 187"
STAMM = "M 270 750 V 190 Q 270 100 350 50 Q 430 0 430 -70 Q 410 -210 230 -210 Q 70 -210 30 -90"
K.update({
    "ა": (430, "M 170 520 Q 170 430 290 390 Q 430 340 430 200 AV 215 0 AH 0 180 Q 0 260 60 285"),
    "ბ": (450, "O 225 250 225 250 M 225 500 V 630 AV 110 750 H 20"),
    "გ": (420, "M 20 380 Q 20 520 205 520 AH 400 400 Q 390 220 210 70 O 210 -70 195 140"),
    "დ": (580, "M 275 390 AV 150 520 AH 10 330 Q 10 60 110 -15 Q 270 -120 560 -200 M 0 -60 L 110 -15 O 425 260 155 260"),
    "ე": (430, "M 20 350 Q 20 520 215 520 AH 430 330 V -20 AV 220 -210 AH 10 -60"),
    "ვ": (430, "M 20 380 Q 20 520 205 520 AH 400 400 Q 390 280 220 245 M 220 245 Q 430 230 430 10 AV 215 -210 AH 0 -60"),
    "ზ": (600, "O 130 620 130 130 M 260 750 V 0 M 260 333 AV 430 520 AH 600 260 AV 430 0 AH 260 187"),
    "თ": (620, "O 165 260 165 260 M 325 390 AV 465 520 AH 620 290 Q 620 80 530 0"),
    "ი": (460, "M 70 10 Q 0 110 0 270 AV 230 520 AH 460 270 Q 460 110 390 10"),
    "კ": (430, "M 190 520 Q 390 510 390 390 Q 380 250 210 185 M 210 185 Q 430 170 430 -20 AV 215 -210 AH 0 -70"),
    "ლ": (690, "M 245 280 V 390 AV 140 520 AH 10 330 Q 10 60 110 -15 Q 270 -120 650 -200 M 0 -60 L 110 -15 M 245 390 AV 350 520 AH 455 390 V 280 M 455 390 AV 565 520 AH 680 340 Q 680 190 610 130"),
    "მ": (460, DB + " M 460 0 V 570 AV 290 750 Q 120 750 110 620"),
    "ნ": (460, BB + " M 0 0 V 700 Q 110 770 230 715 Q 340 665 440 730"),
    "ო": (540, "M 70 10 Q 0 120 0 340 AV 135 520 AH 270 390 V 250 M 270 390 AV 405 520 AH 540 340 Q 540 120 470 10"),
    "პ": (430, "M 70 750 Q 80 670 220 645 Q 390 610 380 540 Q 370 470 210 440 M 210 440 Q 430 425 430 215 AV 215 0 AH 0 180"),
    "ჟ": (500, "M 500 520 V -20 AV 290 -210 AH 80 -60 M 500 520 L 280 430 Q 380 380 370 280 Q 350 150 190 150 Q 30 160 30 300"),
    "რ": (560, "M 70 10 Q 0 120 0 340 AV 135 520 AH 270 390 V 250 M 270 390 AV 405 520 AH 540 340 Q 540 120 470 10 M 135 520 Q 330 580 450 750"),
    "ს": (460, "M 0 750 V 220 AV 225 0 AH 445 190 Q 440 280 385 340 Q 385 430 455 520"),
    "ტ": (560, "M 30 390 Q 0 240 0 90 AV 275 -210 AH 555 60 Q 550 340 280 460 Q 170 540 180 640 AV 280 750 AH 385 640 Q 385 540 280 460 Q 190 390 240 290"),
    "უ": (520, "M 0 400 AV 125 520 AH 250 400 V 300 M 250 400 AV 380 520 AH 520 360 V -20 AV 300 -210 AH 90 -60"),
    "ფ": (660, "O 165 270 165 250 M 325 390 AV 470 520 AH 625 400 Q 620 285 460 240 M 460 240 Q 660 220 660 10 AV 450 -210 AH 250 -120"),
    "ქ": (500, "M 500 750 V -20 AV 280 -210 AH 70 -60 M 500 370 AV 270 520 Q 60 520 30 370"),
    "ღ": (560, "M 285 270 V 390 AV 155 520 AH 10 330 Q 10 60 110 -15 Q 270 -120 540 -200 M 0 -60 L 110 -15 M 285 390 AV 420 520 AH 555 340 Q 555 190 485 130"),
    "ყ": (500, "M 0 520 V 250 AV 230 50 AH 500 240 M 500 520 V -20 AV 300 -210 AH 110 -120"),
    "შ": (460, "M 460 310 AV 230 470 AH 0 235 AV 230 0 AH 460 180 M 460 0 V 660 AV 360 750 AH 255 680 V 640 M 255 680 AV 150 750 AH 45 650"),
    "ჩ": (460, "M 0 0 V 750 M 0 745 Q 210 790 220 690 Q 200 590 0 540 M 0 270 AV 240 470 AH 460 240 Q 460 70 380 0"),
    "ც": (460, "M 50 520 Q 0 340 0 60 AV 230 -210 AH 460 -40 Q 450 110 280 150 M 280 150 Q 430 190 430 320 Q 420 460 280 520"),
    "ძ": (460, DB + " M 460 0 V 750"),
    "წ": (460, "M 0 310 AV 230 470 AH 460 235 AV 230 0 AH 0 180 M 0 0 V 660 AV 100 750 AH 205 680 V 640 M 205 680 AV 310 750 AH 415 650"),
    "ჭ": (560, STAMM + " M 440 545 Q 210 290 100 290 Q -20 300 -20 385 Q -20 470 100 480 Q 210 480 440 225"),
    "ხ": (460, BB + " M 0 0 V 750"),
    "ჯ": (540, STAMM + " M 40 500 L 510 370"),
    "ჰ": (430, "M 60 750 Q 70 690 200 670 Q 350 645 340 595 Q 330 540 180 520 M 180 520 Q 380 505 370 440 Q 360 375 200 350 M 200 350 Q 430 335 430 175 AV 215 0 AH 0 150"),
    "ჱ": (520, "M 0 510 Q 200 580 200 680 Q 180 760 120 740 Q 40 680 40 240 AV 270 0 AH 510 170 Q 505 300 340 340 M 340 340 Q 490 370 480 460 Q 470 540 340 565 M 340 565 Q 470 600 430 750"),
    "ჲ": (500, "M 0 0 Q 160 10 250 80 Q 450 200 450 350 AV 250 520 AH 50 350 Q 50 200 250 80 Q 340 10 500 0"),
    "ჳ": (440, "M 20 520 H 420 L 190 240 M 190 240 Q 440 240 440 10 AV 220 -210 AH 0 -70"),
    "ჴ": (440, "M 370 420 Q 360 520 220 520 AH 40 400 Q 50 290 230 235 Q 400 180 400 95 Q 390 20 220 0 M 220 0 Q 440 -10 440 -110 Q 430 -210 220 -210 Q 60 -210 10 -110"),
    "ჵ": (480, "M 310 750 V 0 M 310 750 Q 60 740 60 590 Q 70 440 240 430 H 460 M 460 310 H 220 Q 50 310 40 160 Q 60 0 310 0"),
})
TIEF = "გდევკლჟუფღყცჳჴ"
BEIDE = "ქჭჯტ"
FLACH = "ათიოჲ"
for c, (b, t) in K.items():
    Z["U+%04X" % ord(c)] = (b, t, dict(spitz=False, tol=13))
    lo, hi = (-210, 520) if c in TIEF else (-210, 750) if c in BEIDE else (0, 520) if c in FLACH else (0, 750)
    sy = 700.0 / (hi - lo)
    sx = 1.22 if c in FLACH else 1.12
    Z["U+%04X" % (0x1C90 + ord(c) - 0x10D0)] = (b * sx, strecke(t, sx, sy, -lo), dict(spitz=False, tol=15))
Z["U+10FB"] = (300, "P 150 440 P 50 230 P 250 230", {})
Z["U+10FC"] = (260, strecke(K["ნ"][1], 0.5, 0.5, 700), dict(spitz=False, tol=8, staerke=0.8))


def versetze(text, dx):
    """Pfadtext waagerecht verschieben."""
    t = dsl._TOK.findall(text)
    out, i = [], 0
    while i < len(t):
        c = t[i]
        out.append(c)
        i += 1
        z = []
        while i < len(t) and not t[i].isalpha() and t[i] != "~":
            z.append(float(t[i]))
            i += 1
        if c in ("H", "P"):
            z = [z[0] + dx] + z[1:]
        elif c == "O":
            z = [v + dx if k % 4 == 0 else v for k, v in enumerate(z)]
        elif c not in ("V", "S", "Z"):
            z = [v + dx if k % 2 == 0 else v for k, v in enumerate(z)]
        out += ["%g" % v for v in z]
    return " ".join(out)
