# Author: Moritz
# Rein rechnerische Zeichen: Rahmenzeichen, Blockelemente, Braille, geometrische Grundformen.
# Breite 600 wie Moritz Code, Zeile -250 bis 950, damit Linien lückenlos anschließen.
SCHRIFT = dict(name="Kasten", grenze=40)
Z = {}
W, U, O_ = 600, -250, 950
MX, MY, D = W / 2, (U + O_) / 2, 70


def _s(cp, text, breite=W):
    Z["U+%04X" % cp] = (breite, text, dict(fix=True, spitz=False))


# --- U+2500–257F: je Zeichen Stärke der vier Arme (links, oben, rechts, unten): 0 nichts, 1 leicht, 2 kräftig, 3 doppelt
ARME = {}
def _arme(start, liste):
    for i, a in enumerate(liste.split()):
        ARME[start + i] = tuple(map(int, a))
_arme(0x2500, "1010 2020 0101 0202")
_arme(0x250C, "0011 0021 0012 0022 1001 2001 1002 2002 0110 0120 0210 0220 1100 2100 1200 2200")
_arme(0x251C, "0111 0121 0211 0112 0212 0221 0122 0222 1101 2101 1201 1102 1202 2201 2102 2202")
_arme(0x252C, "1011 2011 1021 2021 1012 2012 1022 2022 1110 2110 1120 2120 1210 2210 1220 2220")
_arme(0x253C, "1111 2111 1121 2121 1211 1112 1212 2211 1221 2112 1122 2221 2122 2212 1222 2222")
_arme(0x2550, "3030 0303 0031 0013 0033 3001 1003 3003 0130 0310 0330 3100 1300 3300 0131 0313 0333 3101 1303 3303 "
      "3031 1013 3033 3130 1310 3330 3131 1313 3333")
_arme(0x2574, "1000 0100 0010 0001 2000 0200 0020 0002 1020 0102 2010 0201")
RI = [(-1, 0), (0, 1), (1, 0), (0, -1)]
RAND = [MX, O_ - MY, W - MX, MY - U]
for cp, arme in ARME.items():
    t = []
    for i, a in enumerate(arme):
        dx, dy = RI[i]
        e = (MX + dx * RAND[i], MY + dy * RAND[i])
        if a in (1, 2):
            quer = max(arme[(i + 1) % 4], arme[(i + 3) % 4])
            # Einzelarm an doppelter Querlinie: endet an der nahen Linie (oder läuft durch)
            v = D if quer == 3 and arme[(i + 2) % 4] == 0 and not (arme[(i + 1) % 4] == 3 and arme[(i + 3) % 4] == 3) else 0
            v = -D if v else (D if quer == 3 and arme[(i + 1) % 4] == 3 and arme[(i + 3) % 4] == 3 and arme[(i + 2) % 4] == 0 else 0)
            n = 0 if quer == 0 else 25
            s = (MX + dx * v - dx * (n if not v else 0), MY + dy * v - dy * (n if not v else 0))
            t.append("S %g ~ M %g %g L %g %g" % (1.9 if a == 2 else 1, s[0], s[1], e[0], e[1]))
        elif a == 3:
            for vz, nb in ((1, (i + 1) % 4), (-1, (i + 3) % 4)):      # Nachbararm im bzw. gegen den Uhrzeigersinn
                px, py = RI[nb][0] * D, RI[nb][1] * D
                geg = arme[(i + 2) % 4]
                if arme[nb] == 3:
                    v = D - 0
                elif geg == 0 and max(arme[(i + 1) % 4], arme[(i + 3) % 4]) == 3:
                    v = -D
                else:
                    v = 0 if geg else -25
                if arme[nb] in (0, 1) and arme[(nb + 2) % 4] == 3 and geg == 0:
                    v = -D - 30
                if arme[nb] == 3:
                    v = D - 30
                t.append("S 1 ~ M %g %g L %g %g" % (MX + px + dx * v, MY + py + dy * v, e[0] + px, e[1] + py))
    _s(cp, " ".join(t))
for cp, (n, st, senk) in {0x2504: (3, 1, 0), 0x2505: (3, 2, 0), 0x2506: (3, 1, 1), 0x2507: (3, 2, 1), 0x2508: (4, 1, 0), 0x2509: (4, 2, 0),
                          0x250A: (4, 1, 1), 0x250B: (4, 2, 1), 0x254C: (2, 1, 0), 0x254D: (2, 2, 0), 0x254E: (2, 1, 1), 0x254F: (2, 2, 1)}.items():
    L = (O_ - U if senk else W) / n
    t = ["S %g" % (1.9 if st == 2 else 1)]
    for i in range(n):
        a, b = (i + 0.18) * L, (i + 0.82) * L
        t.append("~ M %g %g V %g" % (MX, U + a, U + b) if senk else "~ M %g %g H %g" % (a, MY, b))
    _s(cp, " ".join(t))
for cp, (hx, hy) in {0x256D: (1, -1), 0x256E: (-1, -1), 0x256F: (-1, 1), 0x2570: (1, 1)}.items():
    _s(cp, "~ M %g %g R %g %g 260 H %g" % (MX, O_ if hy > 0 else U, MX, MY, W if hx > 0 else 0))
_s(0x2571, "~ M 0 %g L %g %g" % (U, W, O_))
_s(0x2572, "~ M 0 %g L %g %g" % (O_, W, U))
_s(0x2573, "~ M 0 %g L %g %g ~ M 0 %g L %g %g" % (U, W, O_, O_, W, U))


# --- Blockelemente
def _r(x0, y0, x1, y1):
    return "F %g %g %g %g %g %g %g %g" % (x0, y0, x1, y0, x1, y1, x0, y1)
H = O_ - U
_s(0x2580, _r(0, MY, W, O_))
for i in range(1, 9):
    _s(0x2580 + i, _r(0, U, W, U + H * i / 8))
for i in range(1, 8):
    _s(0x2588 + i, _r(0, U, W * (8 - i) / 8, O_))
_s(0x2590, _r(MX, U, W, O_))
for j, (n, gr) in enumerate(((6, 0.5), (6, 0.71), (6, 0.87))):
    q, hz = W / n, H / 12
    _s(0x2591 + j, " ".join(_r(q * (a + 0.5 - gr / 2), U + hz * (b + 0.5 - gr / 2), q * (a + 0.5 + gr / 2), U + hz * (b + 0.5 + gr / 2))
                            for a in range(n) for b in range(12)))
_s(0x2594, _r(0, O_ - H / 8, W, O_))
_s(0x2595, _r(W * 7 / 8, U, W, O_))
VIER = {1: (0, U, MX, MY), 2: (MX, U, W, MY), 4: (0, MY, MX, O_), 8: (MX, MY, W, O_)}
for i, m in enumerate((1, 2, 4, 4 + 1 + 2, 4 + 2, 4 + 8 + 1, 4 + 8 + 2, 8, 8 + 1, 8 + 1 + 2)):
    _s(0x2596 + i, " ".join(_r(*VIER[k]) for k in VIER if m & k))

# --- Braille: Punkte 1-8 nach Bitmuster
ORT = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (0, 3), (1, 3)]
for m in range(256):
    _s(0x2800 + m, " ".join("P %g %g 1.05" % (190 + 220 * ORT[b][0], 660 - 200 * ORT[b][1]) for b in range(8) if m >> b & 1) or "", 600)
