![Moritz Pulse, Moritz Beat, Moritz Beat-Cursive](specimen/kopf-hell.svg#gh-light-mode-only)
![Moritz Pulse, Moritz Beat, Moritz Beat-Cursive](specimen/kopf-dunkel.svg#gh-dark-mode-only)

# Moritz Fonts

Zwei eigene Schriftfamilien und eine Kursive für Made by Moritz, von Grund auf selbst konstruiert: Quellen als Python-Skripte, UFO-Master, fertige TTF, Webfonts, Vorschauen und Installationspakete.

| Schrift | Wofür | Schnitte |
|---|---|---|
| **Moritz Pulse** (Display) | Titel, Überschriften, große Schrift | ExtraLight 200, Regular 400, Bold 700, Black 900; variabel `wght` 200–900 |
| **Moritz Beat** (Text) | Fließtext und Oberflächen: Websites, Apps, Betriebssystem, Handy | ExtraLight 200, Light 300, Regular 400, Medium 500, SemiBold 600, Bold 700; variabel `wght` 200–700 |
| **Moritz Beat-Cursive** (Kursive) | Hervorhebungen im Fließtext | dieselben sechs Schnitte wie Moritz Beat; variabel `wght` 200–700 |

![Moritz Pulse](specimen/vorschau-display-hell.png#gh-light-mode-only)
![Moritz Pulse](specimen/vorschau-display-dunkel.png#gh-dark-mode-only)

![Moritz Beat](specimen/vorschau-text-hell.png#gh-light-mode-only)
![Moritz Beat](specimen/vorschau-text-dunkel.png#gh-dark-mode-only)

![Moritz Beat-Cursive](specimen/vorschau-cursive-hell.png#gh-light-mode-only)
![Moritz Beat-Cursive](specimen/vorschau-cursive-dunkel.png#gh-dark-mode-only)

## Herunterladen

Die fertigen Pakete stehen unter [Releases](../../releases/latest):

| Datei | Inhalt |
|---|---|
| `MoritzFonts-1.0.zip` | alles zum Benutzen: TTF, OTF, variable Fonts, WOFF2, CSS, Installationshilfen, Beispielseite, Schriftprobe |
| `MoritzPulse-1.0.zip` | nur Moritz Pulse (TTF, OTF, variabel, WOFF2) |
| `MoritzBeat-1.0.zip` | Moritz Beat mit Moritz Beat-Cursive (TTF, OTF, variabel, WOFF2) |
| `MoritzFonts-Web-1.0.zip` | nur Web: WOFF2, `css/fonts.css`, `css/fonts-eingebettet.css`, Beispielseite |
| `MoritzFonts-SVG-1.0.zip` | jedes Zeichen jedes Schnitts als SVG, dazu alle Vorschau-Blätter |
| `MoritzFonts-Quellen-1.0.zip` | alles zum Selberbauen und Nachprüfen: Rezepte, UFO-Master, Skripte, Herkunftsnachweis, Prüfbericht |
| `fonts-eingebettet-1.0.css` | CSS mit eingebetteten Fonts, zum Einfügen in eine einzelne HTML-Seite |
| `moritz-fonts-magisk-1.0.zip` | Magisk-Modul für Android |
| `moritz-fonts-1.0.mobileconfig` | Profil für iOS, iPadOS und macOS |
| `schriftprobe-1.0.html` | anklickbare Schriftprobe, eine Datei |

Dieselben Dateien liegen auch im Repo: [`fonts/`](fonts/), [`css/`](css/), [`install/`](install/).

## Schriftprobe

Zum Durchsehen aller Zeichen gibt es zwei Wege:

- [`specimen/schriftprobe.html`](specimen/schriftprobe.html) – herunterladen und im Browser öffnen. Je Zeichen ein Block mit drei Zeilen (Pulse, Beat, Beat-Cursive), jede Zeile zeigt alle Schnitte, die Größe ist einstellbar. Ein Klick auf ein Zeichen nennt Codepunkt, Glyphenname, Schrift und Schnitt; gemerkte Zeichen lassen sich als Liste kopieren. Die Datei braucht keine weiteren Dateien, die Fonts sind eingebettet.
- [`specimen/uebersicht-alle-hell.png`](specimen/uebersicht-alle-hell.png) – alle Glyphen aller 16 Schnitte nebeneinander als Bild, je Familie auch einzeln (`uebersicht-display`, `uebersicht-text`, `uebersicht-cursive`, hell und dunkel).

Die vollständige Liste der Codepunkte steht in [`docs/ZEICHEN.md`](docs/ZEICHEN.md), alle weiteren Blätter liegen in [`specimen/`](specimen/), jedes Zeichen einzeln als SVG in [`svg/`](svg/).

## Was abgedeckt ist

| Bereich | Stand |
|---|---|
| Zeichen | 443 Codepunkte je Schnitt: Basis-Latein, Latin-1, Latin Extended-A (alle west-, mittel- und osteuropäischen Sprachen mit lateinischer Schrift, Türkisch, Rumänisch), Typografie, Währung mit € und ₿, Mathematik, Hoch- und Tiefstellung, Brüche, Pfeile, Oberflächen-Symbole, kombinierende Akzente |
| Features | Kerning, Akzentpositionierung, Mediäval- und Tabellenziffern, durchgestrichene Null, Brüche, Hoch-/Tiefstellung, Versal-Satzzeichen, Ordinalzeichen, Zeitmarken-O |
| Web | variable und statische WOFF2, `css/fonts.css`, Beispielseite in [`beispiel/`](beispiel/); in Chromium geprüft |
| Formate | TTF (statisch, mit Hinting), OTF (statisch, CFF), variable TTF, WOFF2 (statisch und variabel), CSS mit eingebetteten Fonts, jedes Zeichen als SVG |
| Windows | statische TTF mit Hinting, Anleitung samt Ersetzen der Systemschrift |
| macOS, iOS, iPadOS | TTF oder OTF und ein Konfigurationsprofil mit allen Schnitten |
| Linux | TTF oder OTF, fontconfig-Datei für die Standardschrift |
| Android | Magisk-Modul, Hinweise für Samsung ohne Root |
| Weiterarbeit | UFO-Master und Designspace für Fontra, FontForge, Glyphs |

Nicht enthalten: Monospace, Griechisch und Kyrillisch (nur π, Ω, Δ, μ), Kapitälchen, Ligaturen, Emoji, eine Kursiv-Achse im variablen Font. Was auf echten Geräten noch ungeprüft ist, steht in [`docs/PRUEFUNG.md`](docs/PRUEFUNG.md).

## Die Kursive

Moritz Beat-Cursive ist Moritz Beat eins zu eins, nur um 10 Grad geneigt: dieselben Formen, dieselben Dickten. Geneigt wird die Mittellinie der Striche, erst danach entsteht der Umriss; die Strichstärken bleiben dadurch gleichmäßig, anders als bei einem nachträglich schräggestellten Font. Geneigt sind nur Buchstaben und Ziffern. Satzzeichen, Symbole, Währung, Pfeile, `@` und `™` stammen unverändert aus dem gleich schweren Schnitt von Moritz Beat und liegen in den Dateien der Kursiven, damit auch außerhalb des Webs nichts aus einer Systemschrift nachrückt.

In Programmen ist sie der kursive Stil der Familie „Moritz Beat“: Die Kursiv-Schaltfläche und `font-style: italic` greifen von selbst auf sie zu. Wer sie lieber als eigene Familie führt, stellt in `sources/config.py` `CURSIVE_EIGENE_FAMILIE = True` und baut neu.

## Einbindung im Web

Die Schriften immer lokal ausliefern, nicht über ein CDN. `css/fonts.css` bindet die drei variablen WOFF2-Dateien aus `fonts/webfonts` ein und setzt `font-display: swap`.

```html
<link rel="stylesheet" href="css/fonts.css">
```

```css
:root {
  --font-display: "Moritz Pulse", "Moritz Beat", system-ui, sans-serif;
  --font-text: "Moritz Beat", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
}

body {
  font-family: var(--font-text);
  font-weight: 400;
}

h1,
h2,
h3 {
  font-family: var(--font-display);
  font-weight: 700;
}

em {
  font-style: italic; /* greift auf Moritz Beat-Cursive zu */
}
```

Soll eine Seite ohne weitere Dateien auskommen, stehen die drei variablen Fonts als Daten in `css/fonts-eingebettet.css` (rund 0,4 MB). Den Inhalt in ein `<style>`-Element der Seite kopieren oder die Datei einbinden:

```html
<link rel="stylesheet" href="css/fonts-eingebettet.css">
```

Das Web-Format ist in beiden Fällen WOFF2; alle heutigen Browser lesen es.

Die Kursive ist zusätzlich unter ihrem eigenen Namen erreichbar: `font-family: "Moritz Beat-Cursive"`. Für ältere Browser ohne variable Fonts liegen alle Schnitte auch einzeln als WOFF2 in `fonts/webfonts`. Eine vollständige Seite zum Abschauen steht in [`beispiel/index.html`](beispiel/index.html).

## OpenType-Features

```css
.preis   { font-variant-numeric: oldstyle-nums; }   /* onum: Mediävalziffern */
.tabelle { font-variant-numeric: tabular-nums; }    /* tnum: Tabellenziffern */
.code    { font-variant-numeric: slashed-zero; }    /* zero: durchgestrichene Null */
.marke   { font-feature-settings: "ss01"; }         /* ss01: O mit Zeitmarke, nur Moritz Pulse */
```

Dazu kommen `case` (höher gestellte Satzzeichen im Versalsatz), `frac`, `sups`, `subs` und `ordn`. Kerning und Akzentpositionierung sind immer aktiv.

## Installation

- **Windows**: die Dateien aus `fonts/ttf` markieren, Rechtsklick, „Für alle Benutzer installieren“. Mehr, auch zum Ersetzen der Systemschrift: [`install/windows.md`](install/windows.md).
- **macOS**: die Dateien aus `fonts/ttf` doppelklicken und in der Schriftsammlung installieren: [`install/apple/`](install/apple/).
- **iOS und iPadOS**: das Profil `install/apple/moritz-fonts.mobileconfig` öffnen und in den Einstellungen installieren: [`install/apple/`](install/apple/).
- **Linux**: `fonts/ttf/*.ttf` nach `~/.local/share/fonts/moritz/` kopieren, `fc-cache -f`. Mit der fontconfig-Datei wird Moritz Beat zur Standardschrift: [`install/linux/`](install/linux/).
- **Android**: Magisk-Modul `install/android/moritz-fonts-magisk.zip` für Geräte mit Root, dazu Hinweise für Samsung ohne Root: [`install/android/`](install/android/).

Die statischen TTF in `fonts/ttf` sind mit ttfautohint gehintet, die variablen in `fonts/variable` ungehintet. Dieselben Schnitte liegen als OTF in `fonts/otf` (kubische Umrisse wie in den Quellen, ohne Stamm-Hints); für kleine Schrift auf Windows sind die TTF die bessere Wahl. Je Familie nur ein Format installieren: TTF, OTF oder die variablen Dateien, nicht mehrere zugleich.

## Selbst bauen

Voraussetzungen: Python 3 (getestet mit 3.13) und die Pakete aus `requirements.txt` (nur Open-Source-Werkzeuge, Versionen festgeschrieben).

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python3 scripts/build.py
```

Der eine Befehl schreibt aus den Rezepten in `sources/` alles neu: UFO-Master, `features.fea` und Designspace je Familie, die Fonts in `fonts/` (TTF, OTF, variabel, WOFF2), `css/fonts.css` und `css/fonts-eingebettet.css`, das Magisk-Modul, das Apple-Profil, die Vorschauen in `svg/` und `specimen/`, dazu `docs/ZEICHEN.md` und `docs/PRUEFUNG.md`. Namen, Copyright und Lizenzangaben stehen an einer Stelle: `sources/config.py`. Alle Dateinamen leiten sich daraus ab.

| Befehl | Zweck |
|---|---|
| `python3 scripts/build.py --nur text` | nur eine Familie bauen (`display`, `text`, `cursive`) |
| `python3 scripts/specimen.py` | nur die Vorschauen neu erzeugen |
| `python3 scripts/check.py --fontbakery` | Prüfung einschließlich fontbakery |
| `python3 scripts/release.py` | Pakete einer Veröffentlichung nach `dist/` packen |
| `python3 scripts/entwurf.py aus.svg text:400:"Hallo"` | schnelle Probe direkt aus den Rezepten, ohne Font-Bau |

Wie die Formen entstehen, steht in [`docs/DESIGN.md`](docs/DESIGN.md). Die UFO-Master und Designspace-Dateien in `sources/*/` lassen sich in Fontra, FontForge oder Glyphs öffnen; sie werden bei jedem Bau überschrieben.

## Umstieg im Styleguide

Die fünf fremden Schriften in `madebymoritz/styleguide-for-all` werden in Überschriften und Fließtext so ersetzt:

| Heute | Marke | Künftig |
|---|---|---|
| Poppins 600 / 700 | Made by Moritz | Überschriften: Moritz Pulse Bold 700. Text und Oberfläche: Moritz Beat Regular 400, Hervorhebung SemiBold 600 |
| Outfit Medium | Moritzsoft | Moritz Beat Medium 500 |
| Outfit Black | Moritzsoft | Moritz Pulse Black 900 |
| Syne 400 | LayerNX Classic | Moritz Beat Regular 400 |
| Syne 700 / 800 | LayerNX Classic, MoritzLabs | Moritz Pulse Bold 700 / Black 900 |
| Space Mono, soweit für Überschriften und Text benutzt | LayerNX Classic, MoritzLabs | Beschriftungen und Werte: Moritz Beat Regular 400 mit Tabellenziffern (`tnum`), für die Null in Kennungen `zero`. Für Code bleibt eine Monospace-Schrift nötig; sie ist nicht Teil dieses Repos |
| Nunito Black | 343.im | Moritz Pulse Black 900, Text in Moritz Beat |

Kursiver Text läuft überall in Moritz Beat-Cursive. Die Logos und Wortmarken bleiben unverändert; sie sind in Pfade umgewandelt.

## Lizenz und Herkunft

Die Schriften stehen unter der Moritz Open License (MOL) 1.0, siehe [`LICENSE.md`](LICENSE.md) oder als reine Textdatei [`MOL1.0.txt`](MOL1.0.txt).

Alle Formen sind aus eigener Geometrie entstanden, ohne fremde Schriftdaten – der Nachweis steht in [`docs/HERKUNFT.md`](docs/HERKUNFT.md).
