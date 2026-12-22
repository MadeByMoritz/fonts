# Author: Moritz
# N'Ko, gezeichnet nur nach der Wortbeschreibung in nachweis/spezifikation/afrika.md. Buchstaben verbinden
# nur über den Strich auf der Grundlinie: Die Lagen init, medi, fina entstehen daraus rechnerisch.
SCHRIFT = dict(name="N'Ko", anker=560)
Z = {}
B = {
    "ߊ": (80, "M 40 700 V 0"), "ߋ": (460, "O 230 230 230 230"), "ߌ": (460, "M 0 520 L 230 270 L 460 520 M 230 270 V 0"), "ߍ": (480, "M 0 0 L 240 520 L 480 0"), "ߎ": (460, "M 0 520 V 200 AV 230 0 AH 460 200 V 520"), "ߏ": (460, "M 0 520 H 460 V 0 H 0"),
    "ߐ": (440, "O 220 500 200 200 M 220 300 V 0 M 80 0 H 360"), "ߒ": (520, "O 170 540 160 150 M 50 440 V 340 M 170 390 H 520 V 0"), "ߓ": (420, "M 0 0 V 700 H 420 M 0 370 H 380"), "ߔ": (420, "M 420 0 V 700 H 0 M 420 370 H 40"), "ߕ": (440, "M 0 0 V 700 M 0 380 H 230 AH 440 190 AV 230 0 H 0"),
    "ߖ": (480, "M 480 700 H 0 L 440 0"), "ߗ": (300, "M 200 0 V 700 L 0 570"), "ߘ": (640, "M 0 0 H 640 M 0 0 V 220 AV 160 420 AH 320 220 V 0 M 320 220 AV 480 420 AH 640 220 V 0"), "ߙ": (420, "M 210 0 V 700 M 0 480 H 420"), "ߚ": (520, "M 160 0 V 700 M 360 0 V 700 M 0 480 H 520"),
    "ߛ": (560, "M 0 0 V 380 H 560 V 0 Z"), "ߜ": (560, "M 0 520 H 560 L 280 0 Z"), "ߝ": (580, "M 0 0 V 300 H 370 V 0 Z M 370 300 V 540 O 475 540 105 160"), "ߞ": (440, "M 440 0 V 700 M 440 350 H 0 V 700"), "ߟ": (520, "O 190 530 170 170 M 360 530 V 0 M 190 330 H 520".replace("M 190 330", "M 190 360")),
    "ߠ": (480, "M 0 700 H 480 M 240 700 V 0"), "ߡ": (560, "M 0 0 H 560 L 280 520 Z"), "ߢ": (460, "M 60 700 H 460 V 0 M 460 480 H 200 AH 0 345 AV 200 210 H 460"), "ߣ": (460, "M 0 590 V 700 H 460 V 0"), "ߤ": (460, "M 0 700 V 500 H 460 V 0"), "ߥ": (460, "M 60 700 H 460 V 0 M 460 400 H 210 AH 0 200 AV 210 0 H 460"),
    "ߦ": (440, "O 220 350 220 180 M 220 700 V 530 M 220 170 V 0"), "ߧ": (440, "O 220 350 220 180 M 220 700 V 530 M 220 170 V 0 M 90 700 H 350"),
}
ZIFF = {"߀": (420, "O 210 350 210 350"), "߁": (320, "M 160 700 V 0 M 160 700 L 320 560 M 40 0 H 280"), "߂": (440, "M 0 0 V 700 M 0 350 H 440 V 700"), "߃": (420, "M 420 0 V 700 M 420 350 H 40 M 420 0 H 0"), "߄": (460, "M 440 700 V 380 H 0 V 0 H 460"), "߅": (380, "M 0 0 V 700 M 0 350 H 380"), "߆": (460, "M 0 700 V 350 H 460 V 0"), "߇": (460, "M 0 700 V 0 L 460 480"), "߈": (460, "M 0 700 V 0 L 440 470 H 0"), "߉": (400, "O 200 520 190 180 M 200 340 V 0")}
FUSS = {"ߊ": (40, 40), "ߋ": (230, 230), "ߌ": (230, 230), "ߍ": (0, 480), "ߎ": (230, 230), "ߏ": (0, 460), "ߐ": (220, 220), "ߒ": (520, 520), "ߓ": (0, 0), "ߔ": (420, 420), "ߕ": (0, 230), "ߖ": (440, 440), "ߗ": (200, 200), "ߘ": (0, 640), "ߙ": (210, 210), "ߚ": (160, 360), "ߛ": (0, 560), "ߜ": (280, 280), "ߝ": (0, 370), "ߞ": (440, 440), "ߟ": (360, 360), "ߠ": (240, 240), "ߡ": (0, 560), "ߢ": (460, 460), "ߣ": (460, 460), "ߤ": (460, 460), "ߥ": (210, 460), "ߦ": (220, 220), "ߧ": (220, 220)}
V, R = -14, 70
for c, (b, t) in B.items():
    n = "%04X" % ord(c)
    Z["U+" + n] = (b, t, dict(spitz=c == "ߍ", tol=12))
    l, r = FUSS[c]
    for f, li, re in (("init", 1, 0), ("medi", 1, 1), ("fina", 0, 1)):      # Anfang steht rechts: verbindet nach links
        x0 = R if li else 0
        w = b + x0 + (R if re else 0)
        from_ = lambda s, d=x0: s
        # verschobener Körper: Koordinaten x + x0
        from .georgisch import strecke
        from .. import dsl
        t2, out, i = dsl._TOK.findall(t), [], 0
        while i < len(t2):
            k = t2[i]; out.append(k); i += 1; q = []
            while i < len(t2) and not t2[i].isalpha():
                q.append(float(t2[i])); i += 1
            if k == "H": q = [v + x0 for v in q]
            elif k == "O": q = [v + x0 if j % 4 == 0 else v for j, v in enumerate(q)]
            elif k not in ("V", "S", "Z"): q = [v + x0 if j % 2 == 0 else v for j, v in enumerate(q)]
            out += ["%g" % v for v in q]
        s = " ".join(out)
        if li: s += " M 0 0 H %g" % (l + x0)
        if re: s += " M %g 0 H %g" % (r + x0, w)
        d = dict(spitz=c == "ߍ", tol=12)
        if li: d["lsb"] = V
        if re: d["rsb"] = V
        Z["uni%s.%s" % (n, f)] = (w, s, d)
for c, (b, t) in ZIFF.items():
    Z["U+%04X" % ord(c)] = (b, t, dict(spitz=False, tol=12))
o = lambda c, t: Z.__setitem__("U+%04X" % c, (0, t, dict(marke=True, spitz=False, anker={"_top": (0, 560), "top": (0, 800)})))
o(0x7EB, "M -110 690 H 110"); o(0x7EC, "M -120 640 Q -80 730 0 690 Q 80 650 120 740"); o(0x7ED, "P 0 690"); o(0x7EE, "M -100 630 L 0 750 L 100 630"); o(0x7EF, "M -60 760 L 60 690 L -60 620"); o(0x7F0, "M -130 760 V 690 Q -100 640 0 690 Q 100 740 130 690 V 620"); o(0x7F1, "M 60 760 L -60 690 L 60 620"); o(0x7F3, "P -80 690 P 80 690")
Z["U+07F2"] = (0, "P 0 -120", dict(marke=True, anker={"_bottom": (0, 0)}))
s = lambda c, b, t, **k: Z.__setitem__("U+%04X" % ord(c), (b, t, dict(dict(spitz=False), **k)))
s("ߴ", 120, "M 100 700 L 20 540"); s("ߵ", 120, "M 100 540 L 20 700"); s("߷", 560, "O 280 440 140 140 O 140 170 140 140 O 420 170 140 140"); s("߸", 260, "M 0 40 H 260 P 130 200"); s("߹", 110, "M 55 700 V 200 P 55 55"); s("ߺ", 300, "M 0 0 H 300", lsb=V, rsb=V)
