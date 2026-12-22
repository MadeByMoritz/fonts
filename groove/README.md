# Moritz Groove

Ausweichschrift zu Moritz Beat für Kyrillisch, Griechisch, Vietnamesisch, Lautschrift, Georgisch, Armenisch, Hebräisch, Arabisch, Persisch, Urdu, Kurdisch, Syrisch, Äthiopisch, N'Ko, Tifinagh, Adlam, Koptisch, Devanagari, Thai, Japanisch, Chinesisch, Koreanisch, Mathematik, Physik und Symbole. Sechs Gewichte, keine Kursive. Zeichenliste: [docs/ZEICHEN.md](docs/ZEICHEN.md), Sprachen: [docs/SPRACHEN.md](docs/SPRACHEN.md).

| Ordner | Inhalt |
|---|---|
| `fonts/ttf`, `fonts/otf` | sechs Schnitte |
| `fonts/variable` | variabler Font (`wght` 200–700) |
| `fonts/webfonts` | WOFF2 |
| `fonts/standard` | `MoritzGroove.ttf`, eine Datei (Light) |
| `sources`, `scripts` | alles Nötige zum Bauen |
| `nachweis`, `docs/HERKUNFT.md` | Cleanroom-Nachweis |

Im Web hinter Moritz Beat stellen:

```css
@font-face { font-family: "Moritz Groove"; src: url("fonts/webfonts/MoritzGroove%5Bwght%5D.woff2") format("woff2"); font-weight: 200 700; font-display: swap; }
body { font-family: "Moritz Beat", "Moritz Groove", sans-serif; }
```

Bauen und prüfen (Python 3.13, Pakete aus `requirements.txt`):

```bash
python3 scripts/build.py
python3 scripts/check.py
```

Lizenz: Moritz Open License (MOL) 1.0, siehe `LICENSE.md`. Zwei Datendateien (`sources/groove/sprachen.json`, `sources/groove/han/fakten.json`) sind aus Unicode-Daten abgeleitet, dafür gilt die Unicode License V3 (`docs/UNICODE-LICENSE.txt`).
