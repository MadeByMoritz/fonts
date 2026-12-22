# Zeichnen in der Zeichensprache (alle Schriften außer Han)

Zuerst docs/AGENT-REGELN.md lesen. Datei: `sources/groove/zeichen/<name>.py`, Aufbau:

```python
# Author: Moritz
SCHRIFT = dict(name="Kyrillisch")          # Höhen ggf. anpassen: oben=(520,700,750), unten=(0,-210)
Z = {
 "U+0428": (860, "M 0 700 V 0 H 860 V 700 M 430 700 V 0"),
 "U+043E": (540, "O 270 260 270 260"),
}
```

Schlüssel "U+XXXX", Wert (Breite, Striche[, Angaben]). Gezeichnet werden **Mittellinien**; der Stift (Strichstärke 80) kommt vom Programm. y zeigt nach **oben**: Grundlinie 0, x-Höhe 520, Versalhöhe 700, Oberlänge 750, Unterlänge -210. x läuft von 0 (linke Außenkante) bis Breite (rechte Außenkante). Die äußersten Striche liegen genau auf x=0, x=Breite, y=0, y=520/700; das Programm rückt sie um die halbe Strichstärke nach innen. Seitenabstände macht das Programm.

Befehle (absolute Zahlen, durch Leerzeichen getrennt):
- `M x y` Strich beginnen, `L x y` Gerade, `H x`, `V y` waagerecht/senkrecht, `Z` schließen
- `R x y r` gerundete Ecke bei (x,y) mit Radius r, danach L/H/V weiter: `M 0 700 R 0 0 200 H 400`
- `AH x y` Viertelbogen nach (x,y), der waagerecht startet und senkrecht endet; `AV x y` startet senkrecht, endet waagerecht. Runde Formen immer aus AH/AV abwechselnd bauen.
- `Q cx cy x y`, `C c1x c1y c2x c2y x y` freie Kurven (sparsam)
- `O cx cy rx ry` Ring
- `P cx cy` Punkt wie auf dem i (Durchmesser ~105), `P cx cy 0.8` kleiner
- `F x y x y x y ...` gefülltes Vieleck (nur für Symbole)
- `S 0.8` folgende Striche dünner, `S 1` wieder normal

Muster (so sieht die Hausschrift aus, geometrische Grotesk, gleichmäßige Strichstärke):
- n (500): `M 0 0 V 520 M 0 312 AV 250 520 AH 500 280 V 0`   (Bogen beginnt auf dem Stamm)
- u (500): `M 500 520 V 0 M 500 208 AV 250 0 AH 0 240 V 520`
- o (540): `O 270 260 270 260`     b (532): `M 0 0 V 750 M 0 333 AV 266 520 AH 532 260 AV 266 0 AH 0 187`
- c (470): `M 450 420 Q 380 520 250 520 AH 0 260 AV 250 0 Q 380 0 450 100`
- e (512): `M 0 260 H 512 AV 256 520 AH 0 260 AV 266 0 Q 400 0 470 90`
- v (490): `M 0 520 L 245 0 L 490 520`   x: zwei Geraden
- H (620): `M 0 0 V 700 M 620 0 V 700 M 0 350 H 620`    O (720): `O 360 350 360 350`
- J-Haken nach links unten: `M 200 520 V -80 AV 70 -210 H 0`
- з (430): `M 10 440 Q 60 520 210 520 AH 410 395 AV 220 275 H 130 M 220 275 AH 430 135 AV 210 0 Q 60 0 0 90`

Regeln: Ein Strich, der an einem anderen beginnt oder endet, endet genau **auf dessen Mittellinie**. Innenräume mindestens 150 breit bei Buchstaben. Gleiche Teile in gleichen Maßen wiederholen. Breiten typisch: klein 430–560, groß 520–760, m-artig 780–860. Jedes Zeichen muss eindeutig als dieses Zeichen lesbar sein; an die Buchstabenform denken, nicht raten.

Angaben (optional, drittes Element): `dict(marke=True)` für kombinierende Zeichen (Breite 0, x=0 ist die Mitte des Trägers, y in echter Höhe); `dict(fix=True)` für Symbole mit fester Breite (keine Einrückung: Koordinaten sind echte Mittellinien); `dict(lsb=30, rsb=30)` feste Seitenabstände; `dict(anker=dict(top=(x,y), bottom=(x,y)))`.

Python darf Hilfsfunktionen und Schleifen für wiederkehrende Teile enthalten (nur Standardbibliothek), das spart Text. Danach prüfen und SVG erzeugen, Fehler beheben, bis keine FEHLER mehr kommen:

`cd /home/moritz/moritz-groove && ./blatt zeichen <name>`
