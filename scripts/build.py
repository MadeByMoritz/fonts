#!/usr/bin/env python3
# Author: Moritz
# Baut alle Schriften vollständig aus den Quellen:
#   1. Glyphen aus den Rezepten -> UFO-Master, features.fea, .designspace
#   2. variable TTF (fontmake), statische TTF und OTF je Schnitt (Interpolation, Überlappungen entfernt)
#   3. Nachbearbeitung der Tabellen (Namen, STAT, gasp), Hinting der statischen TTF (ttfautohint)
#   4. WOFF2, das Magisk-Modul für Android, das Profil für Apple-Geräte, css/fonts.css und
#      css/fonts-eingebettet.css (Fonts als Daten in der CSS-Datei, zum Einbetten in eine HTML-Seite)
#   5. Vorschauen (specimen.py) und Prüfung (check.py)
#
#   python3 scripts/build.py                 alles
#   python3 scripts/build.py --nur text      nur eine Familie (display, text, cursive, mono, serif, serifcursive)
#   python3 scripts/build.py --ohne-vorschau --ohne-pruefung
import argparse
import importlib
import os
import shutil
import subprocess
import sys
import time

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.normpath(os.path.join(HIER, ".."))
sys.path.insert(0, os.path.join(WURZEL, "sources"))

import config                                          # noqa: E402
from baukasten import familie, features, namen, ufo    # noqa: E402

FAMILIEN = {
    "display": dict(datei=namen.dateistamm(config, "display"), achse=(200, 900), zeitmarke=True),
    "text": dict(datei=namen.dateistamm(config, "text"), achse=(200, 700), zeitmarke=False),
    "cursive": dict(datei=namen.dateistamm(config, "cursive"), achse=(200, 700), zeitmarke=False),
    "mono": dict(datei=namen.dateistamm(config, "mono"), achse=(200, 700), zeitmarke=False),
    "serif": dict(datei=namen.dateistamm(config, "serif"), achse=(200, 700), zeitmarke=False),
    "serifcursive": dict(datei=namen.dateistamm(config, "serifcursive"), achse=(200, 700), zeitmarke=False),
}
REIHENFOLGE = list(namen.ARTEN)
BAU = os.path.join(WURZEL, "build")
# Fester Zeitstempel: Derselbe Quellstand ergibt Byte für Byte dieselben Dateien.
ZEITSTEMPEL = "1797120000"          # 2026-12-13 00:00:00 UTC


def log(*a):
    print("[build]", *a, flush=True)


def modul(art):
    return importlib.import_module(art + ".formen"), importlib.import_module(art + ".bau")


def anzeigename(art):
    return namen.anzeigename(config, art)


def winkel(art):
    if not namen.ist_kursiv(art):
        return 0.0
    formen, _ = modul(art)
    return -formen.NEIGUNG_GRAD


# ------------------------------------------------------------------ 1. Quellen
def quellen(art):
    """Schreibt UFO-Master, features.fea und .designspace. Liefert den Pfad der Designspace-Datei."""
    formen, bau = modul(art)
    info = FAMILIEN[art]
    ziel = os.path.join(WURZEL, "sources", art)
    t = time.time()
    glyphen = [bau.baue(w) for w in formen.MASTER]
    params = [formen.Param(w) for w in formen.MASTER]
    # Kompatibilität der Master
    for name in glyphen[0]:
        s0 = glyphen[0][name].struktur()
        for w, gl in zip(formen.MASTER[1:], glyphen[1:]):
            if name not in gl or gl[name].struktur() != s0:
                raise SystemExit("Master nicht kompatibel: %s %s bei Gewicht %s" % (art, name, w))
    # Die Kursiven übernehmen das Kerning ihrer aufrechten Schrift (siehe cursive/bau.py, serifcursive/bau.py)
    if getattr(formen, "DICKTE", None):
        # dicktengleich: kein Kerning
        gruppen, kern, werte, vertreter = {}, [{} for _ in formen.MASTER], [{} for _ in formen.MASTER], {}
    else:
        kf, kg, kp = bau.kerning_von() if hasattr(bau, "kerning_von") else (formen, glyphen, params)
        gruppen, kern, werte, vertreter = familie.kerning_berechnen(kf, kg, kp)
    fea = features.erzeuge(glyphen[0], zeitmarke=info["zeitmarke"])
    with open(os.path.join(ziel, "features.fea"), "w") as f:
        f.write(fea)
    folge = familie.reihenfolge(glyphen[0])
    kat = familie.kategorien(glyphen[0])
    schn = namen.schnitte(config, art, formen.INSTANZEN)
    # alte Master und Designspace-Dateien entfernen (zum Beispiel nach einer Umbenennung)
    master_dir = os.path.join(ziel, "masters")
    if os.path.exists(master_dir):
        shutil.rmtree(master_dir)
    os.makedirs(master_dir)
    for alt in os.listdir(ziel):
        if alt.endswith(".designspace"):
            os.remove(os.path.join(ziel, alt))
    qu = []
    std_fam = schn[0]["typo_familie"]
    for i, (w, gl, P) in enumerate(zip(formen.MASTER, glyphen, params)):
        stil = "Master %d" % w
        inf = ufo.grundinfo(config, std_fam, stil, w, P, winkel(art), dicktengleich=bool(getattr(formen, "DICKTE", None)),
                            version=namen.version(config, art))
        datei = "%s-%d.ufo" % (info["datei"], w)
        ufo.schreibe_ufo(os.path.join(master_dir, datei), gl, folge, inf, kern[i], gruppen, fea, kat)
        qu.append((w, "masters/" + datei, stil))
    ds = os.path.join(ziel, info["datei"] + ".designspace")
    inst = []
    for d in schn:
        inst.append(dict(achsname=d["achsname"], gewicht=d["gewicht"], familie=d["typo_familie"],
                         stil=d["typo_stil"], sm_familie=d["sm_familie"], sm_stil=d["sm_stil"],
                         datei=d["datei"], ps=d["ps"]))
    ufo.schreibe_designspace(ds, std_fam, info["achse"], qu, inst, getattr(formen, "STANDARD", 400))
    log("%s: %d Glyphen, %d Master, %d Kerning-Paare, %.1f s" % (art, len(folge), len(qu), len(kern[0]), time.time() - t))
    return ds, glyphen, (formen.MASTER, werte, vertreter)


# ------------------------------------------------------------------ 2. Fonts bauen
def fontmake(args):
    cmd = [sys.executable, "-m", "fontmake"] + args
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                       env=dict(os.environ, SOURCE_DATE_EPOCH=ZEITSTEMPEL))
    if r.returncode != 0:
        print(r.stdout)
        raise SystemExit("fontmake ist fehlgeschlagen: " + " ".join(args))
    return r.stdout


def baue_fonts(art, ds):
    info = FAMILIEN[art]
    aus = os.path.join(BAU, art)
    if os.path.exists(aus):
        shutil.rmtree(aus)
    os.makedirs(aus)
    # Arbeitskopie der Designspace-Datei im Bauordner, damit die interpolierten
    # Instanz-UFOs nicht im Quellordner landen
    from fontTools.designspaceLib import DesignSpaceDocument
    doc = DesignSpaceDocument.fromfile(ds)
    for s in doc.sources:
        s.path = os.path.abspath(os.path.join(os.path.dirname(ds), s.filename))
        s.filename = None
    for i in doc.instances:
        i.path = os.path.join(aus, "instanzen", os.path.basename(i.filename))
        i.filename = None
    ds_bau = os.path.join(aus, os.path.basename(ds))
    doc.write(ds_bau)
    t = time.time()
    fontmake(["-m", ds_bau, "-o", "variable", "--output-path", os.path.join(aus, info["datei"] + "-VF.ttf"),
              "--no-production-names", "--flatten-components"])
    log("%s: variable TTF gebaut (%.0f s)" % (art, time.time() - t))
    t = time.time()
    fontmake(["-m", ds_bau, "-o", "ttf", "-i", "--output-dir", os.path.join(aus, "ttf"),
              "--no-production-names", "--overlaps-backend", "pathops", "--flatten-components"])
    log("%s: statische TTF gebaut (%.0f s)" % (art, time.time() - t))
    # OTF in einem eigenen Lauf: zusammen mit den TTF gebaut, würden deren Komponenten aufgelöst
    # (Akzentbuchstaben als volle Umrisse) und die TTF fast doppelt so groß
    t = time.time()
    fontmake(["-m", ds_bau, "-o", "otf", "-i", "--output-dir", os.path.join(aus, "otf"),
              "--no-production-names", "--overlaps-backend", "pathops", "--optimize-cff", "0"])
    log("%s: statische OTF gebaut (%.0f s)" % (art, time.time() - t))
    return aus


# ------------------------------------------------------------------ 3. Pakete
def _system_variabel(pfad):
    """Der variable Font als Systemschrift für Android. Das System fordert für normalen Text das
    Gewicht 400 an; hier wird die Achse so beschriftet, dass 400 auf die Standardlage des Fonts
    fällt (das voreingestellte Gewicht). 200 und 700 bleiben ExtraLight und Bold."""
    import io
    from fontTools.ttLib import TTFont
    if not os.path.exists(pfad):
        return pfad
    f = TTFont(pfad, recalcTimestamp=False)
    f["fvar"].axes[0].defaultValue = 400.0
    b = io.BytesIO()
    f.save(b)
    return b.getvalue()


def magisk_paket():
    """Packt das Magisk-Modul für Android aus den fertigen Fonts (install/android)."""
    import zipfile
    ttf = os.path.join(WURZEL, "fonts", "ttf")
    var = os.path.join(WURZEL, "fonts", "variable")
    formen_t, _ = modul("text")
    t = {d["stil"]: os.path.join(ttf, d["datei"] + ".ttf") for d in namen.schnitte(config, "text", formen_t.INSTANZEN)}
    c = {d["stil"]: os.path.join(ttf, d["datei"] + ".ttf") for d in namen.schnitte(config, "cursive", formen_t.INSTANZEN)}
    # Voreingestelltes Gewicht (config.TEXT_STANDARD): Android fordert für normalen Text das Gewicht 400
    # an. Damit dort der voreingestellte Schnitt erscheint, rücken die Dateien um diese Stufen nach.
    stufen = [st for st, _ in formen_t.INSTANZEN]
    versatz = stufen.index(config.TEXT_STANDARD) - stufen.index("Regular")
    nach = lambda stil: stufen[max(0, min(len(stufen) - 1, stufen.index(stil) + versatz))]
    inhalt = {
        "Roboto-Regular.ttf": _system_variabel(os.path.join(var, namen.variabel_datei(config, "text") + ".ttf")),
        "RobotoStatic-Regular.ttf": t[nach("Regular")],
        "Roboto-Thin.ttf": t["ExtraLight"],
        "Roboto-Light.ttf": t[nach("Light")],
        "Roboto-Medium.ttf": t[nach("Medium")],
        "Roboto-Bold.ttf": t["Bold"],
        "Roboto-Black.ttf": t["Bold"],
        "Roboto-Italic.ttf": c[nach("Regular")],
        "Roboto-ThinItalic.ttf": c["ExtraLight"],
        "Roboto-LightItalic.ttf": c[nach("Light")],
        "Roboto-MediumItalic.ttf": c[nach("Medium")],
        "Roboto-BoldItalic.ttf": c["Bold"],
        "Roboto-BlackItalic.ttf": c["Bold"],
    }
    try:
        formen_m, _ = modul("mono")
        m = {d["stil"]: os.path.join(ttf, d["datei"] + ".ttf") for d in namen.schnitte(config, "mono", formen_m.INSTANZEN)}
        inhalt["DroidSansMono.ttf"] = m["Regular"]      # die dicktengleiche Systemschrift von Android
    except ImportError:
        pass
    if not all(isinstance(p, bytes) or os.path.exists(p) for p in inhalt.values()):
        log("Magisk-Modul übersprungen (es fehlen Fonts)")
        return
    version = namen.version(config, "text")         # das Modul enthält nur Moritz Beat, Beat Italic und Code
    code = int(float(version) * 1000)
    prop = ("id=moritz-fonts\nname=%s als Systemschrift\nversion=v%s\nversionCode=%d\n"
            "author=%s\ndescription=Legt %s und %s systemlos ueber Roboto.\n"
            % (config.TEXT_NAME, version, code, config.DESIGNER, config.TEXT_NAME, config.CURSIVE_NAME))
    installer = ("#!/sbin/sh\n# Author: Moritz\n# Uebergibt die Installation an Magisk.\numask 022\nOUTFD=$2\nZIPFILE=$3\n"
                 "ui_print() { echo \"ui_print $1\" >> /proc/self/fd/$OUTFD; }\n"
                 "if [ ! -f /data/adb/magisk/util_functions.sh ]; then\n  ui_print \"Bitte Magisk 20.4 oder neuer installieren\"\n  exit 1\nfi\n"
                 ". /data/adb/magisk/util_functions.sh\ninstall_module\nexit 0\n")
    ziel = os.path.join(WURZEL, "install", "android", "moritz-fonts-magisk.zip")
    datum = (2026, 12, 13, 0, 0, 0)

    def eintrag(z, name, daten, modus=0o644):
        zi = zipfile.ZipInfo(name, datum)
        zi.compress_type = zipfile.ZIP_DEFLATED
        zi.external_attr = (modus & 0xFFFF) << 16
        z.writestr(zi, daten)

    with zipfile.ZipFile(ziel, "w") as z:
        eintrag(z, "META-INF/com/google/android/update-binary", installer, 0o755)
        eintrag(z, "META-INF/com/google/android/updater-script", "#MAGISK\n")
        eintrag(z, "module.prop", prop)
        for name in sorted(inhalt):
            if isinstance(inhalt[name], bytes):
                eintrag(z, "system/fonts/" + name, inhalt[name])
                continue
            with open(inhalt[name], "rb") as f:
                eintrag(z, "system/fonts/" + name, f.read())
    log("Magisk-Modul gepackt: install/android/moritz-fonts-magisk.zip")


def apple_profil():
    """Schreibt ein Konfigurationsprofil für iOS, iPadOS und macOS, das alle statischen
    Schnitte installiert (install/apple). Das Profil ist nicht signiert."""
    import plistlib
    import uuid
    ttf = os.path.join(WURZEL, "fonts", "ttf")
    kennung = "de.madebymoritz.fonts"
    nutzlast = []
    for art in REIHENFOLGE:
        formen, _ = modul(art)
        for d in namen.schnitte(config, art, formen.INSTANZEN):
            pfad = os.path.join(ttf, d["datei"] + ".ttf")
            if not os.path.exists(pfad):
                log("Apple-Profil übersprungen (es fehlen Fonts)")
                return
            with open(pfad, "rb") as f:
                daten = f.read()
            nutzlast.append({
                "PayloadType": "com.apple.font",
                "PayloadVersion": 1,
                "PayloadIdentifier": "%s.%s" % (kennung, d["datei"].lower()),
                "PayloadUUID": str(uuid.uuid5(uuid.NAMESPACE_URL, kennung + "/" + d["datei"])).upper(),
                "PayloadDisplayName": d["voll"],
                "Name": d["datei"] + ".ttf",
                "Font": daten,
            })
    profil = {
        "PayloadType": "Configuration",
        "PayloadVersion": 1,
        "PayloadIdentifier": kennung,
        "PayloadUUID": str(uuid.uuid5(uuid.NAMESPACE_URL, kennung)).upper(),
        "PayloadDisplayName": ", ".join(alle_namen()),
        "PayloadDescription": "Installiert die Schriften %s (Version %s)." % (aufzaehlung(alle_namen()), config.VERSION),
        "PayloadOrganization": config.DESIGNER,
        "PayloadContent": nutzlast,
    }
    ziel = os.path.join(WURZEL, "install", "apple", "moritz-fonts.mobileconfig")
    os.makedirs(os.path.dirname(ziel), exist_ok=True)
    with open(ziel, "wb") as f:
        plistlib.dump(profil, f, sort_keys=True)
    log("Apple-Profil geschrieben: install/apple/moritz-fonts.mobileconfig (%d Schnitte)" % len(nutzlast))


def alle_namen():
    return [namen.anzeigename(config, art) for art in REIHENFOLGE]


def aufzaehlung(liste):
    return ", ".join(liste[:-1]) + " und " + liste[-1]


def css_schreiben():
    """Schreibt css/fonts.css mit den Namen und Dateinamen aus sources/config.py."""
    from urllib.parse import quote
    D, T, C, M = config.DISPLAY_NAME, config.TEXT_NAME, config.CURSIVE_NAME, config.MONO_NAME
    S, SC = config.SERIF_NAME, config.SERIF_KURSIV_NAME
    url = lambda art: "../fonts/webfonts/" + quote(namen.variabel_datei(config, art) + ".woff2")

    def face(familie, art, gewicht, stil):
        return ('@font-face {\n  font-family: "%s";\n  src: url("%s") format("woff2");\n  font-weight: %s;\n'
                '  font-style: %s;\n  font-display: swap;\n}\n' % (familie, url(art), gewicht, stil))

    z = []
    z.append("/* %s – Einbindung im Web.\n   Automatisch erzeugt von scripts/build.py aus sources/config.py.\n"
             "   Die Dateien liegen lokal in ../fonts/webfonts; es wird kein CDN benutzt.\n"
             "   Eingebunden sind die variablen Fonts (eine Datei je Familie, Achse wght). */\n" % aufzaehlung(alle_namen()))
    z.append(face(D, "display", "200 900", "normal"))
    z.append(face(T, "text", "200 700", "normal"))
    z.append('/* Die Kursive ist doppelt erreichbar: als font-style: italic der Familie "%s" … */' % T)
    z.append(face(T, "cursive", "200 700", "italic"))
    z.append("/* … und unter ihrem eigenen Namen. */")
    z.append(face(C, "cursive", "200 700", "normal"))
    z.append("/* Dicktengleich, für Code, Kennungen und Tabellen. */")
    z.append(face(M, "mono", "200 700", "normal"))
    z.append('/* Serifenschrift; ihre Kursive ebenso doppelt: als font-style: italic der Familie "%s" … */' % S)
    z.append(face(S, "serif", "200 700", "normal"))
    z.append(face(S, "serifcursive", "200 700", "italic"))
    z.append("/* … und unter ihrem eigenen Namen. */")
    z.append(face(SC, "serifcursive", "200 700", "normal"))
    z.append(':root {\n  --font-display: "%s", "%s", system-ui, sans-serif;\n'
             '  --font-text: "%s", system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;\n'
             '  --font-cursive: "%s", "%s", system-ui, sans-serif;\n'
             '  --font-mono: "%s", ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace;\n'
             '  --font-serif: "%s", Georgia, "Times New Roman", serif;\n'
             '  --font-weight-text: %d;   /* voreingestelltes Gewicht für Fließtext: %s */\n'
             '  --font-weight-serif: %d;  /* voreingestelltes Gewicht von %s: %s */\n}\n'
             % (D, T, T, C, T, M, S, dict(modul("text")[0].INSTANZEN)[config.TEXT_STANDARD], config.TEXT_STANDARD,
                dict(modul("serif")[0].INSTANZEN)[config.SERIF_STANDARD], S, config.SERIF_STANDARD))
    z.append("/* Hilfsklassen für die OpenType-Features */\n"
             ".mediaevalziffern { font-variant-numeric: oldstyle-nums; }\n"
             ".tabellenziffern  { font-variant-numeric: tabular-nums; }\n"
             ".null-gestrichen  { font-variant-numeric: slashed-zero; }\n"
             '.zeitmarke        { font-feature-settings: "ss01"; }\n'
             '.versalsatz       { font-feature-settings: "case"; text-transform: uppercase; }\n')
    os.makedirs(os.path.join(WURZEL, "css"), exist_ok=True)
    with open(os.path.join(WURZEL, "css", "fonts.css"), "w") as f:
        f.write("\n".join(z))
    # Dieselbe Datei mit eingebetteten Fonts: jede WOFF2 steht als Daten-URL in der CSS-Datei.
    # Der Inhalt lässt sich in ein <style>-Element kopieren; die Seite braucht dann keine Font-Dateien.
    import base64
    web = os.path.join(WURZEL, "fonts", "webfonts")
    daten = {}
    for art in REIHENFOLGE:
        pfad = os.path.join(web, namen.variabel_datei(config, art) + ".woff2")
        if not os.path.exists(pfad):
            log("css/fonts-eingebettet.css übersprungen (es fehlen Fonts)")
            return
        with open(pfad, "rb") as f:
            daten[url(art)] = "data:font/woff2;base64," + base64.b64encode(f.read()).decode("ascii")
    text = "\n".join(z)
    for alt, neu in daten.items():
        text = text.replace(alt, neu)
    text = text.replace("   Die Dateien liegen lokal in ../fonts/webfonts; es wird kein CDN benutzt.\n",
                        "   Die Fonts sind als WOFF2 in dieser Datei eingebettet (Daten-URLs); es werden keine\n"
                        "   weiteren Dateien und kein CDN gebraucht. Für eine einzelne HTML-Seite den Inhalt in ein\n"
                        "   <style>-Element kopieren.\n")
    with open(os.path.join(WURZEL, "css", "fonts-eingebettet.css"), "w") as f:
        f.write(text)


# ------------------------------------------------------------------ 4. Ablauf
def main():
    ap = argparse.ArgumentParser(description="Baut %s." % aufzaehlung(alle_namen()))
    ap.add_argument("--nur", choices=REIHENFOLGE, action="append")
    ap.add_argument("--ohne-vorschau", action="store_true")
    ap.add_argument("--ohne-pruefung", action="store_true")
    ap.add_argument("--ohne-hinting", action="store_true")
    a = ap.parse_args()
    import nachbearbeitung
    arten = a.nur or REIHENFOLGE
    os.environ["SOURCE_DATE_EPOCH"] = ZEITSTEMPEL
    t0 = time.time()
    if not a.nur:
        # Vollbau: alte Font-Dateien entfernen (zum Beispiel nach einer Umbenennung)
        for unter in ("ttf", "otf", "variable", "webfonts", "standard"):
            ordner = os.path.join(WURZEL, "fonts", unter)
            if os.path.exists(ordner):
                shutil.rmtree(ordner)
        if os.path.exists(nachbearbeitung.HINTING_BERICHT):
            os.remove(nachbearbeitung.HINTING_BERICHT)      # sonst bleiben Zeilen alter Dateinamen stehen
    for art in arten:
        ds, glyphen, kerndaten = quellen(art)
        aus = baue_fonts(art, ds)
        nachbearbeitung.alles(art, aus, hinting=not a.ohne_hinting)
    magisk_paket()
    apple_profil()
    css_schreiben()
    if not a.ohne_vorschau:
        import specimen
        specimen.main(arten)
    if not a.ohne_pruefung:
        import check
        ok = check.main([])
        if not ok:
            raise SystemExit(1)
    log("fertig nach %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
