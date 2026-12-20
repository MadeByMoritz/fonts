#!/usr/bin/env python3
# Author: Moritz
# Packt die fertigen Dateien zu den Paketen einer Veröffentlichung nach dist/.
# Vorher muss scripts/build.py gelaufen sein. Die Pakete behalten die Ordner des
# Repos, damit css/fonts.css und die Beispielseite ohne Änderung funktionieren.
#
#   python3 scripts/release.py            Pakete schreiben und auflisten
#
# Die Versionsnummer stammt aus sources/config.py (VERSION "1.300" -> Paket "1.3").
import os
import shutil
import sys
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.normpath(os.path.join(HIER, ".."))
sys.path.insert(0, os.path.join(WURZEL, "sources"))

import config                       # noqa: E402
from baukasten import namen         # noqa: E402

DIST = os.path.join(WURZEL, "dist")
DATUM = (2026, 12, 14, 0, 0, 0)     # fester Zeitstempel: gleicher Stand, gleiche Pakete
LIZENZ = ["LICENSE.md", "MOL1.0.txt"]


def log(*a):
    print("[release]", *a, flush=True)


def kurzversion():
    """Versionsnummer der Pakete: '1.000' -> '1.0', '1.200' -> '1.2', '1.210' -> '1.2.1'.
    Erste Nachkommastelle = Unterversion, der Rest = Korrekturstand."""
    major, minor = config.VERSION.split(".")
    korrektur = minor[1:].rstrip("0")
    return "%s.%s" % (major, minor[0]) + (".%s" % korrektur if korrektur else "")


def dateien(*pfade):
    """Pfade relativ zur Wurzel. Ordner werden vollständig aufgenommen."""
    out = []
    for m in pfade:
        p = os.path.join(WURZEL, m)
        if not os.path.exists(p):
            raise SystemExit("[release] fehlt: %s – erst scripts/build.py ausführen" % m)
        if os.path.isdir(p):
            for wurzel, ordner, namen_ in sorted(os.walk(p)):
                ordner[:] = [o for o in ordner if o != "__pycache__"]
                out += [os.path.join(wurzel, n) for n in sorted(namen_) if not n.endswith(".pyc")]
        else:
            out.append(p)
    return [os.path.relpath(p, WURZEL).replace(os.sep, "/") for p in out]


def packe(name, liste):
    ziel = os.path.join(DIST, name)
    ordner = name[:-4]
    with zipfile.ZipFile(ziel, "w") as z:
        for rel in sorted(set(liste)):
            zi = zipfile.ZipInfo("%s/%s" % (ordner, rel), DATUM)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            with open(os.path.join(WURZEL, rel), "rb") as f:
                z.writestr(zi, f.read())
    log("%-34s %5d Dateien, %6.1f MB" % (name, len(set(liste)), os.path.getsize(ziel) / 1e6))
    return ziel


def familie(stamm):
    """Alle Font-Dateien einer Familie: Dateistamm, dann Bindestrich (statisch) oder Klammer (variabel)."""
    return [p for p in dateien("fonts/ttf", "fonts/otf", "fonts/variable", "fonts/webfonts")
            if os.path.basename(p).startswith((stamm + "-", stamm + "["))]


def main():
    v = kurzversion()
    shutil.rmtree(DIST, ignore_errors=True)
    os.makedirs(DIST)
    pulse = namen.dateistamm(config, "display")
    beat = namen.dateistamm(config, "text")
    mono = namen.dateistamm(config, "mono")
    rhythm = namen.dateistamm(config, "serif")

    # 1. Alles für Anwender: Fonts (TTF, OTF, variabel, WOFF2), CSS, Installation, Beispielseite, Schriftprobe
    packe("MoritzFonts-%s.zip" % v, dateien(
        "fonts/ttf", "fonts/otf", "fonts/variable", "fonts/webfonts", "css", "install", "beispiel",
        "specimen/schriftprobe.html", "README.md", "CHANGELOG.md", *LIZENZ))
    # 2. Je Familie einzeln (jede Kursive gehört zur Familie ihrer aufrechten Schrift)
    packe("%s-%s.zip" % (pulse, v), familie(pulse) + dateien(*LIZENZ))
    packe("%s-%s.zip" % (beat, v), familie(beat) + dateien(*LIZENZ))
    packe("%s-%s.zip" % (mono, v), familie(mono) + dateien(*LIZENZ))
    packe("%s-%s.zip" % (rhythm, v), familie(rhythm) + dateien(*LIZENZ))
    # 3. Nur Web: WOFF2, CSS und Beispielseite
    packe("MoritzFonts-Web-%s.zip" % v, dateien("fonts/webfonts", "css", "beispiel", *LIZENZ))
    # 4. Alle Zeichen als SVG (je Schnitt ein Ordner) und alle Vorschau-Blätter
    packe("MoritzFonts-SVG-%s.zip" % v, dateien("svg", "specimen", *LIZENZ))
    # 5. Alles zum Selberbauen und Nachprüfen: Rezepte, UFO-Master, Skripte, Herkunftsnachweis
    packe("MoritzFonts-Quellen-%s.zip" % v, dateien(
        "sources", "scripts", "docs", "ci", "requirements.txt", "README.md", "CHANGELOG.md", *LIZENZ))
    # 6. Standard-Dateien: je Familie eine einzelne TTF ohne Stilnamen, direkt im Release.
    #    Sie stehen bewusst in keinem Paket: Wer sie neben den Schnitten der Familie installiert,
    #    hätte denselben Familiennamen doppelt.
    for rel in dateien("fonts/standard"):
        shutil.copyfile(os.path.join(WURZEL, rel), os.path.join(DIST, os.path.basename(rel)))
        log("%-34s Standard-Datei" % os.path.basename(rel))
    # 7. Einzeldateien, die man direkt öffnet
    for rel, neu in (("install/android/moritz-fonts-magisk.zip", "moritz-fonts-magisk-%s.zip" % v),
                     ("install/apple/moritz-fonts.mobileconfig", "moritz-fonts-%s.mobileconfig" % v),
                     ("css/fonts-eingebettet.css", "fonts-eingebettet-%s.css" % v),
                     ("specimen/schriftprobe.html", "schriftprobe-%s.html" % v)):
        shutil.copyfile(os.path.join(WURZEL, rel), os.path.join(DIST, neu))
        log("%-34s Einzeldatei" % neu)
    log("fertig: dist/ (Version %s)" % v)


if __name__ == "__main__":
    main()
