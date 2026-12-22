# Han-Bauteile zeichnen

Zuerst docs/AGENT-REGELN.md lesen. Datei: `sources/groove/han/<name>.py` mit `# Author: Moritz` und `T = {"木": "M ...", ...}`.

Gezeichnet werden Mittellinien auf einem Feld 0 bis 100, **y zeigt nach unten** (0,0 = links oben, wie am Bildschirm). Das Zeichen füllt das Feld (etwa 4 bis 96). Der Stift ist etwa 8 dick; parallele Striche brauchen mindestens 14 Abstand. Jeder Schreibstrich ist ein eigener Zug, Ecken (wie bei 口 oben rechts) laufen durch. Befehle: `M x y` beginnen, `L x y` Gerade, `H x`, `V y`, `Q cx cy x y` Bogen (für 丿 und ㇏), sonst nichts. Ein Strich, der an einem anderen ansetzt, beginnt genau auf dessen Linie. Haken (亅) als kurzes L am Ende: `V 90 L 38 90`.

Muster:
```python
T = {
 "木": "M 50 3 V 97 M 5 28 H 95 M 50 29 Q 38 62 4 82 M 50 29 Q 62 62 96 82",
 "口": "M 10 95 V 8 H 90 V 95 M 10 86 H 90",
 "日": "M 12 97 V 5 H 88 V 97 M 12 48 H 88 M 12 90 H 88",
 "五": "M 8 6 H 92 M 45 6 L 32 93 M 14 42 H 76 V 93 M 3 93 H 97",
 "人": "M 50 4 Q 48 62 4 96 M 50 34 Q 62 78 97 96",
 "手": "M 82 5 Q 50 14 14 16 M 10 38 H 90 M 3 62 H 97 M 50 12 V 96 L 34 96",
 "小": "M 50 3 V 95 L 34 95 M 26 32 Q 20 60 4 80 M 74 32 Q 82 56 97 78",
}
```
Für jedes Zeichen: Strichzahl und Strichfolge vor Augen führen, dann die Lage. Reihenfolge und Anzahl der Züge müssen stimmen. Danach prüfen: `cd /home/moritz/moritz-groove && ./blatt teile <name>`, bis keine FEHLER mehr kommen.
