# Author: Moritz
# Koptisch: die Buchstaben, die nicht aus dem Griechischen kommen. Kleinbuchstaben sind verkleinerte Großformen.
SCHRIFT = dict(name="Koptisch")
Z = {}


def paar(g, k, f):
    for c, H, b in ((g, 700.0, 1.0), (k, 520.0, 0.80)):
        w, t = f(H, b)
        Z["U+%04X" % ord(c)] = (w, t, dict(spitz=False, tol=12))


paar("Ϣ", "ϣ", lambda H, b: (860 * b, "M 0 %g V %g AV %g 0 H %g M %g %g V 0 M %g %g V -60 AV %g -190 H %g" % (H, .22 * H, 150 * b, 860 * b, 430 * b, H, 860 * b, H, 700 * b, 560 * b)))
paar("Ϥ", "ϥ", lambda H, b: (580 * b, "M %g %g V -190 M %g %g AV %g %g AH 0 %g AV %g %g AH %g %g" % (580 * b, H, 580 * b, .72 * H, 290 * b, H, .69 * H, 290 * b, .36 * H, 580 * b, .62 * H)))
paar("Ϧ", "ϧ", lambda H, b: (560 * b, "M %g %g Q %g %g 0 %g V %g AV %g 0 AH %g %g AV %g %g AH %g %g" % (520 * b, H, 60 * b, H, .55 * H, .3 * H, 280 * b, 560 * b, .3 * H, 300 * b, .58 * H, 120 * b, .36 * H)))
paar("Ϩ", "ϩ", lambda H, b: (560 * b, "M %g %g Q %g %g %g %g AH %g %g Q %g %g %g %g Q 0 %g 0 %g AV %g 0 H %g" % (20 * b, .8 * H, 90 * b, H, 270 * b, H, 510 * b, .76 * H, 500 * b, .5 * H, 240 * b, .42 * H, .34 * H, .2 * H, 200 * b, 560 * b)))
paar("Ϫ", "ϫ", lambda H, b: (640 * b, "M 0 0 H %g M %g %g L %g 0 M %g %g L %g 0" % (640 * b, 40 * b, H, 560 * b, 600 * b, H, 80 * b)))
paar("Ϭ", "ϭ", lambda H, b: (660 * b, "M %g %g H %g AH 0 %g AV %g 0 AH %g %g AV %g %g Q %g %g %g %g" % (660 * b, H, 320 * b, .4 * H, 290 * b, 580 * b, .34 * H, 300 * b, .66 * H, 120 * b, .66 * H, 40 * b, .5 * H)))
paar("Ϯ", "ϯ", lambda H, b: (560 * b, "M %g %g V 0 M 0 %g H %g M %g 0 H %g" % (280 * b, H, .68 * H, 560 * b, 60 * b, 500 * b)))
paar("Ⲋ", "ⲋ", lambda H, b: (560 * b, "M %g %g Q %g %g %g %g AH 0 %g Q 0 %g %g %g Q %g 0 %g -80 AV %g -180 H %g" % (540 * b, .86 * H, 460 * b, H, 320 * b, H, .53 * H, .16 * H, 270 * b, .06 * H, 470 * b, 470 * b, 350 * b, 300 * b)))
for c, t in ((0x2CF9, "P 60 60"), (0x2CFC, "P 60 60 P 60 300"), (0x2CFE, "M 0 60 H 300"), (0x2CFF, "M 0 60 L 200 200")):
    Z["U+%04X" % c] = (300 if c > 0x2CFC else 120, t, dict(spitz=False))
