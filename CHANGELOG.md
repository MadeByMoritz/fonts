# Änderungen

## 0.100 – Erstaufbau (2026-12-13)

- Moritz Pulse (Display): variable Achse `wght` 200–900, Schnitte ExtraLight, Regular, Bold, Black.
- Moritz Sans (Text): variable Achse `wght` 200–700, Schnitte ExtraLight, Light, Regular, Medium, SemiBold, Bold.
- Moritz Sans-Cursive: kursive Begleitschrift mit denselben Schnitten; zeichnet Buchstaben und Ziffern neu, alles andere stammt aus Moritz Sans.
- 440 Codepunkte je Schnitt (Auftrag Abschnitt 7), dazu Ω U+03A9, Δ U+0394 und μ U+03BC als zweite Kodierung von Ohm, Inkrement und Mikro.
- OpenType-Features: `kern`, `mark`, `mkmk`, `ccmp`, `case`, `lnum`, `onum`, `pnum`, `tnum`, `zero`, `frac`, `numr`, `dnom`, `sups`, `subs`, `sinf`, `ordn`, in Moritz Pulse zusätzlich `ss01`.
- Bau aus den Quellen mit `python3 scripts/build.py`; Vorschauen, Zeichentabelle und Prüfbericht werden dabei erzeugt.
