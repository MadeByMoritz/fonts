# Herkunft (Cleanroom-Nachweis) von Moritz Groove

Entstanden am 22.12.2026, im Auftrag von Moritz, mit Claude (Anthropic) als KI-Assistent.

## Erklärung

- Es wurde keine fremde Schriftdatei geöffnet, importiert, konvertiert, vermessen oder nachgezeichnet. Umrisse, Kerning, Merkmale und Maße stammen aus keiner fremden Schrift.
- Einzige Schrift-Quelle ist Moritz' eigenes Repository MadeByMoritz/fonts: Baukasten, Rezepte von Moritz Beat, Lizenztext. Es wurde nur gelesen; Push war im Klon gesperrt.
- Alle neuen Zeichen sind als Mittellinien in Code geschrieben. Ein Stift zieht sie zum Umriss aus. Dass ein Buchstabe als dieser Buchstabe erkennbar ist, gehört zum Schriftzeichen selbst; Proportion, Strichführung und Umriss sind eigene Entscheidungen im Bau von Moritz Beat.

## Zwei Verfahren

**A. Aus eigener Kenntnis.** Für Schriften, die der Zeichner sicher kennt, wurde keine Vorlage angesehen: Han, Kana, Bopomofo, Hangul, Kyrillisch, Griechisch, Hebräisch, Arabisch, Thai, Devanagari, Koptisch, Latein, Lautschrift, Symbole.

**B. Zwei getrennte Räume** (`docs/SPEZIFIKATION-REGELN.md`) für Georgisch, Armenisch, Äthiopisch, N'Ko, Tifinagh, Syrisch und Adlam. Ein Beschreiber (eigener Agent) hat Lehrmaterial angesehen und nur Text geschrieben. Der Zeichner hat keine dieser Quellen gesehen, nur den Text. Danach hat der Beschreiber die eigenen Zeichnungen geprüft und wieder nur in Worten geantwortet. Texte und Prüfungen liegen in `nachweis/spezifikation/`.

### Was die Beschreiber gesehen haben

Überwiegend Handschrift, Strichfolge-Diagramme für Schüler und gemalte Tafeln. Offengelegt, weil es **gedruckte oder gesetzte Buchstaben als Bild** waren (nie als Schriftdatei):

- Armenisch: gescannte Lexikontafeln mit Buchstabenformen und deren gedruckte Bildunterschriften.
- Äthiopisch: Grammatiken von 1842 und 1907 (Bleisatz), kurz eine vermutlich gesetzte Fidel-Tabelle (GIF) und ein Bannerfoto. N'Ko: Teile einer gedruckten Fibel.
- Syrisch: Buchstabentafel einer Grammatik von 1880, Buchscans und eine grobe Zeichentafel in einem Unicode-Antrag. Adlam: Schreiblehrheft, Plakatfotos und eine Tafel in einem Unicode-Antrag.
- Ein Aufsatz über eine georgische Metafont-Schrift wurde heruntergeladen und ungelesen gelöscht. Beim Ansehen des Adlam-Lehrhefts wurden dessen eingebettete lateinische Beschriftungsschriften vom PDF-Programm mit angezeigt.

Folge: Zeichen, deren Bau **nur** aus einer gesetzten Vorlage kam oder unsicher war, sind weggelassen (syrische Zeichen U+070A–070D, 0714, 071C, 071E, 0724, 0727 und mehrere Vokalzeichen; Adlam-Zusatzbuchstaben; ߑ; äthiopische Silben auf offenes o und die Reihen ዸ und ጘ). ኧ ist nach eigener Kenntnis gezeichnet; die Beschreibung dazu war unsicher. Behalten sind syrische Punktzeichen, deren Form schon aus dem Unicode-Namen folgt, und die rechts angeschlossenen Formen von ܟ und ܨ; dort war der Anschluss in der Beschreibung als unsicher markiert.

## Wer hat was gezeichnet

| Teil | Wer |
|---|---|
| Kyrillisch und Griechisch (Grundbestand) | Claude Haiku 5.5 nach Vorgaben des Leiters; durchgefallene Zeichen vom Leiter neu (`zeichen/a_leitung.py`, hat Vorrang) |
| Han-Baupläne | Haiku (geprüfter Teil), Berechnung aus Unicode-Fakten, Rest vom Leiter |
| Alles Übrige | Leiter (Claude Opus 5.6); die Haiku-Entwürfe für Kana und Han-Bauteile sind verworfen und liegen in `nachweis/verworfen/` |

Kurz waren einmal sieben statt der gewünschten fünf Agents aktiv; zwei wurden sofort angehalten und später fortgesetzt.

## Wie die Zeichen entstehen

| Schritt | Datei |
|---|---|
| Zeichensprache: Striche → Umriss, Ecken, Kappen, Anschlüsse | `sources/groove/dsl.py` auf `sources/baukasten/geometrie.py` |
| Buchstaben und Symbole | `sources/groove/buchstaben.py`, `sources/groove/zeichen/*.py` |
| Han: Bauteile und Baupläne | `sources/groove/han/teile_*.py`, `plan_*.txt`, Satz in `satz.py` |
| Hangul: 11 172 Silben aus Jamo, Rechenvorschrift des Unicode-Standards | `sources/groove/hangul.py` |
| Akzentbuchstaben, vollbreite Formen, Kreiszahlen, Kapitälchen | `sources/groove/bau.py` |
| OpenType-Merkmale (selbst geschrieben) | `sources/groove/merkmale.py`, `sources/baukasten/features.py` |

## Benutzte Fakten, die keine Formen sind

- Unicode-Daten der Python-Standardbibliothek (Zerlegungen, Namen).
- Die folgenden Unicode-Daten sind Listen und Zahlen, keine Formen. Sie stehen unter der Unicode License V3 (`docs/UNICODE-LICENSE.txt`); alles andere hier steht unter der MOL 1.0.
- CLDR von unicode.org: welche Zeichen eine Sprache braucht (`sources/groove/sprachen.json`); Unicode-Tabelle verwechselbarer Zeichen; Unicode-Zeichenliste.
- Unihan-Datenbank von unicode.org (Textdateien): Strichzahl, Radikal, Zugehörigkeit zu nationalen Zeichensätzen, Eingabecode, Lautgruppe. Damit wurden Baupläne berechnet und geprüft (`scripts/planrechnen.py`, `scripts/planpruefung.py`). Unihan enthält keine Umrisse. Ein Auszug liegt in `sources/groove/han/fakten.json`.

## Belege

| Beleg | Was er zeigt |
|---|---|
| `nachweis/protokoll.jsonl` | Zeitliche Kette der Quellstände mit SHA-256. Jede Zeile enthält den Hash der vorigen; `python3 scripts/protokoll.py --pruefe` prüft sie. |
| `nachweis/agenten.jsonl` | Auftrag, Modell und jeder Werkzeugaufruf aller Subagents, dazu der Hash der vollständigen Mitschrift. |
| `nachweis/dateizugriffe.json` | Vom Wächter im Bau mitgeschrieben: alle gelesenen eigenen Dateien, geöffnete fremde Schriften (leer). Der Bau bricht ab, sobald eine fremde Schriftdatei oder das Netz angefasst wird. |
| `nachweis/spezifikation/` | Wortbeschreibungen mit Quellenliste und die Gegenprüfungen. |
| `nachweis/verworfen/` | Durchgefallene Entwürfe. |
| `docs/AGENT-*.md` | Regeln und Anleitungen, an die jeder Agent gebunden war. |
| `docs/PRUEFUNG.md` | Ergebnis von `scripts/check.py`. |

## Grenzen des Nachweises

- Der Wächter überwacht die Bauprozesse in Python. Die Hinting-Werkzeuge (ttfautohint, otfautohint) laufen als eigene Programme und bekommen nur die eigenen, frisch gebauten Dateien übergeben.
- Die Kette belegt Reihenfolge und Unverändertheit, aber keinen Zeitstempel einer unabhängigen Stelle. Wer das braucht, lässt den letzten Hash der Kette extern stempeln oder veröffentlicht ihn.
- Zu Beginn lief einmal `fc-list | wc -l`. Der Befehl zählt installierte Schriften; ausgegeben wurde nur die Zahl, keine Namen und keine Formen.
- KI-Modelle haben im Training Texte und möglicherweise Bilder von Schriften gesehen. Der Nachweis betrifft den Arbeitsablauf: Es wurde nichts Fremdes geöffnet oder kopiert.
- Kein muttersprachlicher Leser hat die Formen geprüft.
- Die Han-Baupläne sind gegen Strichzahl und Cangjie-Code geprüft und nach Anordnung durchgelesen. Dabei fielen rund 80 falsch gebaute Zeichen auf, die in 1.000 noch enthalten waren. Einzelne seltene Zeichen können weiterhin falsch sein.
- „100 % Cleanroom“ heißt hier: keine Schriftdatei als Quelle und kein Zeichner, der eine Vorlage gesehen hat. Es heißt nicht, dass die Beschreiber nie gedruckte Buchstaben gesehen haben (siehe oben).
- Der Name „Moritz Groove“ kommt von Moritz. Eine Namens- oder Markenrecherche hat nicht stattgefunden.
