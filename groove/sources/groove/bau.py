# Author: Moritz
# Setzt den gesamten Zeichensatz von Moritz Groove für ein Gewicht zusammen: Moritz Beat (Latein,
# Ziffern, Satzzeichen), die Zeichendateien, Akzentbuchstaben, Kana, Hangul, Han und alle Zeichen,
# die sich aus vorhandenen ergeben (vollbreite Formen, Kreisziffern, römische Zahlen).
import unicodedata

from baukasten import familie, zeichensatz
from baukasten.geometrie import Pfad, Stift
from baukasten.glyphe import Glyphe
from text import formen
from . import buchstaben, hangul
from .han import satz

# Gleiche Form, anderer Codepunkt: zeigt auf die Glyphe von Moritz Beat
def _paare(codes, latein):
    return dict(zip(codes, latein))
GLEICH = {}
GLEICH.update(_paare("АВЕКМНОРСТХЅІЈԚԜ", "ABEKMHOPCTXSIJQW"))
GLEICH.update(_paare("аеорсухѕіјһԛԝ", "aeopcyxsijhqw"))
GLEICH.update(_paare("ΑΒΕΖΗΙΚΜΝΟΡΤΥΧϹϺϳϲ", "ABEZHIKMNOPTYXCMjc"))
GLEICH.update({"ο": "o", "Ɖ": "Ð", "Ʌ": "Λ", "Ӏ": "I", "K": "K", "Å": "Å", "ϴ": "Θ", "Ӕ": "Æ", "ӕ": "æ", "Ʝ": "J", "Ɪ": "I"})
GLEICH.update({chr(0x212A): "K", chr(0x212B): chr(0xC5)})
WEIT = 1000.0
KLEINKANA = dict(zip("ぁぃぅぇぉっゃゅょゎゕゖァィゥェォッャュョヮヵヶㇰㇱㇲㇳㇴㇵㇶㇷㇸㇹㇺㇻㇼㇽㇾㇿ",
                     "あいうえおつやゆよわかけアイウエオツヤユヨワカケクシストヌハヒフヘホムラリルレロ"))
DAKUTEN, HANDAKUTEN = 0x3099, 0x309A


def name(cp):
    return zeichensatz.NAME.get(cp) or ("uni%04X" % cp if cp < 0x10000 else "u%05X" % cp)


def _leer(P, b=WEIT):
    g = Glyphe(P)
    g.breite, g.koerper = b, (0.0, b)
    return g


def _ton(P, g, x, y, halb):
    """Dakuten (zwei Striche) oder Handakuten (Ring) rechts oben."""
    st = Stift(P.hx * 0.80, P.hy * 0.80)
    if halb:
        r = 62
        p = Pfad(x + r, y).bogen(x, y + r, "v", 0.6).bogen(x - r, y, "h", 0.6).bogen(x, y - r, "v", 0.6).bogen(x + r, y, "h", 0.6)
        p.zu = True
        g.strich(p, Stift(P.hx * 0.68, P.hy * 0.68))
    else:
        for d in (0, 1):
            a = x - 62 + d * 112
            b = y + 14 + d * 28
            g.strich(Pfad(a, b + 48).linie(a + 48, b - 52), st)


def kana(P, S, cmap, gl):
    da = [k[0] for k in S.teile if k.endswith(":K")]
    voll = (100.0, -20.0, 900.0, 800.0)
    for k in da:
        g = S.glyphe(P, k + ":K", voll)
        n = name(ord(k))
        gl[n] = g
        cmap[ord(k)] = n
        for t in (DAKUTEN, HANDAKUTEN):
            c = unicodedata.normalize("NFC", k + chr(t))
            if len(c) == 1:
                h = S.glyphe(P, k + ":K", (80.0, -20.0, 800.0, 740.0))
                _ton(P, h, 868, 770, t == HANDAKUTEN)
                gl[name(ord(c))] = h
                cmap[ord(c)] = name(ord(c))
    for a, b in KLEINKANA.items():
        if b in da:
            gl[name(ord(a))] = S.glyphe(P, b + ":K", (210.0, -30.0, 790.0, 560.0))
            cmap[ord(a)] = name(ord(a))
    # halbbreite Katakana
    for cp in range(0xFF65, 0xFFA0):
        z = unicodedata.normalize("NFKC", chr(cp))
        q = KLEINKANA.get(z, z)
        if q in da:
            f = (45.0, -20.0, 455.0, 780.0) if q == z else (75.0, -30.0, 425.0, 560.0)
            g = S.glyphe(P, q + ":K", f)
            g.breite, g.koerper = 500.0, (0.0, 500.0)
            gl[name(cp)] = g
            cmap[cp] = name(cp)


def han(P, S, cmap, gl, liste, fehler):
    for c in liste:
        if ord(c) in cmap:
            continue
        try:
            gl[name(ord(c))] = S.glyphe(P, c)
            cmap[ord(c)] = name(ord(c))
        except (satz.PlanFehler, KeyError, ZeroDivisionError) as e:
            fehler[c] = str(e)


def _einmitten(P, quelle, gl, breite=WEIT, dy=0.0):
    g = _leer(P, breite)
    b = gl[quelle]
    g.komponente(quelle, (breite - b.breite) / 2.0, dy)
    return g


def _reihe(P, namen, gl, eng=0.0):
    g = Glyphe(P)
    x = 0.0
    for n in namen:
        g.komponente(n, x, 0)
        x += gl[n].breite + eng
    g.breite = x - eng
    g.koerper = (0.0, g.breite)
    return g


def _ring(P, g, voll=False):
    st = Stift(P.hx * 0.62, P.hy * 0.66)
    r = 410 - st.hx
    p = Pfad(500 + r, 350).bogen(500, 350 + r, "v", 0.5523).bogen(500 - r, 350, "h", 0.5523) \
        .bogen(500, 350 - r, "v", 0.5523).bogen(500 + r, 350, "h", 0.5523)
    p.zu = True
    g.strich(p, st)


def abgeleitet(P, cmap, gl):
    """Zeichen aus vorhandenen Glyphen: vollbreite Formen, Kreiszeichen, römische Zahlen, Hochstellungen."""
    def setz(cp, g):
        if cp not in cmap:
            gl[name(cp)] = g
            cmap[cp] = name(cp)
    for cp in range(0xFF01, 0xFF5F):
        setz(cp, _einmitten(P, cmap[cp - 0xFEE0], gl))
    for cp, q in {0xFFE0: 0xA2, 0xFFE1: 0xA3, 0xFFE2: 0xAC, 0xFFE3: 0xAF, 0xFFE5: 0xA5, 0xFFE4: 0xA6}.items():
        setz(cp, _einmitten(P, cmap[q], gl))
    # kleine Buchstaben und Ziffern: eigener Bau mit normaler Strichstärke
    klein = {}
    rez = familie.rezepte(formen)

    def kl(ch, m, sf):
        k = (ch, m, sf)
        if k not in klein:
            n = name(ord(ch))
            klein[k] = familie._rufe(rez[n], formen.Param(P.gewicht, m, sf), rez) if n in rez else None
        return klein[k]

    def satzklein(g, text, m, sf, cx, y):
        teile = [kl(c, m, sf) for c in text]
        if any(t is None for t in teile):
            return None
        b = sum(t.breite for t in teile)
        x = cx - b / 2.0
        for t in teile:
            g.einfuegen(t, x, y)
            x += t.breite
        return g
    kreis = {0x2460 + i: str(i + 1) for i in range(20)}
    kreis.update({0x24B6 + i: chr(65 + i) for i in range(26)})
    kreis.update({0x24D0 + i: chr(97 + i) for i in range(26)})
    kreis[0x24EA] = "0"
    for cp, t in kreis.items():
        m = 0.62 if len(t) == 1 else 0.46
        g = _leer(P)
        _ring(P, g)
        h = 520 if t.islower() else 700
        if satzklein(g, t, m, 0.74 if len(t) == 1 else 0.62, 500, 350 - h * m / 2.0):
            setz(cp, g)
    for i in range(20):                                   # ⑴ ⒈
        g = _leer(P)
        setz(0x2474 + i, satzklein(g, "(%d)" % (i + 1), 0.86 if i < 9 else 0.66, 0.92 if i < 9 else 0.8, 500, 30))
        setz(0x2488 + i, satzklein(_leer(P), "%d." % (i + 1), 0.95 if i < 9 else 0.80, 1.0, 500, 0))
    for i in range(26):
        setz(0x249C + i, satzklein(_leer(P), "(%s)" % chr(97 + i), 0.86, 0.92, 500, 30))
    for cp, t in ((0x5F0, "וו"), (0x5F1, "וי"), (0x5F2, "יי")):
        if ord(t[0]) in cmap:
            setz(cp, _reihe(P, [cmap[ord(c)] for c in reversed(t)], gl))
    for cp in list(range(0x2160, 0x2180)):
        t = unicodedata.normalize("NFKC", chr(cp))
        setz(cp, _reihe(P, [cmap[ord(c)] for c in t], gl, -P.sg * (0.7 if t.isupper() else 0.5)))
    # Hoch- und Tiefstellungen nach Unicode-Zerlegung
    schwa = [q for q in buchstaben.module(["latein"])][0].glyphe(formen.Param(min(700.0, P.gewicht * 1.35)), "U+0259")
    from baukasten.geometrie import kontur_abbilden
    g = Glyphe(P)
    g.konturen = [kontur_abbilden(k, lambda p: (p[0] * 0.6, p[1] * 0.6 - 130.0)) for k in schwa.konturen]
    g.breite, g.koerper = schwa.breite * 0.6, (0.0, schwa.breite * 0.6)
    setz(0x2094, g)
    for a, b in ((0x2B0, 0x2BF), (0x2E0, 0x2E5), (0x1D2C, 0x1D6B), (0x2070, 0x209D), (0x1D78, 0x1D79), (0x2C7C, 0x2C7E)):
        for cp in range(a, b):
            d = unicodedata.decomposition(chr(cp)).split()
            if len(d) == 2 and d[0] in ("<super>", "<sub>"):
                k = kl(chr(int(d[1], 16)), 0.60, 0.72)
                if k:
                    g = Glyphe(P)
                    g.einfuegen(k, 0, 290 if d[0] == "<super>" else -130)
                    g.breite, g.koerper = k.breite, (0.0, k.breite)
                    setz(cp, g)
    # Buchstabenähnliche Zeichen und Zusammensetzungen, die sich als Reihe setzen lassen
    for cp in [0x2100, 0x2101, 0x2103, 0x2105, 0x2106, 0x2109, 0x2120, 0x2121, 0x213B, 0x20A8, 0x2025, 0x2047, 0x2048, 0x2049,
               0x203C, 0x2036, 0x2034, 0x2057, 0x2A74, 0x2A75, 0x2A76, 0x01C4, 0x01C5, 0x01C6, 0x01C7, 0x01C8, 0x01C9, 0x01CA, 0x01CB,
               0x01CC, 0x01F1, 0x01F2, 0x01F3, 0xFB00, 0xFB01, 0xFB02, 0xFB03, 0xFB04, 0xFB06] + list(range(0x3371, 0x3377)) \
            + list(range(0x3380, 0x33E0)) + [0x32CC, 0x32CD, 0x32CE, 0x32CF, 0x33FF]:
        t = unicodedata.normalize("NFKC", chr(cp)).replace("\u2044", "/").translate({0x3BC: 0xB5, 0x3A9: 0x2126, 0x2215: 0x2F})
        ns = [cmap.get(ord(c)) for c in t]
        if any(n is None or n not in gl for n in ns):
            continue
        if cp >= 0x3000:
            m = min(0.92, 900.0 / max(1.0, sum(gl[n].breite for n in ns)))
            g = satzklein(_leer(P), t, round(m, 3), min(1.0, m * 1.15), 500, 350 - 350 * m) if len(t) <= 7 else None
            if g:
                setz(cp, g)
        else:
            setz(cp, _reihe(P, ns, gl))
    for a, z in ((0x2150, "1/7"), (0x2151, "1/9"), (0x2152, "1/10"), (0x2155, "1/5"), (0x2156, "2/5"), (0x2157, "3/5"), (0x2158, "4/5"),
                 (0x2159, "1/6"), (0x215A, "5/6"), (0x215B, "1/8"), (0x215C, "3/8"), (0x215D, "5/8"), (0x215E, "7/8"), (0x215F, "1/"),
                 (0x2189, "0/3")):
        o, u = z.split("/")
        ziff = lambda s, art: [familie.ZIFFERN[int(c)] + art for c in s]
        setz(a, _reihe(P, ziff(o, ".numr") + ["fraction"] + ziff(u, ".dnom"), gl))
    # Leerräume
    for cp, b in {0x2000: 500, 0x2001: 1000, 0x2004: 333, 0x2005: 250, 0x2006: 167, 0x2008: 0, 0x205F: 222, 0x3000: 1000,
                  0x200C: 0, 0x200D: 0, 0x200E: 0, 0x200F: 0, 0x2060: 0, 0xFEFF: 0}.items():
        g = _leer(P, float(b) if cp != 0x2008 else gl["period"].breite)
        setz(cp, g)


def gedreht_und_kapitaelchen(P, cmap, gl):
    """Um 180 Grad gedrehte Buchstaben und Kapitälchen der Lautschrift, aus den Rezepten von Moritz Beat."""
    from baukasten.geometrie import kontur_abbilden
    for c, q, h in (("ɐ", "a", 520), ("ɔ", "c", 520), ("ǝ", "e", 520), ("ɥ", "h", 540), ("ɹ", "r", 520), ("ʇ", "t", 520), ("ʌ", "v", 520),
                    ("ʍ", "w", 520), ("ʎ", "y", 520), ("ʞ", "k", 540), ("Ɔ", "C", 700), ("Ǝ", "E", 700), ("Ɐ", "A", 700),
                    ("ᴉ", "i", 520), ("ᵷ", "g", 520), ("⅄", "Y", 700), ("⅁", "G", 700)):
        if ord(c) in cmap:
            continue
        b = gl[cmap[ord(q)]]
        g = Glyphe(P)
        f = lambda p, b=b, h=h: (b.breite - p[0], h - p[1])
        g.konturen = [kontur_abbilden(k, f) for k in b.aufgeloest(gl)]
        g.breite, g.koerper = b.breite, (0.0, b.breite)
        gl[name(ord(c))] = g
        cmap[ord(c)] = name(ord(c))
    rez = familie.rezepte(formen)
    Pk = formen.Param(P.gewicht, 520 / 700.0, 0.92)
    for c, q in zip("ʙɢʜɪʟɴʀʏᴀᴄᴅᴇᴊᴋᴍᴏᴘᴛᴜᴠᴡᴢꜰꜱ", "BGHILNRYACDEJKMOPTUVWZFS"):
        if ord(c) not in cmap:
            gl[name(ord(c))] = familie._rufe(rez[q], Pk, rez)
            cmap[ord(c)] = name(ord(c))
    if ord("ʀ") in cmap:                                      # ʁ: gespiegelt an der Waagerechten
        from baukasten.geometrie import kontur_umkehren
        b = gl[cmap[ord("ʀ")]]
        g = Glyphe(P)
        g.konturen = [kontur_umkehren(kontur_abbilden(k, lambda p: (p[0], 520 - p[1]))) for k in b.konturen]
        g.breite, g.koerper = b.breite, (0.0, b.breite)
        gl[name(ord("ʁ"))] = g
        cmap[ord("ʁ")] = name(ord("ʁ"))


def _wo(g, an, P, basis):
    """Anker eines Grundzeichens, notfalls aus den Umrissen."""
    if an in g.anker:
        return g.anker[an]
    k = getattr(g, "koerper", (0.0, g.breite))
    gr = g.grenzen(basis)
    m = (k[0] + k[1]) / 2.0
    if gr is None:
        return (m, P.xh if an == "top" else 0.0)
    if an == "horn":                                          # Horn von ơ ư: rechte obere Schulter
        return (gr[2] - P.hx * (1.0 if gr[3] < P.xh + 5 else 2.2), gr[3] - P.hy)
    if an == "mitte":
        return (m, (gr[1] + gr[3]) / 2.0)
    if an == "top":
        y = max(gr[3], P.xh)
        y = min((P.xh, P.cap, P.asc), key=lambda h: abs(h - y)) if y < P.asc + 40 else y
        return (m, y)
    return (m, min(0.0, gr[1]))


def zusammengesetzt(P, cmap, gl):
    """Alle Buchstaben mit kanonischer Zerlegung, deren Teile vorhanden sind."""
    n = 0
    for a, b in ((0x00C0, 0x0250), (0x0370, 0x0530), (0x0600, 0x0700), (0x1E00, 0x2000), (0x0958, 0x0960), (0x09DC, 0x09E0),
                 (0xFB1D, 0xFB50), (0x226E, 0x22F0), (0xFB1D, 0xFB50), (0x2204, 0x2245), (0x0300, 0x0346), (0x2000, 0x2002), (0x0929, 0x0935)):
        for cp in range(a, b):
            if cp in cmap:
                continue
            d = unicodedata.normalize("NFD", chr(cp))
            if len(d) < 2 and unicodedata.decomposition(chr(cp)) and not unicodedata.decomposition(chr(cp)).startswith("<"):
                if ord(d) in cmap:
                    cmap[cp] = cmap[ord(d)]
                    n += 1
                continue
            if len(d) < 2 or any(ord(c) not in cmap for c in d):
                continue
            bn = cmap[ord(d[0])]
            if d[0] in "iі" and any(unicodedata.combining(c) == 230 for c in d[1:]):
                bn = "dotlessi"
            g = Glyphe(P)
            basis = gl[bn]
            g.komponente(bn, 0, 0)
            g.breite, g.koerper = basis.breite, getattr(basis, "koerper", (0.0, basis.breite))
            g.anker = dict(basis.anker)
            hoch = basis.grenzen(gl)
            gross = not getattr(basis, "marke", False) and (d[0].isupper() or bool(hoch and hoch[3] > P.cap - 60))
            ok = True
            for c in d[1:]:
                mn = cmap[ord(c)]
                if gross and mn + ".case" in gl:
                    mn += ".case"
                m = gl[mn]
                an = next((x for x in ("top", "bottom", "ogonek", "horn", "mitte") if "_" + x in m.anker), None)
                if an is None:
                    ok = False
                    break
                x, y = _wo(g, an, P, gl) if an != "ogonek" else g.anker.get("ogonek", _wo(g, "bottom", P, gl))
                mx, my = m.anker["_" + an]
                g.komponente(mn, x - mx, y - my)
                if an in m.anker:
                    g.anker[an] = (x - mx + m.anker[an][0], y - my + m.anker[an][1])
            if ok:
                gl[name(cp)] = g
                cmap[cp] = name(cp)
                n += 1
    return n


def _schere(g, P, grad=10.0):
    """Um grad geneigte Fassung (nur für die mathematischen Kursivalphabete)."""
    import math
    from baukasten.geometrie import kontur_abbilden
    t = math.tan(math.radians(grad))
    f = lambda p: (p[0] + (p[1] - 260.0) * t, p[1])
    h = Glyphe(P)
    h.konturen = [kontur_abbilden(k, f) for k in g]
    return h


def mathealphabete(P, cmap, gl):
    """Mathematische Alphabete U+1D400 ff.: fett = drei Stufen kräftiger (höchstens Bold), kursiv = geneigt,
    dicktengleich = in eine Zelle von 600 gesetzt. Doppelstrich und Schreibschrift sind gezeichnet (symbole3)."""
    from baukasten.geometrie import kontur_abbilden
    Pf = formen.Param(min(700.0, P.gewicht + 300.0))
    fett = familie.baue(formen, Pf.gewicht)
    Sch = {s.name: s for s in buchstaben.module()}

    def quelle(c, PP, G):
        """Aufrechte Umrisse und Breite eines Zeichens im gewünschten Gewicht."""
        cp = ord(c)
        c2 = GLEICH.get(c)
        if cp in zeichensatz.NAME and zeichensatz.NAME[cp] in G and not 0x370 <= cp <= 0x3FF:
            g = G[zeichensatz.NAME[cp]]
            return g.aufgeloest(G), g.breite
        if c2 and ord(c2) in zeichensatz.NAME:
            g = G[zeichensatz.NAME[ord(c2)]]
            return g.aufgeloest(G), g.breite
        for n in ("a_leitung", "griechisch", "symbole", "latein"):
            k = "U+%04X" % cp
            if n in Sch and k in Sch[n].Z:
                g = Sch[n].glyphe(PP, k)
                return g.konturen, g.breite
        return None

    def setz(cp, c, f, k, mono=False):
        if cp in cmap or unicodedata.category(chr(cp)) == "Cn":
            return
        q = quelle(c, Pf if f else P, fett if f else gl)
        if not q:
            return
        kon, b = q
        if mono:
            z = min(1.0, 560.0 / b)
            kon = [kontur_abbilden(x, lambda p: (p[0] * z + (600.0 - b * z) / 2.0, p[1])) for x in kon]
            b = 600.0
        g = _schere(kon, P) if k else Glyphe(P)
        if not k:
            g.konturen = list(kon)
        g.breite, g.koerper = b, (0.0, b)
        gl[name(cp)] = g
        cmap[cp] = name(cp)
    LAT = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    for a, f, k, m in ((0x1D400, 1, 0, 0), (0x1D434, 0, 1, 0), (0x1D468, 1, 1, 0), (0x1D5A0, 0, 0, 0), (0x1D5D4, 1, 0, 0), (0x1D608, 0, 1, 0), (0x1D63C, 1, 1, 0), (0x1D670, 0, 0, 1)):
        for i, c in enumerate(LAT):
            setz(a + i, c, f, k, m)
    setz(0x1D6A4, "ı", 0, 1)
    setz(0x1D6A5, "ȷ", 0, 1)
    GR = "ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡϴΣΤΥΦΧΨΩ∇αβγδεζηθικλμνξοπρςστυφχψω∂ϵϑϰϕϱϖ"
    for a, f, k in ((0x1D6A8, 1, 0), (0x1D6E2, 0, 1), (0x1D71C, 1, 1), (0x1D756, 1, 0), (0x1D790, 1, 1)):
        for i, c in enumerate(GR):
            setz(a + i, c, f, k)
    for a, f, m in ((0x1D7CE, 1, 0), (0x1D7E2, 0, 0), (0x1D7EC, 1, 0), (0x1D7F6, 0, 1)):
        for i in range(10):
            setz(a + i, "0123456789"[i], f, 0, m)


def weitere(P, S, cmap, gl):
    """Präsentationsformen, senkrechte und kleine Satzzeichen, CJK im Kreis, Katakana-Quadrate, Koptisch."""
    from baukasten.geometrie import kontur_abbilden

    def setz(cp, g):
        if g is not None and cp not in cmap:
            gl[name(cp)] = g
            cmap[cp] = name(cp)
    FORMEN = {"<isolated>": "", "<initial>": ".init", "<medial>": ".medi", "<final>": ".fina"}
    LAM = {0x622: "lamalefmadda", 0x623: "lamalefhamza", 0x625: "lamalefhamzaunten", 0x627: "lamalef"}
    for a, b in ((0xFB50, 0xFE00), (0xFE70, 0xFEFD)):
        for cp in range(a, b):
            d = unicodedata.decomposition(chr(cp)).split()
            if cp in cmap or not d or d[0] not in FORMEN:
                continue
            q = [int(x, 16) for x in d[1:]]
            n = None
            if len(q) == 1:
                n = "uni%04X%s" % (q[0], FORMEN[d[0]])
                if n not in gl and not FORMEN[d[0]]:
                    n = cmap.get(q[0])
            elif len(q) == 2 and q[0] == 0x644 and q[1] in LAM:
                n = LAM[q[1]] + FORMEN[d[0]]
            if n in gl:
                cmap[cp] = n
    # senkrechte Formen: Klammern und Striche um 90 Grad gedreht, im Geviert
    dreh = lambda p: (120.0 + p[1], 870.0 - p[0])
    for cp in range(0xFE30, 0xFE49):
        q = [int(x, 16) for x in unicodedata.decomposition(chr(cp)).split()[1:]]
        voll = {0x28: 0xFF08, 0x29: 0xFF09, 0x7B: 0xFF5B, 0x7D: 0xFF5D, 0x5B: 0xFF3B, 0x5D: 0xFF3D}
        if q and (voll.get(q[0], q[0]) in cmap):
            b = gl[cmap[voll.get(q[0], q[0])]]
            off = (1000.0 - b.breite) / 2.0
            g = _leer(P)
            g.konturen = [kontur_abbilden(k, lambda p: dreh((p[0] + off, p[1]))) for k in b.aufgeloest(gl)]
            setz(cp, g)
    for a, q in ((0xFE49, 0x203E), (0xFE4A, 0x203E), (0xFE4B, 0x203E), (0xFE4C, 0x203E), (0xFE4D, 0x5F), (0xFE4E, 0x5F), (0xFE4F, 0x5F)):
        setz(a, _einmitten(P, cmap[q], gl))
    for cp in range(0xFE50, 0xFE6C):
        q = unicodedata.decomposition(chr(cp)).split()
        if len(q) == 2 and int(q[1], 16) in cmap:
            b = gl[cmap[int(q[1], 16)]]
            z = 0.72 if b.breite < 900 else 0.62
            g = _leer(P)
            g.konturen = [kontur_abbilden(k, lambda p: (500.0 + (p[0] - b.breite / 2.0) * z, p[1] * z + 40.0)) for k in b.aufgeloest(gl)]
            setz(cp, g)

    def cjk(g, text, x0, y0, x1, y1):
        n = len(text)
        sp = n if n < 3 else (2 if n < 5 else 3)
        ze = -(-n // sp)
        bw, bh = (x1 - x0) / sp, (y1 - y0) / ze
        for i, c in enumerate(text):
            r, s_ = divmod(i, sp)
            f = (x0 + s_ * bw + 16, y1 - (r + 1) * bh + 16, x0 + (s_ + 1) * bw - 16, y1 - r * bh - 16)
            ton = unicodedata.normalize("NFD", c)
            k = ton[0]
            klein = KLEINKANA.get(k)
            if (klein or k) + ":K" in S.teile:
                ff = f if not klein else (f[0] + bw * 0.15, f[1], f[2] - bw * 0.05, f[3] - bh * 0.35)
                h = S.glyphe(P, (klein or k) + ":K", ff)
                g.konturen.extend(h.konturen)
                if len(ton) > 1:
                    x, y = f[2] - 10, f[3] - 20
                    if ton[1] == chr(HANDAKUTEN):
                        g.flaeche(P.punkt(x, y - 40, 70))
                    else:
                        for d in (0, 1):
                            g.strich(Pfad(x - 40 + d * 45, y + 10).linie(x - 15 + d * 45, y - 45), Stift(P.hx * 0.5, P.hy * 0.5))
            elif 0x3130 < ord(k) < 0x3190 or 0x1100 <= ord(k) < 0x1200 or 0xAC00 <= ord(c) < 0xD7A4:
                q = cmap.get(ord(unicodedata.normalize("NFC", text))) if 0xAC00 <= ord(unicodedata.normalize("NFC", text)[0]) < 0xD7A4 else None
                return None
            else:
                try:
                    g.konturen.extend(S.glyphe(P, c, f).konturen)
                except (satz.PlanFehler, KeyError):
                    return None
        return g
    for cp in list(range(0x3220, 0x3244)) + list(range(0x3280, 0x32CC)) + list(range(0x32D0, 0x3358)) + list(range(0x337B, 0x3380)) + [0x32FF] + list(range(0x3358, 0x3371)) + list(range(0x33E0, 0x33FF)):
        if cp in cmap or unicodedata.category(chr(cp)) == "Cn":
            continue
        d = unicodedata.decomposition(chr(cp)).split()
        if not d:
            continue
        t = unicodedata.normalize("NFC", "".join(chr(int(x, 16)) for x in d[1:]))
        g = _leer(P)
        ziff = "".join(c for c in t if c.isdigit())
        if ziff and ziff == t:                                     # Zahlen 21 bis 50 im Kreis
            _ring(P, g)
            teile = [familie._rufe(familie.rezepte(formen)[name(ord(c))], formen.Param(P.gewicht, 0.46, 0.62), familie.rezepte(formen)) for c in t]
            x = 500.0 - sum(q.breite for q in teile) / 2.0
            for q in teile:
                g.einfuegen(q, x, 350 - 161)
                x += q.breite
        elif ziff:                                                 # 1月, 1日, 0点
            rest = t[len(ziff):]
            x = 40.0
            for c in ziff:
                b = familie._rufe(familie.rezepte(formen)[name(ord(c))], formen.Param(P.gewicht, 0.80, 0.8), familie.rezepte(formen))
                zz = min(1.0, 270.0 / b.breite) if len(ziff) > 1 else 1.0
                g.konturen.extend(kontur_abbilden(k, lambda p: (p[0] * zz + x, p[1] + 80.0)) for k in b.konturen)
                x += b.breite * zz
            g = cjk(g, rest, min(x, 560.0), 20, 970, 720)
        elif d[0] == "<circle>":
            _ring(P, g)
            g = cjk(g, t, 235, 90, 765, 610)
        elif t[0] == "(":
            for c, x in (("(", 0.0), (")", 1000.0 - gl["parenright"].breite)):
                g.komponente(cmap[ord(c)], x, 0)
            h = cjk(_leer(P), t[1:-1], 240, 60, 760, 640)
            if h is None:
                continue
            for n_, x, y in g.komp:
                h.einfuegen(gl[n_], x, y)
            g = h
        else:
            g = cjk(g, t, 30, -80, 970, 830)
        setz(cp, g)
    # Hangul im Kreis und in Klammern: aus den Jamo
    for a, kreis in ((0x3200, False), (0x3260, True)):
        for i in range(28):
            cp = a + i
            d = [int(x, 16) for x in unicodedata.decomposition(chr(cp)).split()[1:]]
            d = [x for x in d if x not in (0x28, 0x29)]
            t = unicodedata.normalize("NFC", "".join(map(chr, d)))
            if 0x1100 <= ord(t[0]) <= 0x1112:
                t = hangul.L[ord(t[0]) - 0x1100]
            q = cmap.get(ord(t[0]))
            if not q or len(t) != 1:
                continue
            g = _leer(P)
            if kreis:
                _ring(P, g)
            else:
                g.einfuegen(gl["parenleft"], 0, 0)
                g.einfuegen(gl["parenright"], 1000.0 - gl["parenright"].breite, 0)
            z = 0.55
            g.konturen.extend(kontur_abbilden(k, lambda p: (500 + (p[0] - 500) * z, 350 + (p[1] - 380) * z)) for k in gl[q].aufgeloest(gl))
            setz(cp, g)
    # kleine Buchstaben über der Zeile (Kirchenslawisch, mittelalterliches Latein): verkleinert aus kräftigerem Schnitt
    Pz = formen.Param(min(700.0, P.gewicht * 1.6))
    gross = familie.baue(formen, Pz.gewicht)
    Schr = {x.name: x for x in buchstaben.module()}
    for a, t in ((0x2DE0, "бвгджзклмнопрстхцчшщѳ"), (0x2DF6, "аеђ"), (0x363, "aeioucdhmrtvx")):
        for i, c in enumerate(t):
            lat = GLEICH.get(c, c)
            if ord(lat) in zeichensatz.NAME and zeichensatz.NAME[ord(lat)] in gross:
                b = gross[zeichensatz.NAME[ord(lat)]]
                kon, br = b.aufgeloest(gross), b.breite
            else:
                k = "U+%04X" % ord(c)
                m_ = next((x for x in ("a_leitung", "b_kyrillisch", "kyrillisch") if k in Schr[x].Z), None)
                if not m_:
                    continue
                b = Schr[m_].glyphe(Pz, k)
                kon, br = b.konturen, b.breite
            g = Glyphe(P)
            g.konturen = [kontur_abbilden(x, lambda p: ((p[0] - br / 2.0) * 0.42, 580.0 + p[1] * 0.42)) for x in kon]
            g.breite, g.marke = 0.0, True
            g.anker = {"_top": (0.0, P.xh), "top": (0.0, 830.0)}
            setz(a + i, g)
    # Koptisch: griechische Grundformen, eigene Buchstaben stehen in zeichen/afrika.py
    Pk = formen.Param(min(700.0, P.gewicht * 1.35))
    kleing = familie.baue(formen, Pk.gewicht)
    Sch = {s.name: s for s in buchstaben.module()}
    for i, q in enumerate("ΑΒΓΔΕ ΖΗΘΙΚΛΜΝΞΟΠΡϹΤΥΦΧΨΩ"):          # Großform = griechisch, Kleinform = verkleinerte Großform
        gr, kn = 0x2C80 + 2 * i, 0x2C81 + 2 * i
        if q == " " or ord(q) not in cmap:
            continue
        cmap.setdefault(gr, cmap[ord(q)])
        lat = GLEICH.get(q)
        if lat:
            b = kleing[zeichensatz.NAME[ord(lat)]]
            kon, br = b.aufgeloest(kleing), b.breite
        else:
            k = "U+%04X" % ord(q)
            b = Sch["a_leitung" if k in Sch["a_leitung"].Z else "griechisch"].glyphe(Pk, k)
            kon, br = b.konturen, b.breite
        g = Glyphe(P)
        g.konturen = [kontur_abbilden(x, lambda p: (p[0] * 0.743, p[1] * 0.743)) for x in kon]
        g.breite, g.koerper = br * 0.743, (0.0, br * 0.743)
        setz(kn, g)


def baue(gewicht, mit_han=True, mit_hangul=True):
    """Liefert (Glyphen, cmap, Fehler)."""
    P = formen.Param(gewicht)
    gl = familie.baue(formen, gewicht)
    cmap = {cp: n for cp, n in zeichensatz.NAME.items() if n in gl}
    cmap[0x3A9], cmap[0x394], cmap[0x3BC] = cmap[0x2126], cmap[0x2206], cmap[0xB5]
    fehler = {}
    for s in buchstaben.module():
        if s.name == "probe":
            continue
        for k in s.Z:
            n = k
            if k.startswith("U+"):
                cp = int(k[2:], 16)
                if cp in cmap and cp not in (0x3A9, 0x394, 0x3BC):
                    continue
                n = "gr%04X" % cp if name(cp) in gl else name(cp)
                cmap[cp] = n
            if len(s.Z[k]) > 2 and "reihe" in s.Z[k][2]:        # Verbund aus fertigen Buchstaben
                gl[n] = ("reihe", s.Z[k][2]["reihe"])
                continue
            gl[n] = s.glyphe(P, k)
    for a, b in GLEICH.items():
        if ord(a) not in cmap and ord(b) in cmap:
            cmap[ord(a)] = cmap[ord(b)]
    for n, g in list(gl.items()):
        if isinstance(g, tuple):
            gl[n] = _reihe(P, [cmap[ord(c)] for c in g[1]], gl, -P.sg * 0.8)
    gedreht_und_kapitaelchen(P, cmap, gl)
    S = satz.Satz()
    for f in S.fehler:
        fehler[f] = "Teil"
    for n in [n for n in gl if n.startswith("uni09") and len(n) == 7 and 0x915 <= int(n[3:], 16) <= 0x939]:
        b = gl[n]                                             # Konsonant + ra: Rakar-Strich am Stamm
        g = Glyphe(P)
        g.komponente(n, 0, 0)
        x = b.koerper[1] - 100 if n + ".half" in gl else (b.koerper[0] + b.koerper[1]) / 2.0
        g.komponente("rakar", x, 0)
        g.breite, g.koerper, g.anker = b.breite, b.koerper, dict(b.anker)
        gl[n + ".ra"] = g
    if "shra.deva" in gl:
        gl["uni0936.ra"] = gl["shra.deva"]
    zusammengesetzt(P, cmap, gl)
    abgeleitet(P, cmap, gl)
    kana(P, S, cmap, gl)
    if mit_hangul:
        komp, silben, einzel = hangul.baue(P)
        gl.update(komp)
        for d in (silben, einzel):
            for cp, g in d.items():
                gl[name(cp)] = g
                cmap[cp] = name(cp)
    if mit_han:
        import json
        import os
        with open(os.path.join(os.path.dirname(satz.__file__), "fakten.json"), encoding="utf8") as f:
            u = json.load(f)["umfang"]
        han(P, S, cmap, gl, u, fehler)
    mathealphabete(P, cmap, gl)
    if mit_han and mit_hangul:
        weitere(P, S, cmap, gl)
    return gl, cmap, fehler
