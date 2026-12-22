# Author: Moritz
# Kyrillische Buchstaben, die nicht wie lateinische aussehen. Aufrecht.
# H = Höhe (700 Versal, 520 klein), W = Breite. Runde Teile mit AH/AV, nie eckig.
SCHRIFT = dict(name="Kyrillisch")


def r_(H):
    return round(H * 0.57 / 2)


def bauch(x0, W, H):
    # Bauch: von Stamm (x0, h1) nach rechts, Bogen, zurück zur Grundlinie
    h1 = round(H * 0.57)
    r = h1 // 2
    return f"M {x0} {h1} H {W - r} AH {W} {r} AV {W - r} 0 H {x0}"


def dach(W, H):
    return f"M 0 {H} H {W}"


def dach_t(W, H, x0=None):
    # T-Dach mit Stamm in der Mitte
    c = W // 2
    return f"M 0 {H} H {W} M {c} {H} V 0"


def ring(W, H):
    return f"O {W // 2} {H // 2} {W // 2} {H // 2}"


def C_rund(W, H):
    # rundes C mit Mittelbalken (Э, Є)
    m = round(H / 2)
    return f"M {W} {H * 0.85:.0f} Q {W - 20} {H} {W // 2} {H} AH 0 {m} AV {W // 2} 0 H {W} M 0 {m} H {W // 2}"


def unten_fuss(W, H, x):
    return f"M {x} 0 V -150"


# --- Versalien (H=700) und Kleinbuchstaben (H=520) ---------------------------

def B_gross(W, H):  # Б
    return f"M 0 0 V {H} H {W} " + bauch(0, W, H)


def b_klein(W, H):  # Ь
    return f"M 0 {H} V {round(H*0.57)} " + bauch(0, W, H)


def Ъ(W, H):
    return f"M 0 {H} H 150 V 0 " + bauch(150, W, H)


def Ы(W, H):
    return f"M 0 {H} V {round(H*0.57)} " + bauch(0, W - 150, H) + f" M {W} {H} V 0"


def Э(W, H):
    return C_rund(W, H) if False else f"M {W} {round(H*0.85)} Q {W-20} {H} {W//2} {H} AH 0 {H//2} AV {W//2} 0 H {W} M 0 {H//2} H {W//2}"


def Ѣ(W, H):
    return f"M 0 {H} V {round(H*0.57)} " + bauch(0, W, H) + f" M 0 {round(H*0.67)} H {W}"


def Д(W, H):
    return f"M {W//8} {H} L {W//4} {H} H {W-W//8} M 0 0 H {W} M 0 0 V -150 M {W} 0 V -150 M {W//8} {H} L 0 0 M {W - W//8} {H} L {W} 0"


def Ж(W, H):
    m = round(H / 2)
    c = W // 2
    return f"M {c} 0 V {H} M 0 {H} L {c} {m} M {W} {H} L {c} {m} M 0 0 L {c} {m} M {W} 0 L {c} {m}"


def З(W, H):
    # runde 3
    return (f"M 10 {round(.84*H)} Q 60 {H} {round(W*.5)} {H} H {round(W*.8)} "
            f"AH {round(W*.95)} {round(.76*H)} AV {round(W*.5)} {round(.53*H)} H {round(W*.3)} "
            f"M {round(W*.5)} {round(.53*H)} AH {W} {round(.26*H)} AV {round(W*.5)} 0 Q 60 0 0 {round(.17*H)}")


def И(W, H):
    return f"M 0 0 V {H} M {W} 0 V {H} M 0 0 L {W} {H}"


def К(W, H):
    m = round(H / 2)
    return f"M 0 0 V {H} M {W} {H} L 0 {m} M 0 {m} L {W} 0"


def Л(W, H):
    return f"M 0 0 L {round(W*.3)} {H} H {W} V 0"


def П(W, H):
    return f"M 0 0 V {H} H {W} V 0"


def У(W, H):
    return f"M 0 {H} L {W//2} {round(.3*H)} M {W} {H} L {round(.25*W)} 0"


def Ф(W, H):
    cx = W // 2
    r = round(H * 0.42)
    return f"O {cx} {round(H*0.5)} {r} {round(H*0.42)} M {cx} 0 V {H}"


def Ц(W, H):
    return f"M 0 {H} V 0 H {W} V {H} M {W} 0 V -150"


def Ч(W, H):
    return f"M 0 {H} V {round(.6*H)} AV {round(.5*W)} {round(.4*H)} H {W} M {W} {H} V 0"


def Ш(W, H):
    return f"M 0 {H} V 0 H {W} V {H} M {W//2} 0 V {H}"


def Щ(W, H):
    return f"M 0 {H} V 0 H {W} V -150 M {W//2} 0 V {H}"


def Я(W, H):
    # gespiegeltes R mit rundem Bauch links, Stamm rechts
    h1 = round(.57*H)
    return f"M {W} 0 V {H} H {round(W*.45)} AH 0 {round(H*0.63)} AV {round(W*.45)} {h1} H {W}"


def Ђ(W, H):
    h1 = round(.57*H)
    return f"M 0 {H} H {round(W*0.5)} M {round(W*0.25)} {H} V 0 " + bauch(round(W*0.25), W, H) + " M 0 0 H -150"


def Ћ(W, H):
    h1 = round(.57*H)
    return f"M 0 {H} H {round(W*0.5)} M {round(W*0.25)} {H} V 0 " + bauch(round(W*0.25), W, H)


def Љ(W, H):
    return f"M 0 {H} V 0 " + bauch(0, W, H) + f" M 0 {round(H*0.57)} H {W}"


def Њ(W, H):
    return f"M 0 0 V {H} M {W} 0 V {H} " + bauch(0, W, H)


def Џ(W, H):
    return f"M 0 {H} V 0 H {W} V {H} M {W//2} 0 V -150"


def Ґ(W, H):
    return f"M 0 0 V {H} H {W} M {W} {H} V {round(.8*H)}"


def Ѳ(W, H):
    cx = W // 2
    m = round(H * 0.5)
    return f"O {cx} {m} {cx} {round(H*0.5)} M 0 {m} H {W}"


def Ѵ(W, H):
    return f"M 0 {H} L {W//2} 0 L {W} {H} M {W} {H} H {W+40}"


def Ғ(W, H):
    return f"M 0 0 V {H} H {W} M 0 {round(H*0.5)} H {W//2}"


def Қ(W, H):
    m = round(H / 2)
    return f"M 0 0 V {H} M {W} {H} L 0 {m} M 0 {m} L {W} 0 M {W} 0 V -150"


def Ң(W, H):
    m = round(H / 2)
    return f"M 0 0 V {H} M {W} 0 V {H} M 0 {m} H {W} M {W} 0 V -150"


def Ү(W, H):
    m = round(H * .4)
    c = W // 2
    return f"M 0 {H} L {c} {m} L {W} {H} M {c} {m} V 0"


def Ұ(W, H):
    m = round(H * .4)
    c = W // 2
    return f"M 0 {H} L {c} {m} L {W} {H} M {c} {m} V 0 M {round(W*.25)} {round(H*.5)} H {round(W*.75)}"


def Ҳ(W, H):
    return f"M 0 0 L {W} {H} M 0 {H} L {W} 0 M {W} 0 V -150"


def Ҷ(W, H):
    m = round(H / 2)
    c = W // 2
    return f"M {c} 0 V {H} M 0 {H} L {c} {m} M {W} {H} L {c} {m} M {W} 0 V -150"


def Һ(W, H):
    m = round(H / 2)
    return f"M 0 0 V {H} M {W} 0 V {H} M 0 {m} H {W}"


def Ә(W, H):
    return f"M {W} {round(H*0.5)} H 0 AV {W//2} 0 AH {W} {round(H*0.5)} M 0 {round(H*0.5)} V {round(H*0.5)} M {W//2} {H+90} V {H+120}"


def Ө(W, H):
    cx = W // 2
    m = round(H / 2)
    return f"O {cx} {m} {cx} {round(H*0.5)} M {round(W*.2)} {m} H {round(W*.8)}"


def Ҕ(W, H):
    return f"M 0 0 V {H} H {W} M {W} {H} V {round(.8*H)} AH {W-40} {round(.6*H)}"


def Ҙ(W, H):
    return Ж(W, H) + f" M {W//2} 0 V -40 AH {W//2+40} -40"


def Ҡ(W, H):
    m = round(H / 2)
    return f"M 0 0 V {H} M {W} {H} L 0 {m} M 0 {m} L {W} 0 M 0 {H} H {round(W*.25)}"


def Ҥ(W, H):
    m = round(H / 2)
    return f"M 0 0 V {H} M {W} 0 V {H} M 0 {m} H {W} M {W} {H} H {W+60}"


def Ҫ(W, H):
    return f"M {W} {round(.85*H)} Q {W-20} {H} {W//2} {H} AH 0 {H//2} AV {W//2} 0 AH {W//2+40} -40"


def Ҭ(W, H):
    return f"M 0 {H} H {W} M {W//2} {H} V 0 M {W//2} 0 V -150"


def Ҵ(W, H):
    return f"M 0 {H} V 0 H {W} V {H} M {W} 0 V -150"


def Ҹ(W, H):
    return Ч(W, H) + f" M {W//2} {round(.6*H)} V 0"


def Ҽ(W, H):
    return f"M {round(W*.8)} {round(.85*H)} Q {round(W*.8)-20} {H} {W//2} {H} AH 0 {H//2} AV {W//2} 0 H {W} M 0 {H//2} H {W//2} M {W} 0 H {W+30}"


def Ӏ(W, H):
    return f"M 0 0 V {H}"


def Ӄ(W, H):
    m = round(H / 2)
    return f"M 0 0 V {H} M {W} {H} L 0 {m} M 0 {m} L {W} 0 M {W} 0 AH {W-30} -150"


def Ӈ(W, H):
    m = round(H / 2)
    return f"M 0 0 V {H} M {W} 0 V {H} M 0 {m} H {W} M {W} 0 AH {W-30} -150"


def Ҙ_z(W, H):
    return Ҙ(W, H)


def Ӡ(W, H):
    return З(W, H) + f" M 0 {round(.17*H)} V -40"


# Kleinbuchstaben (H=520)
def б(W, H):
    return f"O {W//2} {round(230*H/520)} {W//2} {round(230*H/520)} M 0 {round(230*H/520)} V {round(380*H/520)} AV {round(300*W/500)} {round(660*H/520)} L {round(500*W/500)} {round(720*H/520)}"


def в(W, H):
    # zwei Bäuche übereinander, oben schmaler
    h1 = round(H*0.5)
    r = h1 // 2
    return f"M 0 {H} V 0 M 0 {h1} H {W-r} AH {W} {r} AV {W-r} 0 H 0 M 0 {H} H {W-r-20} AH {W-20} {round(H*.75)} AV {W-r-20} {h1} H 0"


def г(W, H):
    return f"M 0 0 V {H} H {W}"


def д(W, H):
    return f"M {W//8} {H} L {W//4} {H} H {W-W//8} M 0 0 H {W} M 0 0 V -150 M {W} 0 V -150"


def ж(W, H):
    return Ж(W, H)


def з(W, H):
    return З(W, H)


def и(W, H):
    return И(W, H)


def к(W, H):
    return К(W, H)


def л(W, H):
    return f"M 0 0 L {round(W*.4)} {H} H {W} V 0"


def м(W, H):
    return f"M 0 0 V {H} M {W} 0 V {H} M 0 {H} L {W//2} {round(H/2)} L {W} {H}"


def н(W, H):
    m = round(H / 2)
    return f"M 0 0 V {H} M {W} 0 V {H} M 0 {m} H {W}"


def п(W, H):
    return П(W, H)


def т(W, H):
    return f"M 0 {H} H {W} M {W//2} {H} V 0"


def ф(W, H):
    return Ф(W, H)


def ц(W, H):
    return Ц(W, H)


def ч(W, H):
    return Ч(W, H)


def ш(W, H):
    return Ш(W, H)


def щ(W, H):
    return Щ(W, H)


def ъ(W, H):
    return Ъ(W, H)


def ы(W, H):
    return Ы(W, H)


def ь(W, H):
    return b_klein(W, H)


def э(W, H):
    return Э(W, H)


def ю(W, H):
    return f"M 0 0 V {H} M 0 {H//2} H {round(W*.3)} M {round(W*.3)} 0 V {H} O {round(W*.65)} {H//2} {round(W*.35)} {round(H*.4)}"


def я(W, H):
    return Я(W, H)


def ђ(W, H):
    return f"M 0 {H} V 0 M 0 {round(H*0.6)} H {W}"


def ћ(W, H):
    return f"M 0 {H} V 0 M 0 {round(H*0.6)} H {W}"


def љ(W, H):
    return Љ(W, H)


def њ(W, H):
    return Њ(W, H)


def џ(W, H):
    return Џ(W, H)


def ґ(W, H):
    return Ґ(W, H)


def ѣ(W, H):
    return Ѣ(W, H)


def ѳ(W, H):
    return Ѳ(W, H)


def ѵ(W, H):
    return Ѵ(W, H)


def ғ(W, H):
    return Ғ(W, H)


def қ(W, H):
    return Қ(W, H)


def ң(W, H):
    return Ң(W, H)


def ү(W, H):
    return Ү(W, H)


def ұ(W, H):
    return Ұ(W, H)


def ҳ(W, H):
    return Ҳ(W, H)


def ҷ(W, H):
    return Ҷ(W, H)


def ә(W, H):
    return f"M {W} {round(H*0.5)} H 0 AV {W//2} 0 AH {W} {round(H*0.5)} AV {round(W*0.92)} {H} Q {round(W*.3)} {H} {round(W*.1)} {round(H*.85)}"


def ө(W, H):
    return Ө(W, H)


def ҕ(W, H):
    return Ҕ(W, H)


def ҙ(W, H):
    return Ҙ(W, H)


def ҡ(W, H):
    return Ҡ(W, H)


def ҥ(W, H):
    return Ҥ(W, H)


def ҫ(W, H):
    return Ҫ(W, H)


def ҭ(W, H):
    return Ҭ(W, H)


def ҵ(W, H):
    return Ҵ(W, H)


def ҹ(W, H):
    return Ҹ(W, H)


def ҽ(W, H):
    return Ҽ(W, H)


def ӄ(W, H):
    return Ӄ(W, H)


def ӈ(W, H):
    return Ӈ(W, H)


def ӡ(W, H):
    return Ӡ(W, H)


GROSS = {
    "U+0411": (B_gross, 560), "U+0413": (lambda W, H: f"M 0 0 V {H} H {W}", 420),
    "U+0414": (Д, 620), "U+0416": (Ж, 740), "U+0417": (З, 480), "U+0418": (И, 620),
    "U+041A": (К, 580), "U+041B": (Л, 640), "U+041F": (П, 600), "U+0423": (У, 600),
    "U+0424": (Ф, 720), "U+0426": (Ц, 640), "U+0427": (Ч, 560), "U+0428": (Ш, 800),
    "U+0429": (Щ, 860), "U+042A": (Ъ, 600), "U+042B": (Ы, 740), "U+042C": (b_klein, 540),
    "U+042D": (Э, 560), "U+042E": (Ю if False else (lambda W, H: f"M 0 0 V {H} M 0 {H//2} H {round(W*.3)} M {round(W*.3)} 0 V {H} O {round(W*.65)} {H//2} {round(W*.35)} {round(H*.4)}"), 800),
    "U+042F": (Я, 560), "U+0402": (Ђ, 560), "U+0404": (Э, 560), "U+0409": (Љ, 760),
    "U+040A": (Њ, 740), "U+040B": (Ћ, 580), "U+040F": (Џ, 860), "U+0490": (Ґ, 480),
    "U+0462": (Ѣ, 600), "U+0472": (Ѳ, 720), "U+0474": (Ѵ, 640), "U+0492": (Ғ, 420),
    "U+049A": (Қ, 580), "U+04A2": (Ң, 740), "U+04AE": (Ү, 600), "U+04B0": (Ұ, 600),
    "U+04B2": (Ҳ, 640), "U+04B6": (Ҷ, 740), "U+04BA": (Һ, 680), "U+04D8": (Ә, 560),
    "U+04E8": (Ө, 720), "U+0494": (Ҕ, 420), "U+0498": (Ҙ, 740), "U+04A0": (Ҡ, 580),
    "U+04A4": (Ҥ, 740), "U+04AA": (Ҫ, 560), "U+04AC": (Ҭ, 600), "U+04B4": (Ҵ, 640),
    "U+04B8": (Ҹ, 680), "U+04BC": (Ҽ, 560), "U+04C0": (Ӏ, 160), "U+04C3": (Ӄ, 580),
    "U+04C7": (Ӈ, 740), "U+04E0": (Ӡ, 480),
}

KLEIN = {
    "U+0431": (б, 430), "U+0432": (в, 440), "U+0433": (г, 340), "U+0434": (д, 500),
    "U+0436": (ж, 600), "U+0437": (з, 390), "U+0438": (и, 500), "U+043A": (к, 460),
    "U+043B": (л, 510), "U+043C": (м, 640), "U+043D": (н, 470), "U+043F": (п, 480),
    "U+0442": (т, 450), "U+0444": (ф, 580), "U+0446": (ц, 520), "U+0447": (ч, 450),
    "U+0448": (ш, 640), "U+0449": (щ, 690), "U+044A": (ъ, 480), "U+044B": (ы, 590),
    "U+044C": (ь, 430), "U+044D": (э, 450), "U+044E": (ю, 640), "U+044F": (я, 450),
    "U+0452": (ђ, 450), "U+0454": (э, 450), "U+0459": (љ, 610), "U+045A": (њ, 590),
    "U+045B": (ћ, 460), "U+045F": (џ, 690), "U+0491": (ґ, 390), "U+0463": (ѣ, 480),
    "U+0473": (ѳ, 580), "U+0475": (ѵ, 510), "U+0493": (ғ, 340), "U+049B": (қ, 460),
    "U+04A3": (ң, 590), "U+04AF": (ү, 480), "U+04B1": (ұ, 480), "U+04B3": (ҳ, 510),
    "U+04B7": (ҷ, 590), "U+04D9": (ә, 450), "U+04E9": (ө, 580), "U+0495": (ҕ, 340),
    "U+0499": (ҙ, 590), "U+04A1": (ҡ, 460), "U+04A5": (ҥ, 590), "U+04AB": (ҫ, 450),
    "U+04AD": (ҭ, 480), "U+04B5": (ҵ, 510), "U+04B9": (ҹ, 540), "U+04BD": (ҽ, 450),
    "U+04C4": (ӄ, 460), "U+04C8": (ӈ, 590), "U+04E1": (ӡ, 390),
}

Z = {}
for _cp, (_fn, _w) in GROSS.items():
    Z[_cp] = (_w, _fn(_w, 700))
for _cp, (_fn, _w) in KLEIN.items():
    Z[_cp] = (_w, _fn(_w, 520))
