# Author: Moritz
# Zurichtung messen und Kerning berechnen. Eigenes Verfahren: Aus den fertigen
# Umrissen werden Seitenprofile gewonnen (Abstand der Form vom Rand der Dickte
# auf jeder Höhe). Für jedes Paar wird der mittlere Zwischenraum mit dem eines
# Paars aus zwei geraden Stämmen verglichen; die Differenz ist der Kerning-Wert,
# begrenzt durch einen Mindestabstand. Es werden keine fremden Kerning-Daten benutzt.
from .geometrie import kontur_flach
from . import zeichensatz

Y0, Y1, DY = -250, 950, 10
NZ = (Y1 - Y0) // DY + 1


def profil(g, gl):
    """(links, rechts): Abstand der Form vom linken bzw. rechten Rand je Höhe, None ohne Farbe."""
    xmin = [None] * NZ
    xmax = [None] * NZ
    for k in g.aufgeloest(gl):
        pts = kontur_flach(k, 6)
        n = len(pts)
        for i in range(n):
            ax, ay = pts[i]
            bx, by = pts[(i + 1) % n]
            if ay == by:
                continue
            if ay > by:
                ax, ay, bx, by = bx, by, ax, ay
            i0 = int(-(-(ay - Y0) // DY))
            i1 = int((by - Y0) // DY)
            for j in range(max(i0, 0), min(i1, NZ - 1) + 1):
                y = Y0 + j * DY
                x = ax + (bx - ax) * (y - ay) / (by - ay)
                if xmin[j] is None or x < xmin[j]:
                    xmin[j] = x
                if xmax[j] is None or x > xmax[j]:
                    xmax[j] = x
    links = [None if v is None else v for v in xmin]
    rechts = [None if v is None else g.breite - v for v in xmax]
    return links, rechts


def _gedehnt(p, steigung=0.8):
    """Profil ohne Lücken: von jeder Stelle mit Farbe aus öffnet es sich schräg."""
    inf = 1e9
    out = [inf if v is None else v for v in p]
    for i in range(1, len(out)):
        out[i] = min(out[i], out[i - 1] + steigung * DY)
    for i in range(len(out) - 2, -1, -1):
        out[i] = min(out[i], out[i + 1] + steigung * DY)
    return out


class Messung:
    """Seitenprofile aller Glyphen eines Schnitts. Je Glyphe:
    0/1 rohe Profile links/rechts, 2/3 gedehnte Profile, 4/5 erste/letzte Zeile mit Farbe,
    6/7 gedehnte Profile der aufgerichteten Form, 8/9 deren äußerste Kanten, 10/11 Neigung."""

    def __init__(self, gl, namen):
        self.prof = {}
        for n in namen:
            g = gl[n]
            l, r = profil(g, gl)
            belegt = [i for i, v in enumerate(l) if v is not None]
            if not belegt:
                continue
            # Geneigte Zeichen (Kursive) werden für die Formanalyse aufgerichtet, damit die
            # Neigung nicht als Einbuchtung zählt
            tan, y0 = getattr(g, "tan", 0.0), getattr(g, "y0", 0.0)
            if g.komp and not g.konturen:
                # Verbundzeichen erben die Neigung ihres ersten Bausteins
                b = gl[g.komp[0][0]]
                tan, y0 = getattr(b, "tan", 0.0), getattr(b, "y0", 0.0)
            if tan:
                la = [None if v is None else v - (Y0 + i * DY - y0) * tan for i, v in enumerate(l)]
                ra = [None if v is None else v + (Y0 + i * DY - y0) * tan for i, v in enumerate(r)]
            else:
                la, ra = l, r
            self.prof[n] = (l, r, _gedehnt(l), _gedehnt(r), belegt[0], belegt[-1],
                            _gedehnt(la), _gedehnt(ra),
                            min(v for v in la if v is not None), min(v for v in ra if v is not None), tan, y0)

    def teile(self, a, b, tiefe):
        """(mittlerer Kantenabstand, mittlere Einbuchtung) des Paars im gemeinsamen
        Höhenbereich. Einbuchtungen zählen nur, soweit sie nach oben oder unten offen
        sind (gedehnte Profile), und höchstens bis 'tiefe'. Bei unterschiedlich
        geneigten Nachbarn (kursiver Buchstabe neben aufrechtem Satzzeichen) geht der
        Versatz durch die Neigung voll in den Kantenabstand ein."""
        A, B = self.prof[a], self.prof[b]
        i0, i1 = max(A[4], B[4]), min(A[5], B[5])
        if i1 - i0 < 2:
            return None
        ea, eb = A[9], B[8]
        ein = versatz = 0.0
        for i in range(i0, i1 + 1):
            y = Y0 + i * DY
            ein += min(A[7][i] - ea, tiefe) + min(B[6][i] - eb, tiefe)
            versatz += B[10] * (y - B[11]) - A[10] * (y - A[11])
        n = i1 - i0 + 1
        return ea + eb + versatz / n, ein / n

    def soll(self, gerade, f, tiefe):
        """Sollwert: Zwischenraum zweier gerader Stämme (n-n bzw. H-H)."""
        e, c = self.teile(gerade, gerade, tiefe)
        return e + f * c

    def paar(self, a, b, s0, f, mindest, tiefe):
        """Kerning-Wert für das Paar a, b."""
        t = self.teile(a, b, tiefe)
        if t is None:
            return 0.0
        k = s0 - t[0] - f * t[1]
        rae, lbe = self.prof[a][3], self.prof[b][2]
        eng = min(rae[i] + lbe[i] for i in range(NZ))
        if eng + k < mindest:
            k = mindest - eng
        return k

    def hoch(self, name, grenze):
        return Y0 + self.prof[name][5] * DY > grenze


def signatur(messungen, name, seite):
    """Profil-Signatur über alle Master, für die Klassenbildung."""
    out = []
    for m in messungen:
        p = m.prof[name][3 if seite == "r" else 2]
        out.extend(int(round(min(v, 320) / 14.0)) for v in p[1::4])
    return tuple(out)


def _ragt_heraus(messungen, name, basis, seite, rand=45.0):
    """Wahr, wenn ein Akzent seitlich bis nahe an die äußerste Kante des
    Grundbuchstabens (oder darüber hinaus) reicht und dort Raum beansprucht."""
    idx = 3 if seite == "r" else 2
    roh = 1 if seite == "r" else 0
    for m in messungen:
        pa, pb = m.prof[name][idx], m.prof[basis][idx]
        kante = min(v for v in m.prof[basis][roh] if v is not None)
        for x, y in zip(pa, pb):
            if x < y - 12.0 and x < kante + rand:
                return True
    return False


def klassen(messungen, namen, seite, basis_von=None):
    """Fasst Zeichen mit gleichem Seitenprofil zu Klassen zusammen. Akzentbuchstaben
    folgen ihrem Grundbuchstaben, solange der Akzent seitlich nicht herausragt.
    Liefert Name -> Vertreter."""
    eigen = {}
    for n in namen:
        b = basis_von(n) if basis_von else None
        if b and b in namen and not _ragt_heraus(messungen, n, b, seite):
            eigen[n] = b
        else:
            eigen[n] = n
    nach_sig = {}
    for n in namen:
        if eigen[n] == n:
            nach_sig.setdefault(signatur(messungen, n, seite), []).append(n)
    vertreter = {}
    for sig, mitglieder in nach_sig.items():
        for n in mitglieder:
            vertreter[n] = mitglieder[0]
    for n in namen:
        if eigen[n] != n:
            vertreter[n] = vertreter[eigen[n]]
    return vertreter


class Regeln:
    """Einstellungen des Verfahrens für eine Familie."""

    def __init__(self, f=0.55, tiefe=2.0, mindest=0.40, schwelle=14):
        self.f = f                  # Gewicht der Einbuchtungen
        self.tiefe = tiefe          # größte gezählte Einbuchtung, in Vielfachen von 2*sg
        self.mindest = mindest      # Mindestabstand, in Vielfachen von 2*sg
        self.schwelle = schwelle    # kleinere Werte entfallen


def _wert(m, P, regeln, a, b, art, s_klein, s_gross):
    t = regeln.tiefe * 2 * P.sg
    sa = s_gross if art.get(a) in ("V", "z") else s_klein
    sb = s_gross if art.get(b) in ("V", "z") else s_klein
    return m.paar(a, b, (sa + sb) / 2.0, regeln.f, regeln.mindest * 2 * P.sg, t)


def anwenden(g, dl, dr):
    """Verschiebt eine Glyphe um dl und ändert die Nachbreite um dr."""
    g.verschiebe(dl)
    if hasattr(g, "koerper"):
        g.koerper = (g.koerper[0] + dl, g.koerper[1] + dl)
    g.breite += dl + dr


def sollwerte(gl, P, regeln):
    """Sollwerte eines Schnitts: Zwischenraum n-n (Kleinbuchstaben) und H-H (Versalien)."""
    m = Messung(gl, ["n", "H"])
    t = regeln.tiefe * 2 * P.sg
    return m.soll("n", regeln.f, t), m.soll("H", regeln.f, t)


def zurichten(gl, P, regeln, art, nur=None, soll=None, links=("n", "o"), rechts=("n", "o")):
    """Gleicht die Vor- und Nachbreiten der Buchstaben und Ziffern an die Bezugszeichen
    an (n und o für Kleinbuchstaben, H und O für Versalien und Ziffern): Jede Seite wird
    so verschoben, dass sie neben den Bezugszeichen im Mittel keinen Ausgleich braucht.
    Die Korrektur ist begrenzt; den Rest übernimmt das Kerning.
    nur: nur diese Glyphen anpassen (die übrigen dienen als Umgebung).
    soll: fremde Sollwerte (klein, groß) – die Kursive übernimmt die der aufrechten Schrift.
    links/rechts: Bezugszeichen der Kleinbuchstaben, die links bzw. rechts daneben stehen."""
    namen = [n for n in gl if art.get(n) in ("V", "k", "z") and gl[n].konturen]
    m = Messung(gl, namen)
    t = regeln.tiefe * 2 * P.sg
    if soll:
        s_klein, s_gross = soll
    else:
        s_klein = m.soll("n", regeln.f, t)
        s_gross = m.soll("H", regeln.f, t)
    bericht = {}
    fest = set(links) | set(rechts) | {"H", "O"}
    grenze_minus, grenze_plus = -0.32 * P.sg, 0.5 * P.sg
    for n in namen:
        if n in fest or n not in m.prof:
            continue
        if nur is not None and n not in nur:
            continue
        rl, rr = (links, rechts) if art[n] == "k" else (("H", "O"), ("H", "O"))
        dl = sum(_wert(m, P, regeln, r, n, art, s_klein, s_gross) for r in rl) / float(len(rl))
        dr = sum(_wert(m, P, regeln, n, r, art, s_klein, s_gross) for r in rr) / float(len(rr))
        dl = max(grenze_minus, min(grenze_plus, 0.8 * dl))
        dr = max(grenze_minus, min(grenze_plus, 0.8 * dr))
        anwenden(gl[n], dl, dr)
        bericht[n] = (dl, dr)
    return bericht


def berechne(master_gl, master_P, namen, art, regeln, soll_fremd=None):
    """Klassenbasiertes Kerning über alle Master.
    art: Glyphenname -> 'V' Versalie, 'k' Kleinbuchstabe, 'z' Ziffer, 's' Satzzeichen.
    Liefert (gruppen, [kerning je Master], [rohe Werte je Master], vertreter)."""
    namen = [n for n in namen if all(n in gl for gl in master_gl)]
    messungen = [Messung(gl, namen) for gl in master_gl]
    namen = [n for n in namen if all(n in m.prof for m in messungen)]
    def basis_von(n):
        g = master_gl[0][n]
        if g.komp and not g.konturen and g.komp[0][0] in art and art.get(n) in ("V", "k"):
            return g.komp[0][0]
        return None

    v1 = klassen(messungen, namen, "r", basis_von)       # erste Glyphe eines Paars: rechte Seite
    v2 = klassen(messungen, namen, "l", basis_von)       # zweite Glyphe: linke Seite
    k1 = sorted(set(v1.values()), key=namen.index)
    k2 = sorted(set(v2.values()), key=namen.index)
    soll = []
    for m, P in zip(messungen, master_P):
        t = regeln.tiefe * 2 * P.sg
        soll.append((m.soll("n", regeln.f, t), m.soll("H", regeln.f, t)))
    if soll_fremd:
        soll = list(soll_fremd)
    werte = [dict() for _ in master_gl]
    for a in k1:
        for b in k2:
            aa, ab = art.get(a, "s"), art.get(b, "s")
            if aa == "z" and ab == "z":
                continue                      # Ziffern untereinander bleiben ungekernt
            ks = []
            for mi, (m, P) in enumerate(zip(messungen, master_P)):
                k = _wert(m, P, regeln, a, b, art, soll[mi][0], soll[mi][1])
                if k > 0:
                    # Aufweiten nur zurückhaltend, zwischen Satzzeichen gar nicht
                    eng = min(m.prof[a][3][i] + m.prof[b][2][i] for i in range(NZ))
                    if aa == "s" and ab == "s":
                        k = max(0.0, regeln.mindest * 2 * P.sg * 0.8 - eng)
                    elif aa == "s" or ab == "s":
                        k = min(k * 0.5, max(0.0, regeln.mindest * 2 * P.sg * 1.2 - eng))
                    else:
                        k = min(k * 0.5, 0.45 * P.sg)
                else:
                    k = max(k * 0.92, -2.1 * P.sg - 30.0)
                ks.append(k)
            staerke = max(abs(k) for k in ks)
            grenze = regeln.schwelle
            if aa == "s" and ab == "s":
                grenze = regeln.schwelle * 1.8
            elif aa == "k" and ab == "V":
                grenze = regeln.schwelle * 2.2          # Kleinbuchstabe vor Versalie ist selten
            if (a.endswith(".case") and ab not in ("V", "z")) or (b.endswith(".case") and aa not in ("V", "z")):
                continue
            if staerke < grenze:
                continue
            for mi, k in enumerate(ks):
                werte[mi][(a, b)] = int(round(k / 2.0)) * 2
    gruppen = {}
    for v, pre in ((v1, "public.kern1."), (v2, "public.kern2.")):
        mit = {}
        for n in namen:
            mit.setdefault(v[n], []).append(n)
        for rep, ms in mit.items():
            if len(ms) > 1:
                gruppen[pre + rep] = ms
    kern = []
    for w in werte:
        d = {}
        for (a, b), k in w.items():
            ka = "public.kern1." + a if "public.kern1." + a in gruppen else a
            kb = "public.kern2." + b if "public.kern2." + b in gruppen else b
            d[(ka, kb)] = k
        kern.append(d)
    return gruppen, kern, werte, (v1, v2)


def nachschlagen(werte, vertreter, a, b):
    v1, v2 = vertreter
    if a not in v1 or b not in v2:
        return 0
    return werte.get((v1[a], v2[b]), 0)


def glyphenart(gl):
    """Ordnet jede Glyphe für Zurichtung und Kerning ein. Nicht aufgeführte Zeichen
    (Rechenzeichen, Pfeile, Symbole, Tabellenziffern, Akzente) bleiben ohne Kerning."""
    import unicodedata
    art = {}
    satz = set("!\"&'()*,-./:;?[\\]{}¡¿«»·‐‑–—―‘’‚“”„‹›•…")
    for n, g in gl.items():
        if getattr(g, "marke", False):
            continue
        basis, _, suffix = n.partition(".")
        if suffix and suffix.split(".")[-1] in ("tf", "dnom", "numr"):
            continue
        cp = zeichensatz.CODE.get(basis)
        if n == ".notdef" or cp is None or cp in zeichensatz.LEERZEICHEN:
            continue
        ch = chr(cp)
        if suffix and suffix not in ("osf", "zero", "zero.osf", "case", "ss01"):
            continue
        kat = unicodedata.category(ch)
        if ch.isdigit() and cp < 0x80:
            art[n] = "z"
        elif kat == "Lu" and cp not in (0x2126,):
            art[n] = "V"
        elif kat in ("Ll", "Lo") and cp not in (0xAA, 0xBA, 0xB5, 0x3C0):
            art[n] = "k"
        elif ch in satz:
            art[n] = "s"
    return art
