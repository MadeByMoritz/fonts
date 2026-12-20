#!/usr/bin/env python3
# Author: Moritz
# Erzeugt alle Vorschauen aus den fertigen Font-Dateien in fonts/ttf:
#   svg/<familie>/<Schnitt>/uniXXXX.svg     ein SVG je Zeichen (Grundlinie bei y=0, Breite = Dickte)
#   specimen/...                            Übersichtsblätter als SVG und PNG, dunkel und hell
#   specimen/uebersicht-*.png               alle Glyphen aller Schnitte nebeneinander (je Familie und gesamt)
#   specimen/schriftprobe.html              anklickbare Schriftprobe: je Zeichen eine Zeile je Schrift, alle Schnitte
#   specimen/kopf-*.svg                     die Namen aller Schriften, jeder in seiner Schrift (Kopf des README)
# Alle SVGs enthalten nur Pfade, keinen Text. Gesetzt wird mit HarfBuzz (Kerning, Features).
#
#   python3 scripts/specimen.py             alles
#   python3 scripts/specimen.py display     nur eine Familie
import os
import shutil
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.normpath(os.path.join(HIER, ".."))
sys.path.insert(0, os.path.join(WURZEL, "sources"))

import uharfbuzz as hb                                  # noqa: E402
from fontTools.ttLib import TTFont                      # noqa: E402
from fontTools.pens.svgPathPen import SVGPathPen        # noqa: E402

import config                                           # noqa: E402
from baukasten import zeichensatz, namen                # noqa: E402

TTF = os.path.join(WURZEL, "fonts", "ttf")
SPEC = os.path.join(WURZEL, "specimen")
OBEN, UNTEN = 950, -250

DUNKEL = dict(name="dunkel", hg="#0B0B0F", vg="#FFFFFF", leise="#8A8A99", akzent="#F37B96", linie="#2A2A35")
HELL = dict(name="hell", hg="#FFFFFF", vg="#0B0B0F", leise="#6B6B78", akzent="#7B4DFF", linie="#DDDDE4")
THEMEN = (DUNKEL, HELL)

TESTTEXTE = [
    "Falsches Üben von Xylophonmusik quält jeden größeren Zwerg",
    "Zwölf Boxkämpfer jagen Viktor quer über den großen Sylter Deich",
    "HAMBURGEFONSTIV hamburgefonstiv",
    "Il1| O0Q B8 S5 rn m cl d",
    "0123456789",
    "AVATAR To Ty We Yo LT",
    "„Gänsefüßchen“ – ‚einfach‘ … ™ © ® @",
    "hallo@moritzsoft.de",
]
ABSATZ_SERIF = (config.SERIF_NAME + " ist die Serifenschrift für Lesetexte: Bücher, Artikel, Briefe. Serifen, Tropfen "
                "und der Wechsel von kräftigen und feinen Strichen führen das Auge durch die Zeile. Ziffern wie 0123456789 "
                "stehen ruhig, „rn“ bleibt kein „m“ und Il1| unterscheiden sich. Preise ab 12,50 € (≈ 14 $).")
ABSATZ = (config.TEXT_NAME + " ist die Schrift für Fließtext und Oberflächen. Sie soll bei kleinen Größen sauber "
          "lesbar bleiben: „rn“ darf nicht wie „m“ aussehen, „cl“ nicht wie „d“, und Il1| müssen sich "
          "unterscheiden. Ziffern wie 0123456789 stehen ruhig in der Zeile – auch in Tabellen. "
          "Fragen an hallo@moritzsoft.de, Preise ab 12,50 € (≈ 14 $).")

# Marken aus dem Styleguide (Farben laut Auftrag)
MARKEN = [
    dict(name="Made by Moritz", hg="#0B0B10", vg="#F4F2EE", akzent="#7B4DFF", akzent2="#FF3D81",
         titel="Made by Moritz", zeilen=["Dachmarke, persönliche Projekte, GitHub.", "Bunt: Violett, Pink, Gelb, Blau."]),
    dict(name="Moritzsoft", hg="#0E0E12", vg="#FFFFFF", akzent="#8C52FF", akzent2="#FF914D",
         titel="Moritzsoft", zeilen=["Software und Websites.", "Dunkel, Verlauf von Violett nach Orange."]),
    dict(name="LayerNX", hg="#0B0B0F", vg="#FFFFFF", akzent="#552FFB", akzent2="#552FFB",
         titel="LayerNX", zeilen=["Infrastruktur, Dienste, Panels.", "Flach, dunkel, ein Akzent in Lila."]),
    dict(name="MoritzLabs", hg="#FFFFFF", vg="#0B0B0F", akzent="#F37B96", akzent2="#F37B96",
         titel="MoritzLabs", zeilen=["Öffentliche Dienste: NTP, Network Info.", "Weiß mit Pink, technisch, präzise."]),
    dict(name="343.im", hg="#EEF9FB", vg="#14151A", akzent="#00B8D9", akzent2="#FF4D3D",
         titel="343.im", zeilen=["Link-Shortener.", "Türkis und Koralle, rund und weich."]),
]

# Wortmarke MoritzLabs (eigene Zeichnung von Moritz, Auftrag Abschnitt 4)
LOGO_STRICH, LOGO_ABSTAND, LOGO_WORT = 3.6, 3.4, 5.6
LOGO = {
    "M": (22, "M1.8 20V5.8A4 4 0 0 1 5.8 1.8H16.2A4 4 0 0 1 20.2 5.8V20M11 1.8V12"),
    "O": (22, "M5.8 1.8H16.2A4 4 0 0 1 20.2 5.8V14.2A4 4 0 0 1 16.2 18.2H5.8A4 4 0 0 1 1.8 14.2V5.8A4 4 0 0 1 5.8 1.8Z"),
    "R": (20, "M1.8 20V1.8H14.2A4 4 0 0 1 18.2 5.8V6.4A4 4 0 0 1 14.2 10.4H1.8M12.4 10.4L18.2 16.2V20"),
    "I": (3.6, "M1.8 0V20"),
    "T": (18, "M0 1.8H18M9 1.8V20"),
    "Z": (19, "M0.4 1.8H17.6L1.6 18.2H18.6"),
    "L": (16, "M1.8 0V18.2H16"),
    "A": (20, "M1.8 20V5.8A4 4 0 0 1 5.8 1.8H14.2A4 4 0 0 1 18.2 5.8V20M1.8 11.4H18.2"),
    "B": (20, "M1.8 18.2V1.8H14.2A4 4 0 0 1 18.2 5.8V14.2A4 4 0 0 1 14.2 18.2H1.8ZM1.8 10.4H18.2"),
    "S": (20, "M18.2 1.8H5.8A4 4 0 0 0 1.8 5.8V6A4 4 0 0 0 5.8 10H14.2A4 4 0 0 1 18.2 14V14.2A4 4 0 0 1 14.2 18.2H0"),
}


def log(*a):
    print("[specimen]", *a, flush=True)


# ------------------------------------------------------------------ Fonts
class Schrift:
    _zaehler = 0

    def __init__(self, pfad):
        self.pfad = pfad
        self.tt = TTFont(pfad)
        self.gs = self.tt.getGlyphSet()
        self.cmap = self.tt.getBestCmap()
        self.folge = self.tt.getGlyphOrder()
        with open(pfad, "rb") as f:
            self.hb = hb.Font(hb.Face(f.read()))
        Schrift._zaehler += 1
        self.kurz = "f%d" % Schrift._zaehler
        self._d = {}

    def d(self, name):
        if name not in self._d:
            pen = SVGPathPen(self.gs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
            self.gs[name].draw(pen)
            self._d[name] = pen.getCommands()
        return self._d[name]

    def dickte(self, name):
        return self.tt["hmtx"][name][0]

    def setze(self, text, merkmale=None):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hb, buf, merkmale or {})
        return [(self.folge[i.codepoint], p.x_offset, p.y_offset, p.x_advance)
                for i, p in zip(buf.glyph_infos, buf.glyph_positions)]

    def breite(self, text, merkmale=None):
        return sum(g[3] for g in self.setze(text, merkmale))


_schriften = {}


def schrift(datei):
    if datei not in _schriften:
        _schriften[datei] = Schrift(os.path.join(TTF, datei + ".ttf"))
    return _schriften[datei]


ALLE_ARTEN = namen.ARTEN


def familien():
    """Art -> Liste (Stilname, Gewicht, Dateiname)."""
    import importlib
    out = {}
    for art in ALLE_ARTEN:
        formen = importlib.import_module(art + ".formen")
        out[art] = [(d["stil"], d["gewicht"], d["datei"]) for d in namen.schnitte(config, art, formen.INSTANZEN)]
    return out


def anzeigename(art):
    return namen.anzeigename(config, art)


_fam = None


def dn(art, stil):
    """Dateiname (ohne Endung) eines Schnitts, aus sources/config.py abgeleitet."""
    global _fam
    if _fam is None:
        _fam = familien()
    return [d for s_, g_, d in _fam[art] if s_ == stil][0]


# ------------------------------------------------------------------ Blatt
class Blatt:
    """Sammelt gesetzte Zeilen. Jede Glyphe steht einmal in <defs> und wird per <use> platziert."""

    def __init__(self, breite, thema):
        self.breite = breite
        self.t = thema
        self.defs = {}
        self.teile = []
        self.y = 0.0

    def _id(self, s, name):
        key = (s.kurz, name)
        if key not in self.defs:
            self.defs[key] = "%s-%d" % (s.kurz, len(self.defs))
        return self.defs[key]

    def text(self, s, text, x, y, groesse, farbe=None, merkmale=None):
        sk = groesse / 1000.0
        out = []
        cx = 0
        for name, xo, yo, adv in s.setze(text, merkmale):
            if s.d(name):
                out.append('<use href="#%s" x="%d" y="%d"/>' % (self._id(s, name), cx + xo, yo))
            cx += adv
        self.teile.append('<g transform="translate(%.2f %.2f) scale(%.5f -%.5f)" fill="%s">%s</g>'
                          % (x, y, sk, sk, farbe or self.t["vg"], "".join(out)))
        return x + cx * sk

    def glyphe(self, s, name, x, y, groesse, farbe=None):
        sk = groesse / 1000.0
        if s.d(name):
            self.teile.append('<use href="#%s" transform="translate(%.2f %.2f) scale(%.5f -%.5f)" fill="%s"/>'
                              % (self._id(s, name), x, y, sk, sk, farbe or self.t["vg"]))

    def rechteck(self, x, y, w, h, farbe, r=0):
        self.teile.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"/>' % (x, y, w, h, r, farbe))

    def linie(self, x0, y0, x1, y1, farbe=None, staerke=1):
        self.teile.append('<path d="M%.1f %.1fL%.1f %.1f" stroke="%s" stroke-width="%.2f" fill="none"/>'
                          % (x0, y0, x1, y1, farbe or self.t["linie"], staerke))

    def roh(self, svg):
        self.teile.append(svg)

    def titel(self, text, x=60):
        self.y += 74
        self.text(schrift(dn("text", "Regular")), text, x, self.y, 26, self.t["akzent"])
        self.y += 16

    def zeile(self, s, text, groesse, x=60, farbe=None, merkmale=None, abstand=1.28):
        self.y += groesse * 0.98
        ende = self.text(s, text, x, self.y, groesse, farbe, merkmale)
        self.y += groesse * (abstand - 0.98)
        return ende

    def absatz(self, s, text, groesse, x, breite, farbe=None, zeilenabstand=1.45, kursiv=None):
        """Setzt einen Absatz mit einfachem Umbruch. kursiv: (Schrift, Menge von Wörtern)."""
        worte = text.split(" ")
        leer = s.breite(" ") * groesse / 1000.0
        cx = x
        self.y += groesse
        for w in worte:
            kern = w.strip("„“”‚‘.,:;!?()")
            sw = kursiv[0] if kursiv and kern in kursiv[1] else s
            bw = sw.breite(w) * groesse / 1000.0
            if cx + bw > x + breite and cx > x:
                cx = x
                self.y += groesse * zeilenabstand
            self.text(sw, w, cx, self.y, groesse, farbe)
            cx += bw + leer
        self.y += groesse * 0.6

    def svg(self, hoehe=None):
        h = hoehe or (self.y + 70)
        defs = "".join('<path id="%s" d="%s"/>' % (i, schrift_nach_kurz[k[0]].d(k[1])) for k, i in self.defs.items())
        grund = '<rect width="100%%" height="100%%" fill="%s"/>' % self.t["hg"] if self.t.get("hg") else ""
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">'
                '<defs>%s</defs>%s%s</svg>'
                % (self.breite, h, self.breite, h, defs, grund, "".join(self.teile)))


class _Kurz(dict):
    def __missing__(self, k):
        for s in _schriften.values():
            if s.kurz == k:
                self[k] = s
                return s
        raise KeyError(k)


schrift_nach_kurz = _Kurz()


def speichere(blatt, pfad_ohne_endung, png_breite=2000, hoehe=None):
    os.makedirs(os.path.dirname(pfad_ohne_endung), exist_ok=True)
    svg = blatt.svg(hoehe)
    with open(pfad_ohne_endung + ".svg", "w") as f:
        f.write(svg)
    png(pfad_ohne_endung + ".svg", pfad_ohne_endung + ".png", png_breite)


def png(svg_pfad, png_pfad, breite):
    """Rastert ein SVG. Bevorzugt resvg (Python-Paket), sonst rsvg-convert."""
    try:
        import resvg_py
        daten = resvg_py.svg_to_bytes(svg_path=svg_pfad, width=int(breite))
        with open(png_pfad, "wb") as f:
            f.write(bytes(daten))
        return True
    except Exception:
        pass
    import subprocess
    try:
        subprocess.run(["rsvg-convert", "-w", str(int(breite)), svg_pfad, "-o", png_pfad], check=True)
        return True
    except (OSError, subprocess.CalledProcessError):
        log("PNG nicht erzeugt (weder resvg_py noch rsvg-convert verfügbar):", os.path.basename(png_pfad))
        return False


# ------------------------------------------------------------------ Einzelzeichen
def einzelzeichen(art, stil, datei):
    s = schrift(datei)
    ziel = os.path.join(WURZEL, "svg", art, stil)
    if os.path.exists(ziel):
        shutil.rmtree(ziel)
    os.makedirs(ziel)
    n = 0
    for cp in zeichensatz.ALLE:
        name = s.cmap.get(cp)
        if name is None:
            continue
        adv = s.dickte(name)
        # Zeichen ohne Dickte (kombinierende Akzente) bekommen ein Feld um den Nullpunkt
        x0, w = (0, adv) if adv > 0 else (-400, 800)
        d = s.d(name)
        with open(os.path.join(ziel, "uni%04X.svg" % cp), "w") as f:
            f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%d %d %d %d">'
                    '<path transform="scale(1 -1)" d="%s"/></svg>' % (x0, -OBEN, w, OBEN - UNTEN, d))
        n += 1
    return n


# ------------------------------------------------------------------ Blätter
def blatt_zeichensatz(art, stil, datei, thema):
    s = schrift(datei)
    klein = schrift(dn("text", "Regular"))
    B = 1640
    b = Blatt(B, thema)
    b.titel("%s %s – Zeichensatz" % (anzeigename(art), stil))
    spalten, zelle_b, zelle_h, gr = 16, 95, 112, 46
    for gname, codes in zeichensatz.GRUPPEN:
        b.y += 46
        b.text(klein, gname, 60, b.y, 20, thema["leise"])
        b.y += 14
        for i, cp in enumerate(codes):
            sp, ze = i % spalten, i // spalten
            x = 60 + sp * zelle_b
            y = b.y + ze * zelle_h
            b.rechteck(x, y, zelle_b - 6, zelle_h - 6, thema["linie"], 6)
            b.rechteck(x + 1, y + 1, zelle_b - 8, zelle_h - 8, thema["hg"], 5)
            name = s.cmap.get(cp)
            if name:
                adv = s.dickte(name)
                if cp in zeichensatz.OHNE_UMRISS:
                    # Leerzeichen: Breite als Strich zeigen
                    w = adv * gr / 1000.0
                    b.rechteck(x + (zelle_b - 6 - w) / 2.0, y + 58, max(w, 1.2), 3, thema["akzent"])
                else:
                    gx = x + (zelle_b - 6) / 2.0 - adv * gr / 2000.0
                    b.glyphe(s, name, gx, y + 62, gr)
            b.text(klein, "%04X" % cp, x + 8, y + zelle_h - 16, 12, thema["leise"])
        b.y += ((len(codes) - 1) // spalten + 1) * zelle_h
    return b


def blatt_gewichte(art, schnitte, thema):
    b = Blatt(2000, thema)
    b.titel("%s – Gewichte" % anzeigename(art))
    text = "Zwölf Boxkämpfer jagen Viktor" if art in ("display", "mono") else "Zwölf Boxkämpfer jagen Viktor quer über den Deich"
    klein = schrift(dn("text", "Regular"))
    for stil, gew, datei in schnitte:
        b.y += 34
        b.text(klein, "%s %d" % (stil, gew), 60, b.y, 18, thema["leise"])
        b.zeile(schrift(datei), text, 96 if art == "display" else 74)
    return b


def blatt_testtexte(art, schnitte, thema):
    b = Blatt(2000, thema)
    b.titel("%s – Testtexte" % anzeigename(art))
    klein = schrift(dn("text", "Regular"))
    for stil, gew, datei in schnitte:
        b.y += 40
        b.text(klein, "%s %d" % (stil, gew), 60, b.y, 18, thema["leise"])
        b.y += 6
        for t in TESTTEXTE:
            b.zeile(schrift(datei), t, 50)
    return b


def blatt_groessen(thema, art="text"):
    b = Blatt(1400, thema)
    b.titel("%s – Größen (ein Absatz in 12, 14, 16, 18 und 24 px)" % anzeigename(art))
    klein = schrift(dn("text", "Regular"))
    absatz = ABSATZ_SERIF if art == "serif" else ABSATZ
    for stil in ("Regular", "Bold", "ExtraLight"):
        for gr in (12, 14, 16, 18, 24):
            b.y += 30
            b.text(klein, "%s, %d px" % (stil, gr), 60, b.y, 12, thema["leise"])
            b.y += 4
            b.absatz(schrift(dn(art, stil)), absatz, gr, 60, 720)
    return b


def blatt_kursiv(thema, fam, kursiv="cursive"):
    aufrecht = namen.KURSIV_VON[kursiv]
    b = Blatt(2000, thema)
    b.titel("%s und %s – aufrecht und kursiv" % (anzeigename(aufrecht), anzeigename(kursiv)))
    klein = schrift(dn("text", "Regular"))
    zeilen = ["Falsches Üben von Xylophonmusik quält jeden größeren Zwerg", "Il1| O0Q B8 S5 rn m cl d 0123456789",
              "f. r, T: (f) „V“ – ‚einfach‘ … ™ © ® @"]
    for (stil, gew, datei), (_, _, kdatei) in zip(fam[aufrecht], fam[kursiv]):
        b.y += 36
        b.text(klein, "%s %d" % (stil, gew), 60, b.y, 18, thema["leise"])
        b.y += 4
        for t in zeilen:
            b.zeile(schrift(datei), t, 46)
            b.zeile(schrift(kdatei), t, 46)
    b.titel("Fließtext mit kursiven Wörtern")
    kursive_worte = {"Fließtext", "Hervorhebungen", "nicht", "Kursive", "geneigt", "gleich", "ruhig"}
    absatz = ("Im Fließtext stehen kursive Hervorhebungen mitten in der Zeile und dürfen nicht herausfallen. "
              "Die Kursive ist " + anzeigename(aufrecht) + " eins zu eins, nur geneigt – auch Satzzeichen wie „ “ , . : ; ! ? ( ). "
              "Strichstärke, x-Höhe und Laufweite sind gleich, damit die "
              "Zeile ruhig bleibt – auch bei 2026 oder 12,50 €.")
    for stil, gr in (("Regular", 30), ("Bold", 30), ("Light", 20), ("Regular", 16)):
        datei, kdatei = dn(aufrecht, stil), dn(kursiv, stil)
        b.y += 20
        b.absatz(schrift(datei), absatz, gr, 60, 1500, kursiv=(schrift(kdatei), kursive_worte))
    return b


def logo_svg(x, y, sk, farbe1, farbe2):
    """Die originale Wortmarke als gestrichene Pfade. Liefert (SVG, Breite)."""
    teile = []
    cx = 0.0
    for wort, farbe in (("MORITZ", farbe1), ("LABS", farbe2)):
        for ch in wort:
            w, d = LOGO[ch]
            teile.append('<path transform="translate(%.2f 0)" d="%s" stroke="%s"/>' % (cx, d, farbe))
            cx += w + LOGO_ABSTAND
        cx += LOGO_WORT - LOGO_ABSTAND if wort == "MORITZ" else 0
    cx -= LOGO_ABSTAND
    return ('<g transform="translate(%.2f %.2f) scale(%.4f)" fill="none" stroke-width="%s" stroke-linecap="butt" '
            'stroke-linejoin="miter" stroke-miterlimit="4">%s</g>' % (x, y, sk, LOGO_STRICH, "".join(teile))), cx * sk


def blatt_logo(thema):
    b = Blatt(2000, thema)
    s = schrift(dn("display", "Bold"))
    b.titel("%s Bold – gesetzt" % config.DISPLAY_NAME)
    gr = 230.0
    b.zeile(s, "MORITZLABS", gr, abstand=1.05)
    b.titel("Originale Wortmarke MoritzLabs (Pfade)")
    b.y += 20
    sk = gr * 0.7 / 20.0
    svg, w = logo_svg(60, b.y, sk, thema["vg"], thema["akzent"])
    b.roh(svg)
    b.y += 20 * sk + 30
    b.titel("Übereinander: Schrift (Fläche) und Wortmarke (Umriss der Mittellinien), Buchstabe für Buchstabe ausgerichtet")
    b.y += 30
    # je Buchstabe an der linken Kante ausrichten
    cx = 60.0
    for ch in "MORITZLABS":
        name = s.cmap[ord(ch)]
        b.glyphe(s, name, cx, b.y + gr * 0.7, gr, thema["leise"])
        lw, d = LOGO[ch]
        g = s.tt["glyf"][name]
        lx = cx + g.xMin * gr / 1000.0
        if ch == "Z":
            lx += 2.67 * sk          # die linke Gehrungsspitze der Wortmarke ragt über den Nullpunkt hinaus
        b.roh('<g transform="translate(%.2f %.2f) scale(%.4f)" fill="none" stroke="%s" stroke-opacity="0.85" '
              'stroke-width="0.35"><path d="%s"/></g>' % (lx, b.y, sk, thema["akzent"], d))
        cx += s.dickte(name) * gr / 1000.0 + 16
    b.y += gr * 0.7 + 40
    return b


def blatt_marken(thema):
    B = 2000
    b = Blatt(B, thema)
    b.titel("Marken – je eine Kachel mit %s (Überschrift) und %s (Text)" % (config.DISPLAY_NAME, config.TEXT_NAME))
    b.y += 24
    kb, kh, luft = 610, 330, 30
    titel_s = schrift(dn("display", "Bold"))
    text_s = schrift(dn("text", "Regular"))
    fett_s = schrift(dn("text", "Bold"))
    for i, m in enumerate(MARKEN):
        sp, ze = i % 3, i // 3
        x = 60 + sp * (kb + luft)
        y = b.y + ze * (kh + luft)
        b.rechteck(x - 1, y - 1, kb + 2, kh + 2, thema["linie"], 19)
        b.rechteck(x, y, kb, kh, m["hg"], 18)
        b.rechteck(x + 36, y + 40, 64, 8, m["akzent"], 4)
        b.rechteck(x + 108, y + 40, 24, 8, m["akzent2"], 4)
        b.text(titel_s, m["titel"], x + 36, y + 138, 62, m["vg"])
        b.text(fett_s, m["name"], x + 36, y + 196, 22, m["akzent"])
        for j, z in enumerate(m["zeilen"]):
            b.text(text_s, z, x + 36, y + 240 + j * 34, 23, m["vg"])
    b.y += 2 * (kh + luft)
    return b


def blatt_vorschau(art, thema, fam):
    b = Blatt(1600, thema)
    if art == "display":
        b.y += 30
        b.zeile(schrift(dn("display", "Black")), config.DISPLAY_NAME, 150)
        b.zeile(schrift(dn("display", "Bold")), "Titel, Überschriften, große Schrift", 70)
        b.zeile(schrift(dn("display", "Regular")), "ABCDEFGHIJKLMNOPQRSTUVWXYZ", 60)
        b.zeile(schrift(dn("display", "Regular")), "abcdefghijklmnopqrstuvwxyz 0123456789", 60)
        b.zeile(schrift(dn("display", "ExtraLight")), "ExtraLight Regular Medium Bold Black", 64)
    elif art == "text":
        b.y += 30
        b.zeile(schrift(dn("text", "Bold")), config.TEXT_NAME, 150)
        b.zeile(schrift(dn("text", "Regular")), "Fließtext und Oberflächen: Websites, Apps, Betriebssystem, Handy", 46)
        b.zeile(schrift(dn("text", "Regular")), "ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz", 46)
        b.zeile(schrift(dn("text", "Light")), "0123456789 „Gänsefüßchen“ – ‚einfach‘ … ™ © ® @ € ₿", 46)
        b.zeile(schrift(dn("text", "ExtraLight")), "ExtraLight", 60, x=60)
        b.y -= 60 * 1.28
        x = 60 + schrift(dn("text", "ExtraLight")).breite("ExtraLight ") * 0.06
        for datei, t in ((dn("text", "Light"), "Light "), (dn("text", "Regular"), "Regular "), (dn("text", "Medium"), "Medium "),
                         (dn("text", "SemiBold"), "SemiBold "), (dn("text", "Bold"), "Bold")):
            b.y += 60 * 0.98
            b.text(schrift(datei), t, x, b.y, 60)
            b.y -= 60 * 0.98
            x += schrift(datei).breite(t) * 0.06
        b.y += 60 * 1.28
    elif art == "mono":
        b.y += 30
        b.zeile(schrift(dn("mono", "Bold")), config.MONO_NAME, 112)
        b.zeile(schrift(dn("mono", "Regular")), "Dicktengleich: Code, Kennungen, Tabellen", 54)
        b.zeile(schrift(dn("mono", "Regular")), "ABCDEFGHIJKLMNOPQRSTUVWXYZ 0123456789", 54)
        b.zeile(schrift(dn("mono", "Regular")), "abcdefghijklmnopqrstuvwxyz äöüß Il1| O0", 54)
        b.zeile(schrift(dn("mono", "Light")), "if (x == 0) { return a[i] + \"b\"; } // ok", 54)
        b.zeile(schrift(dn("mono", "ExtraLight")), "ExtraLight Light Regular", 54)
        b.zeile(schrift(dn("mono", "SemiBold")), "Medium SemiBold Bold", 54)
    elif art == "serif":
        b.y += 30
        b.zeile(schrift(dn("serif", "Bold")), config.SERIF_NAME, 150)
        b.zeile(schrift(dn("serif", "Regular")), "Serifenschrift für Lesetexte: Bücher, Artikel, Briefe", 50)
        b.zeile(schrift(dn("serif", "Regular")), "ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz", 46)
        b.zeile(schrift(dn("serif", "Light")), "0123456789 „Gänsefüßchen“ – ‚einfach‘ … ™ © ® @ € ₿", 46)
        b.zeile(schrift(dn("serif", "ExtraLight")), "ExtraLight Light Regular", 60)
        b.zeile(schrift(dn("serif", "SemiBold")), "Medium SemiBold Bold", 60)
    elif art == "serifcursive":
        b.y += 30
        b.zeile(schrift(dn("serifcursive", "Bold")), config.SERIF_KURSIV_NAME, 130)
        b.zeile(schrift(dn("serifcursive", "Regular")), "Hervorhebungen im Lesetext, dieselben Formen geneigt", 54)
        b.zeile(schrift(dn("serifcursive", "Regular")), "ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz", 46)
        b.zeile(schrift(dn("serifcursive", "Light")), "0123456789 – Serifen und Tropfen neigen sich mit", 46)
        b.zeile(schrift(dn("serifcursive", "ExtraLight")), "Satzzeichen , . : ; ! ? ( ) „ “ @ ™ neigen sich mit", 46)
    else:
        b.y += 30
        b.zeile(schrift(dn("cursive", "Bold")), config.CURSIVE_NAME, 130)
        b.zeile(schrift(dn("cursive", "Regular")), "Hervorhebungen im Fließtext, dieselben Formen geneigt", 54)
        b.zeile(schrift(dn("cursive", "Regular")), "ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz", 46)
        b.zeile(schrift(dn("cursive", "Light")), "0123456789 – Dickten wie in der aufrechten Schrift", 46)
        b.zeile(schrift(dn("cursive", "ExtraLight")), "Satzzeichen , . : ; ! ? ( ) „ “ @ ™ neigen sich mit", 46)
    return b


def uebersicht_teil(b, art, schnitte, x0=60, spalten=16, zelle_b=44, zelle_h=58, gr=30, luft=44):
    """Zeichnet eine Familie in das Blatt: je Schnitt eine Spalte mit allen Glyphen des Fonts
    (kodierte Zeichen in der Reihenfolge des Zeichensatzes, danach die Varianten der Features).
    Liefert die benutzte Breite."""
    thema = b.t
    klein = schrift(dn("text", "Regular"))
    b.y += 70
    b.text(schrift(dn("text", "Bold")), anzeigename(art), x0, b.y, 40, thema["akzent"])
    oben = b.y + 26
    tiefe = oben
    sb = spalten * zelle_b
    for i, (stil, gew, datei) in enumerate(schnitte):
        s = schrift(datei)
        x = x0 + i * (sb + luft)
        b.text(klein, "%s %d" % (stil, gew), x, oben + 22, 20, thema["leise"])
        b.linie(x, oben + 34, x + sb - 8, oben + 34)
        namen_ = [n for n in s.folge if n != ".notdef" and s.d(n)]
        marken_ = s.tt["GDEF"].table.GlyphClassDef.classDefs if "GDEF" in s.tt else {}
        for j, name in enumerate(namen_):
            cx = x + (j % spalten) * zelle_b
            cy = oben + 50 + (j // spalten) * zelle_h
            adv = s.dickte(name)
            if marken_.get(name) == 3 or adv == 0:
                gx = cx + zelle_b / 2.0 - 4          # kombinierende Akzente stehen um den Nullpunkt
            else:
                gx = cx + (zelle_b - 8) / 2.0 - adv * gr / 2000.0
            b.glyphe(s, name, gx, cy + 34, gr)
        tiefe = max(tiefe, oben + 50 + ((len(namen_) - 1) // spalten + 1) * zelle_h)
    b.y = tiefe
    return x0 + len(schnitte) * (sb + luft)


def blatt_uebersicht(arten, fam, thema):
    breite = 60 + max(len(fam[a]) for a in arten) * (16 * 44 + 44) + 20
    b = Blatt(breite, thema)
    for art in arten:
        uebersicht_teil(b, art, fam[art])
        b.y += 20
    return b


def blatt_kernzeichen(fam, thema):
    """Kernzeichen aller Schnitte (Auftrag Abschnitt 12, Schritt 1), aus den fertigen Fonts."""
    b = Blatt(2200, thema)
    klein = schrift(dn("text", "Regular"))
    zeilen = ["ABCDEFGHIJKLMNOPQRSTUVWXYZ ÄÖÜ", "abcdefghijklmnopqrstuvwxyz äöüß", "0123456789 . , : ; ! ? „Zwölf“ – ™ @"]
    for art in ALLE_ARTEN:
        b.titel("%s – Kernzeichen" % anzeigename(art))
        for stil, gew, datei in fam[art]:
            b.y += 30
            b.text(klein, "%s %d" % (stil, gew), 60, b.y, 18, thema["leise"])
            for t in zeilen:
                b.zeile(schrift(datei), t, 62, abstand=1.2)
    return b


def blatt_kopf(thema):
    """Die Namen aller Schriften, jeder in seiner Schrift, ohne Hintergrund (Kopf des README)."""
    zeilen = [(dn("display", "Bold"), config.DISPLAY_NAME, 104), (dn("text", "Bold"), config.TEXT_NAME, 104),
              (dn("cursive", "Bold"), config.CURSIVE_NAME, 104), (dn("mono", "Bold"), config.MONO_NAME, 84),
              (dn("serif", "Bold"), config.SERIF_NAME, 104), (dn("serifcursive", "Bold"), config.SERIF_KURSIV_NAME, 104)]
    breite = max(schrift(d).breite(t) * gr / 1000.0 for d, t, gr in zeilen) + 8
    b = Blatt(int(breite) + 1, dict(thema, hg=None))
    for datei, text, gr in zeilen:
        b.y += gr * 0.98
        b.text(schrift(datei), text, 0, b.y, gr)
        b.y += gr * 0.22
    b.y -= 60
    return b


def schriftprobe(artifact=False):
    """Anklickbare Schriftprobe als HTML: je Zeichen ein Block mit einer Zeile je Schrift,
    jede Zeile zeigt alle Schnitte. Die variablen Webfonts sind eingebettet, die Seite braucht
    keine weiteren Dateien. artifact=True liefert nur den Seiteninhalt ohne HTML-Gerüst."""
    import base64
    import importlib
    import json
    from baukasten.familie import ZIFFERN, VERSAL
    web = os.path.join(WURZEL, "fonts", "webfonts")
    fam = familien()
    achsen = {"display": "200 900", "text": "200 700", "cursive": "200 700", "mono": "200 700",
              "serif": "200 700", "serifcursive": "200 700"}
    kurz = {"display": "d", "text": "t", "cursive": "c", "mono": "m", "serif": "r", "serifcursive": "ri"}
    css_name = {"display": "SP Pulse", "text": "SP Beat", "cursive": "SP Italic", "mono": "SP Mono",
                "serif": "SP Rhythm", "serifcursive": "SP Rhythm Italic"}
    faces = []
    for art in ALLE_ARTEN:
        with open(os.path.join(web, namen.variabel_datei(config, art) + ".woff2"), "rb") as f:
            b64 = base64.b64encode(f.read()).decode("ascii")
        faces.append('@font-face { font-family: "%s"; src: url("data:font/woff2;base64,%s") format("woff2"); '
                     'font-weight: %s; font-style: normal; font-display: block; }' % (css_name[art], b64, achsen[art]))
    s = schrift(dn("text", "Regular"))
    name_von = lambda cp: s.cmap.get(cp, "?")
    gruppen = []
    alle = set(zeichensatz.ALLE)
    zusatz = sorted(set(s.cmap) - alle)
    for gname, codes in zeichensatz.GRUPPEN + ([("Zusätzlich kodiert", zusatz)] if zusatz else []):
        zeichen = []
        for cp in codes:
            z = dict(code=cp, text=chr(cp), name=name_von(cp))
            if cp in zeichensatz.LEERZEICHEN:
                z["leer"] = True
            if 0x300 <= cp < 0x370:
                z["marke"] = True
            zeichen.append(z)
        gruppen.append(dict(name=gname, zeichen=zeichen))
    # Varianten, die nur über Features erreichbar sind
    var = []
    code_von = {n: cp for cp, n in s.cmap.items()}
    for i, zn in enumerate(ZIFFERN):
        var.append(dict(text=str(i), name=zn + ".osf", merkmal="onum", css='"onum" 1'))
    for i, zn in enumerate(ZIFFERN):
        var.append(dict(text=str(i), name=zn + ".tf", merkmal="tnum", css='"tnum" 1'))
    var.append(dict(text="0", name="zero.zero", merkmal="zero", css='"zero" 1'))
    var.append(dict(text="0", name="zero.zero.osf", merkmal="onum + zero", css='"onum" 1, "zero" 1'))
    for gn in sorted(VERSAL, key=lambda n: code_von.get(n, 0)):
        if gn in code_von:
            var.append(dict(text=chr(code_von[gn]), name=gn + ".case", merkmal="case", css='"case" 1'))
    var.append(dict(text="O", name="O.ss01", merkmal="ss01", css='"ss01" 1', hinweis="nur " + config.DISPLAY_NAME))
    for bruch in ("1/2", "3/4", "5/8"):
        var.append(dict(text=bruch, name="Bruch " + bruch, merkmal="frac", css='"frac" 1'))
    gruppen.append(dict(name="Varianten über OpenType-Features", zeichen=var))
    daten = dict(
        familien=[dict(kurz=kurz[a], name=anzeigename(a), schnitte=[[st, gw] for st, gw, _ in fam[a]])
                  for a in ALLE_ARTEN],
        gruppen=gruppen)
    with open(os.path.join(HIER, "schriftprobe_vorlage.html"), encoding="utf-8") as f:
        vorlage = f.read()
    seite = vorlage.replace("/*FONTS*/", "\n  ".join(faces)).replace(
        "/*DATEN*/", json.dumps(daten, ensure_ascii=False, separators=(",", ":")))
    if artifact:
        return seite
    kopf, koerper = seite.split("<!--KOERPER-->")
    return ('<!DOCTYPE html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n%s</head>\n<body>\n%s</body>\n</html>\n'
            % (kopf, koerper))


# ------------------------------------------------------------------ Ablauf
def main(arten=None):
    fam = familien()
    arten = arten or list(ALLE_ARTEN)
    # Beschriftungen sind in der Text-Schrift gesetzt; alte Blätter der Familie vorher entfernen
    schrift(dn("text", "Regular"))
    for art in arten:
        n = 0
        for stil, gew, datei in fam[art]:
            n += einzelzeichen(art, stil, datei)
        log("%s: %d Einzelzeichen-SVGs" % (art, n))
        for thema in THEMEN:
            for stil, gew, datei in fam[art]:
                speichere(blatt_zeichensatz(art, stil, datei, thema),
                          os.path.join(SPEC, art, "zeichensatz-%s-%s" % (stil.lower(), thema["name"])), 1640)
            speichere(blatt_gewichte(art, fam[art], thema), os.path.join(SPEC, art, "gewichte-" + thema["name"]))
            speichere(blatt_testtexte(art, fam[art], thema), os.path.join(SPEC, art, "testtexte-" + thema["name"]))
            speichere(blatt_vorschau(art, thema, fam), os.path.join(SPEC, "vorschau-%s-%s" % (art, thema["name"])), 1600)
            if art == "display":
                speichere(blatt_logo(thema), os.path.join(SPEC, art, "logo-abgleich-" + thema["name"]))
            if art in ("text", "serif"):
                speichere(blatt_groessen(thema, art), os.path.join(SPEC, art, "groessen-" + thema["name"]), 1400)
            if namen.ist_kursiv(art):
                speichere(blatt_kursiv(thema, fam, art), os.path.join(SPEC, art, "kursiv-" + thema["name"]))
        log("%s: Blätter geschrieben" % art)
    alle = ALLE_ARTEN
    if all(os.path.exists(os.path.join(TTF, d + ".ttf")) for a in alle for s_, g_, d in fam[a]):
        for thema in THEMEN:
            speichere(blatt_marken(thema), os.path.join(SPEC, "marken-" + thema["name"]))
            speichere(blatt_kernzeichen(fam, thema), os.path.join(SPEC, "kernzeichen-" + thema["name"]), 2200)
            for art in alle:
                bl = blatt_uebersicht([art], fam, thema)
                speichere(bl, os.path.join(SPEC, "uebersicht-%s-%s" % (art, thema["name"])), bl.breite)
            bl = blatt_uebersicht(alle, fam, thema)
            speichere(bl, os.path.join(SPEC, "uebersicht-alle-" + thema["name"]), bl.breite)
            bl = blatt_kopf(thema)
            speichere(bl, os.path.join(SPEC, "kopf-" + thema["name"]), bl.breite, hoehe=bl.y + 70)
        with open(os.path.join(SPEC, "schriftprobe.html"), "w", encoding="utf-8") as f:
            f.write(schriftprobe())
        log("Marken-Blatt, Kernzeichen, Übersichten, README-Kopf und Schriftprobe geschrieben")


if __name__ == "__main__":
    main([a for a in sys.argv[1:] if a in ALLE_ARTEN] or None)
