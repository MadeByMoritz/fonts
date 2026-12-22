![Moritz Pulse, Moritz Beat, Moritz Beat Italic, Moritz Code, Moritz Rhythm, Moritz Rhythm Italic](specimen/kopf-hell.svg#gh-light-mode-only)
![Moritz Pulse, Moritz Beat, Moritz Beat Italic, Moritz Code, Moritz Rhythm, Moritz Rhythm Italic](specimen/kopf-dunkel.svg#gh-dark-mode-only)

# Moritz Fonts

Vier eigene Schriftfamilien und zwei Kursiven für Made by Moritz, von Grund auf selbst konstruiert: Quellen als Python-Skripte, UFO-Master, fertige TTF, Webfonts, Vorschauen und Installationspakete.

| Schrift | Wofür | Schnitte |
|---|---|---|
| **Moritz Pulse** (Display) | Titel, Überschriften, große Schrift | ExtraLight 200, Regular 400, Medium 500, Bold 700, Black 900; variabel `wght` 200–900 |
| **Moritz Beat** (Text) | Fließtext und Oberflächen: Websites, Apps, Betriebssystem, Handy | ExtraLight 200, Light 300, Regular 400, Medium 500, SemiBold 600, Bold 700; variabel `wght` 200–700 |
| **Moritz Beat Italic** (Kursive) | Hervorhebungen im Fließtext; Moritz Beat eins zu eins, nur geneigt | dieselben sechs Gewichte wie Moritz Beat; variabel `wght` 200–700 |
| **Moritz Code** (dicktengleich) | Code, Terminal, Kennungen, Tabellen; baut auf Moritz Beat auf, ist aber dünner und technischer | ExtraLight 200 bis Bold 700 in sechs Stufen; variabel `wght` 200–700 |
| **Moritz Rhythm** (Serifenschrift) | Lesetexte: Bücher, Artikel, Briefe; baut auf Moritz Beat auf, mit Kontrast, geometrischen Keilserifen und Tropfen | dieselben sechs Gewichte wie Moritz Beat; variabel `wght` 200–700 |
| **Moritz Rhythm Italic** (Kursive) | Hervorhebungen im Lesetext; Moritz Rhythm eins zu eins, nur geneigt | dieselben sechs Gewichte; variabel `wght` 200–700 |
| **Moritz Groove** (Ausweichschrift) | springt ein, wo Moritz Beat keine Zeichen hat: Kyrillisch, Griechisch, Arabisch, Hebräisch, Japanisch, Chinesisch, Koreanisch und weitere Schriften, dazu Mathematik und Symbole; mehr in [`groove/`](groove/README.md) | dieselben sechs Gewichte wie Moritz Beat, ohne Kursive; variabel `wght` 200–700 |

![Moritz Pulse](specimen/vorschau-display-hell.png#gh-light-mode-only)
![Moritz Pulse](specimen/vorschau-display-dunkel.png#gh-dark-mode-only)

![Moritz Beat](specimen/vorschau-text-hell.png#gh-light-mode-only)
![Moritz Beat](specimen/vorschau-text-dunkel.png#gh-dark-mode-only)

![Moritz Beat Italic](specimen/vorschau-cursive-hell.png#gh-light-mode-only)
![Moritz Beat Italic](specimen/vorschau-cursive-dunkel.png#gh-dark-mode-only)

![Moritz Code](specimen/vorschau-mono-hell.png#gh-light-mode-only)
![Moritz Code](specimen/vorschau-mono-dunkel.png#gh-dark-mode-only)

![Moritz Rhythm](specimen/vorschau-serif-hell.png#gh-light-mode-only)
![Moritz Rhythm](specimen/vorschau-serif-dunkel.png#gh-dark-mode-only)

![Moritz Rhythm Italic](specimen/vorschau-serifcursive-hell.png#gh-light-mode-only)
![Moritz Rhythm Italic](specimen/vorschau-serifcursive-dunkel.png#gh-dark-mode-only)

## Herunterladen

Die fertigen Pakete stehen unter [Releases](../../releases/latest):

| Datei | Inhalt |
|---|---|
| `MoritzBeat.ttf` | Standard-Datei: Moritz Beat in Light als einzelne TTF |
| `MoritzCode.ttf` | Standard-Datei: Moritz Code in Light als einzelne TTF |
| `MoritzPulse.ttf` | Standard-Datei: Moritz Pulse in Medium als einzelne TTF |
| `MoritzRhythm.ttf` | Standard-Datei: Moritz Rhythm in Light als einzelne TTF |
| `MoritzFonts-1.3.zip` | alles zum Benutzen: TTF, OTF, variable Fonts, WOFF2, CSS, Installationshilfen, Beispielseite, Schriftprobe |
| `MoritzPulse-1.3.zip` | nur Moritz Pulse (TTF, OTF, variabel, WOFF2) |
| `MoritzBeat-1.3.zip` | Moritz Beat mit der Kursiven (TTF, OTF, variabel, WOFF2) |
| `MoritzCode-1.3.zip` | nur Moritz Code (TTF, OTF, variabel, WOFF2) |
| `MoritzRhythm-1.3.zip` | Moritz Rhythm mit der Kursiven (TTF, OTF, variabel, WOFF2) |
| `MoritzFonts-Web-1.3.zip` | nur Web: WOFF2, `css/fonts.css`, `css/fonts-eingebettet.css`, Beispielseite |
| `MoritzFonts-SVG-1.3.zip` | jedes Zeichen jedes Schnitts als SVG, dazu alle Vorschau-Blätter |
| `MoritzFonts-Quellen-1.3.zip` | alles zum Selberbauen und Nachprüfen: Rezepte, UFO-Master, Skripte, Herkunftsnachweis, Prüfbericht |
| `fonts-eingebettet-1.3.css` | CSS mit eingebetteten Fonts, zum Einfügen in eine einzelne HTML-Seite |
| `moritz-fonts-magisk-1.3.zip` | Magisk-Modul für Android |
| `moritz-fonts-1.3.mobileconfig` | Profil für iOS, iPadOS und macOS |
| `schriftprobe-1.3.html` | anklickbare Schriftprobe, eine Datei |

Die vier Standard-Dateien sind für alle gedacht, die nur eine Datei je Schrift wollen. Sie heißen im Schriftmenü schlicht „Moritz Beat“, „Moritz Code“, „Moritz Pulse“ und „Moritz Rhythm“ und enthalten genau einen Schnitt. Bitte nicht zusätzlich zu den Schnitten aus den Paketen installieren: Der Familienname wäre dann doppelt vergeben.

Dieselben Dateien liegen auch im Repo: [`fonts/`](fonts/) (Standard-Dateien in `fonts/standard`), [`css/`](css/), [`install/`](install/).

## Schriftprobe

Zum Durchsehen aller Zeichen gibt es zwei Wege:

- [`specimen/schriftprobe.html`](specimen/schriftprobe.html) – herunterladen und im Browser öffnen. Je Zeichen ein Block mit sechs Zeilen (Pulse, Beat, Beat Italic, Code, Rhythm, Rhythm Italic), jede Zeile zeigt alle Schnitte, die Größe ist einstellbar. Ein Klick auf ein Zeichen nennt Codepunkt, Glyphenname, Schrift und Schnitt; gemerkte Zeichen lassen sich als Liste kopieren. Die Datei braucht keine weiteren Dateien, die Fonts sind eingebettet.
- [`specimen/uebersicht-alle-hell.png`](specimen/uebersicht-alle-hell.png) – alle Glyphen aller 35 Schnitte nebeneinander als Bild, je Familie auch einzeln (`uebersicht-display`, `uebersicht-text`, `uebersicht-cursive`, `uebersicht-mono`, `uebersicht-serif`, `uebersicht-serifcursive`, hell und dunkel).

Die vollständige Liste der Codepunkte steht in [`docs/ZEICHEN.md`](docs/ZEICHEN.md), alle weiteren Blätter liegen in [`specimen/`](specimen/), jedes Zeichen einzeln als SVG in [`svg/`](svg/).

## Was abgedeckt ist

| Bereich | Stand |
|---|---|
| Zeichen | 443 Codepunkte je Schnitt: Basis-Latein, Latin-1, Latin Extended-A (alle west-, mittel- und osteuropäischen Sprachen mit lateinischer Schrift, Türkisch, Rumänisch), Typografie, Währung mit € und ₿, Mathematik, Hoch- und Tiefstellung, Brüche, Pfeile, Oberflächen-Symbole, kombinierende Akzente |
| Features | Kerning, Akzentpositionierung, Mediäval- und Tabellenziffern, durchgestrichene Null, Brüche, Hoch-/Tiefstellung, Versal-Satzzeichen, Ordinalzeichen, Zeitmarken-O |
| Web | variable und statische WOFF2, `css/fonts.css`, Beispielseite in [`beispiel/`](beispiel/); in Chromium geprüft |
| Formate | TTF (statisch, mit Hinting), OTF (statisch, CFF, mit Hinting), variable TTF, WOFF2 (statisch und variabel), CSS mit eingebetteten Fonts, jedes Zeichen als SVG |
| Windows | statische TTF mit Hinting, Anleitung samt Ersetzen der Systemschrift |
| macOS, iOS, iPadOS | TTF oder OTF und ein Konfigurationsprofil mit allen Schnitten |
| Linux | TTF oder OTF, fontconfig-Datei für die Standardschrift |
| Android | Magisk-Modul, Hinweise für Samsung ohne Root |
| Weiterarbeit | UFO-Master und Designspace für Fontra, FontForge, Glyphs |

Nicht enthalten: ein kursives Moritz Code, Griechisch und Kyrillisch (nur π, Ω, Δ, μ), Kapitälchen, Ligaturen, Emoji, eine Kursiv-Achse im variablen Font. Was auf echten Geräten noch ungeprüft ist, steht in [`docs/PRUEFUNG.md`](docs/PRUEFUNG.md).

## Die Kursiven

Moritz Beat Italic ist Moritz Beat eins zu eins, nur um 10 Grad geneigt: dieselben Formen, dieselben Dickten, dasselbe Kerning. Geneigt ist jede Glyphe, auch Satzzeichen, Symbole, Währung, Pfeile und Akzente. Wo es geht, wird die Mittellinie der Striche geneigt und erst danach der Umriss gezogen; die Strichstärken bleiben dadurch gleichmäßig, anders als bei einem nachträglich schräggestellten Font.

In Programmen ist sie der kursive Stil der Familie „Moritz Beat“: Die Kursiv-Schaltfläche und `font-style: italic` greifen von selbst auf sie zu. Die Dateien heißen `MoritzBeat-Italic`, `MoritzBeat-BoldItalic`, `MoritzBeat-LightItalic` und so weiter.

Moritz Rhythm Italic entsteht genauso: Moritz Rhythm eins zu eins, um 10 Grad geneigt, Serifen, Bärte und Tropfen neigen sich mit. Sie ist der kursive Stil der Familie „Moritz Rhythm“; die Dateien heißen `MoritzRhythm-Italic`, `MoritzRhythm-BoldItalic` und so weiter.

## Moritz Rhythm

Moritz Rhythm ist die Serifenschrift für Lesetexte. Sie baut auf Moritz Beat auf: dieselben Skelette, Höhen, Breiten und Zeilenmaße, sodass sich beide Schriften in einer Zeile mischen lassen. Eigen sind der Stift und die Strichenden: Senkrechte sind kräftig, Waagerechte fein, Schrägen von links unten nach rechts oben dünn. Die Serifen sind geometrische Keile: flache Unterseite, gerade Oberseite, die zur Spitze dünner wird, und jede Ecke kontrolliert gerundet, sodass die Serife ohne Knick in den Stamm übergeht. Kleinbuchstaben tragen oben links eine leicht fallende Kopfserife, die Arme von E, F, L, T und Z senkrechte Keile. An a, c, f, r, j, J und mehreren Ziffern wachsen runde Tropfen mit einer Kehle aus dem Strich. Eigene Formen haben das zweistöckige g mit Ohr, das J mit Unterlänge, das Q mit geschwungenem Schwanz, C, G und das gerade l. Das voreingestellte Gewicht ist wie bei Moritz Beat Light. Wie die Formen entstehen, steht in [`docs/DESIGN.md`](docs/DESIGN.md).

## Moritz Code

Moritz Code ist die dicktengleiche Schrift für Code, Terminal, Kennungen und Tabellen. Sie baut auf Moritz Beat auf, ist aber dünner und technischer: Regular hat die Strichstärke von Moritz Beat Light, die Rundungen sind etwas eckiger gespannt. Jedes Zeichen steht in einer Zelle von 600 Einheiten, Spalten stehen damit exakt untereinander. Breite Zeichen wie m, w, M und W sind schmaler gezogen, mit gleichbleibender Strichstärke.

Verwechselbare Zeichen sind eigens gezeichnet: I trägt Kopf- und Fußbalken, l eine Fahne und einen Bogen nach rechts, 1 eine Fahne und einen Fuß; die Null ist immer durchgestrichen. Auch i, j, r, f und t haben Fahne, Fuß oder breitere Arme, damit sie die Zelle füllen. Kerning gibt es nicht. Moritz Code ist eine eigene Familie mit sechs Gewichten, ohne Kursive.

## Moritz Groove

Moritz Groove ist die Ausweichschrift zu Moritz Beat für fremde Schriften und Sonderzeichen. Sie steht in der Schriftliste immer hinter Moritz Beat und wird nur für Zeichen benutzt, die dort fehlen. Im Web bindet `css/groove.css` sie ein:

```css
body { font-family: "Moritz Beat", "Moritz Groove", system-ui, sans-serif; }
```

Der variable Webfont ist mit rund 5 MB deutlich größer als die übrigen; Browser laden ihn nur, wenn eine Seite ein solches Zeichen enthält. Die Fonts liegen wie alle anderen in [`fonts/`](fonts/). Quellen, Skripte, Prüfbericht und der eigene Cleanroom-Nachweis liegen in [`groove/`](groove/README.md); welche Sprachen vollständig sind und welche nicht, steht in [`groove/docs/SPRACHEN.md`](groove/docs/SPRACHEN.md). Moritz Groove hat eine eigene Versionsnummer und wird mit `groove/scripts/build.py` gebaut, nicht mit `scripts/build.py`. In den Installationspaketen für Android und Apple ist sie nicht enthalten.

## Voreingestelltes Gewicht

Das voreingestellte Gewicht von Moritz Beat ist **Light 300**. Alle sechs Schnitte bleiben, wie sie sind; Light ist nur die Voreinstellung:

- `css/fonts.css` setzt `--font-weight-text: 300` für Fließtext.
- Der variable Font steht in seiner Standardlage auf Light. Programme, die kein Gewicht angeben, zeigen Light.
- Das Android-Modul und die fontconfig-Datei für Linux liefern Light, wo das System das normale Gewicht anfordert.
- Die Standard-Datei `fonts/standard/MoritzBeat.ttf` enthält Light. Für Moritz Code und Moritz Rhythm ist die Standard-Datei ebenfalls Light, für Moritz Pulse Medium (`STANDARD_SCHNITT` in `sources/config.py`).

Auch bei Moritz Rhythm ist Light 300 die Voreinstellung (`SERIF_STANDARD` in `sources/config.py`; `css/fonts.css` setzt `--font-weight-serif: 300`).

Die Datei `MoritzBeat-Regular` bleibt Regular 400. Wer Regular als Voreinstellung will, stellt in `sources/config.py` `TEXT_STANDARD = "Regular"` und baut neu.

## Einbindung im Web

Die Schriften immer lokal ausliefern, nicht über ein CDN. `css/fonts.css` bindet die sechs variablen WOFF2-Dateien aus `fonts/webfonts` ein und setzt `font-display: swap`.

```html
<link rel="stylesheet" href="css/fonts.css">
```

```css
:root {
  --font-display: "Moritz Pulse", "Moritz Beat", system-ui, sans-serif;
  --font-text: "Moritz Beat", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --font-mono: "Moritz Code", ui-monospace, Menlo, Consolas, monospace;
  --font-serif: "Moritz Rhythm", Georgia, "Times New Roman", serif;
  --font-weight-text: 300;
  --font-weight-serif: 300;
}

body {
  font-family: var(--font-text);
  font-weight: var(--font-weight-text); /* 300: Light ist das voreingestellte Gewicht von Moritz Beat */
}

h1,
h2,
h3 {
  font-family: var(--font-display);
  font-weight: 700;
}

em {
  font-style: italic; /* greift auf Moritz Beat Italic zu */
}

code,
pre,
kbd {
  font-family: var(--font-mono);
}

article {
  font-family: var(--font-serif);
  font-weight: var(--font-weight-serif); /* em darin greift auf Moritz Rhythm Italic zu */
}
```

Soll eine Seite ohne weitere Dateien auskommen, stehen die sechs variablen Fonts als Daten in `css/fonts-eingebettet.css` (rund 1,2 MB). Den Inhalt in ein `<style>`-Element der Seite kopieren oder die Datei einbinden:

```html
<link rel="stylesheet" href="css/fonts-eingebettet.css">
```

Das Web-Format ist in beiden Fällen WOFF2; alle heutigen Browser lesen es.

Die Kursiven sind zusätzlich unter eigenem Namen erreichbar: `font-family: "Moritz Beat Italic"` und `font-family: "Moritz Rhythm Italic"`. Für ältere Browser ohne variable Fonts liegen alle Schnitte auch einzeln als WOFF2 in `fonts/webfonts`. Eine vollständige Seite zum Abschauen steht in [`beispiel/index.html`](beispiel/index.html).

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
- **Linux**: `fonts/ttf/*.ttf` nach `~/.local/share/fonts/moritz/` kopieren, `fc-cache -f`. Mit der fontconfig-Datei wird Moritz Beat zur Standardschrift, Moritz Rhythm zur Serifenschrift: [`install/linux/`](install/linux/).
- **Android**: Magisk-Modul `install/android/moritz-fonts-magisk.zip` für Geräte mit Root, dazu Hinweise für Samsung ohne Root: [`install/android/`](install/android/).

Die statischen TTF in `fonts/ttf` sind mit ttfautohint gehintet, die variablen in `fonts/variable` ungehintet. Dieselben Schnitte liegen als OTF in `fonts/otf` (kubische Umrisse wie in den Quellen, mit otfautohint gehintet). Je Familie nur ein Format installieren: TTF, OTF oder die variablen Dateien, nicht mehrere zugleich.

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
| `python3 scripts/build.py --nur text` | nur eine Familie bauen (`display`, `text`, `cursive`, `mono`, `serif`, `serifcursive`) |
| `python3 scripts/specimen.py` | nur die Vorschauen neu erzeugen |
| `python3 scripts/check.py --fontbakery` | Prüfung einschließlich fontbakery |
| `python3 scripts/release.py` | Pakete einer Veröffentlichung nach `dist/` packen |
| `python3 scripts/entwurf.py aus.svg text:400:"Hallo"` | schnelle Probe direkt aus den Rezepten, ohne Font-Bau |

Wie die Formen entstehen, steht in [`docs/DESIGN.md`](docs/DESIGN.md). Die UFO-Master und Designspace-Dateien in `sources/*/` lassen sich in Fontra, FontForge oder Glyphs öffnen; sie werden bei jedem Bau überschrieben.

## Herkunft: Clean-Room

Die Schriften sind im Clean-Room-Verfahren entstanden. Das heißt: Sie enthalten keine Daten aus fremden Schriften, und beim Entwerfen lag keine fremde Schrift als Vorlage vor.

- Es wurde keine fremde Schriftdatei geöffnet, importiert, konvertiert, vermessen, nachgezeichnet oder als Vorlage gerendert – auch keine Bilder oder Screenshots fremder Schriften.
- Aus keiner fremden Schrift stammt etwas: keine Umrisse, keine Einzelzeichen, kein Kerning, keine Metriken, kein Feature-Code, kein Hinting.
- Jeder Umriss entsteht aus eigener Geometrie, die als Quelle im Repo liegt: Python-Rezepte in `sources/`, ein Skelett je Zeichen und ein Stift, der es zum Umriss auszieht. Kerning, Zurichtung und Akzentlagen werden aus diesen Umrissen berechnet.
- Die einzige Formvorlage ist die MoritzLabs-Wortmarke, eine eigene Zeichnung von Moritz.
- Die Bauwerkzeuge (fontTools, fontmake, ttfautohint, AFDKO und weitere) sind Open Source. Sie rechnen nur mit den eigenen Umrissen und liefern keine Buchstabenformen.
- Das Repo enthält keine fremde Schriftdatei und keinen Text einer fremden Schriftlizenz; `scripts/check.py` prüft das bei jedem Bau.

Weil nichts aus fremden Schriften stammt, hängt an den Schriften keine fremde Schriftlizenz. Sie stehen vollständig unter der Lizenz von Made by Moritz. Der vollständige Nachweis mit der Liste aller Werkzeuge und Versionen steht in [`docs/HERKUNFT.md`](docs/HERKUNFT.md); der Bau ist wiederholbar, derselbe Quellstand ergibt Byte für Byte dieselben Dateien.

## Lizenz

Die Schriften, ihre Quellen und die Skripte stehen unter der Moritz Open License (MOL) 1.0, siehe [`LICENSE.md`](LICENSE.md) oder als reine Textdatei [`MOL1.0.txt`](MOL1.0.txt).
