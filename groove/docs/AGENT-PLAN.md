# Baupläne für Han-Zeichen

Zuerst docs/AGENT-REGELN.md lesen. Aufgabe: Für jedes Zeichen der Liste den Aufbau aus Bauteilen hinschreiben, eine Zeile je Zeichen, Zeichen und Plan ohne Leerzeichen:

```
語⿰言吾
森⿱木林
国⿴囗玉
間⿵門日
道⿺辶首
庭⿸广廷
樹⿲木⿱士豆寸
```

Operatoren: ⿰ links-rechts, ⿱ oben-unten, ⿲ drei nebeneinander, ⿳ drei übereinander, ⿴ ganz umschlossen, ⿵ von oben umschlossen (門冂几), ⿶ von unten (凵), ⿷ von links (匚匸), ⿸ von links oben (广厂疒尸户), ⿹ von rechts oben (勹气弋戈), ⿺ von links unten (辶廴走). ⿻ nicht benutzen.

Regeln:
- Zuerst das umschließende Teil, dann der Inhalt. Teile sind Zeichen oder weitere Operatoren (verschachtelt).
- Möglichst große, bekannte Teilzeichen nehmen (吾 statt ⿱五口), aber nie das Zeichen selbst.
- Randformen als solche schreiben: 亻 氵 扌 忄 犭 纟 糹 讠 钅 釒 饣 飠 礻 衤 刂 灬 艹 ⺮ 辶 阝 ⺼ 罒 疒 彳 冫 宀 冖 攵 爫 覀 ⻊. (氵, nicht 水; 艹, nicht 艸; 阝 links wie rechts; 辶 immer.)
- Vereinfachte Zeichen mit vereinfachten Teilen, traditionelle mit traditionellen (语⿰讠吾, 語⿰言吾).
- Zeichen, die sich nicht sauber in Teile zerlegen lassen (木, 東, 重, 果, 事, 我), nur als einzelnes Zeichen in die Zeile schreiben.
- Die Strichzahl der Teile muss zusammen die Strichzahl des Zeichens ergeben.
- Jedes Zeichen der Liste kommt genau einmal vor, Reihenfolge wie in der Liste. Zügig aus dem Kopf schreiben, keine Erklärungen, kein Programm, das rät.

Danach `cd /home/moritz/moritz-groove && ./planpruefung <datei>` aufrufen. Gemeldete Zeilen neu überlegen und korrigieren, höchstens zwei Runden. „Aufbau passt nicht“ heißt meist: falscher Operator (⿱ statt ⿰) oder verwechseltes Teil (俭 = 亻佥, nicht 亻金); ist die Zeile sicher richtig, stehen lassen. Nie eine gemeldete Zeile durch das bloße Zeichen ersetzen: lieber die beste Zerlegung stehen lassen.

Wichtig: Ein Zeichen „nur als sich selbst“ zu schreiben ist die Ausnahme (unter 10 %). Fast alle Zeichen ab 7 Strichen bestehen aus Radikal + Rest (銀⿰釒艮, 腦⿰⺼⿱巛囟, 妹⿰女未); die Prüfung meldet unzerlegte Zeilen als Fehler. Die Liste ist nach Radikal sortiert, das hilft beim Schreiben: innerhalb eines Radikals immer dasselbe Teil + Rest.
