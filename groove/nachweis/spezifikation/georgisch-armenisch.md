# Georgisch und Armenisch – Beschreibung der Grundformen

Rolle: Beschreiber (siehe `docs/SPEZIFIKATION-REGELN.md`). Stand: 2026-12-22. Nur Worte und Zonen, keine Maße, keine Koordinaten, keine Pfade.

## Quellen

| Quelle | Art | benutzt für |
|---|---|---|
| https://en.wikipedia.org/wiki/Georgian_scripts | Artikeltext | Ober-/Unterlängen, კ/პ, Varianten, Mtavruli, ჻ |
| https://commons.wikimedia.org/wiki/File:Mkhedruli.svg (nur als PNG-Bild angesehen, SVG nicht geöffnet) | Strichfolge-Diagramm mit Pfeilen | 33 Buchstaben |
| https://multilingual.sdu.dk/index.php/georgian/ (Bild mkhedruli) | Strichfolge-Diagramm, gleicher Inhalt | Gegenprobe |
| https://commons.wikimedia.org/wiki/File:მხედრული_ასოების_ხელითწერა.jpg | Schulschrift auf Linien mit Pfeilen | Zonen, ჱ ჲ ჳ ჴ ჵ |
| https://commons.wikimedia.org/wiki/File:მხედრულით_წერის_მიმართულება.png | Strichfolge-Diagramm | Gegenprobe, Varianten |
| https://en.wikipedia.org/wiki/Armenian_alphabet | Artikeltext | Satzzeichen, Schriftarten |
| https://commons.wikimedia.org/wiki/File:Ա_handwritten.svg und die 38 gleich benannten Dateien bis Եւ (nur als PNG angesehen) | Schreibschrift auf Linien, je Groß/klein | Zonen, Züge |
| https://commons.wikimedia.org/wiki/Category:Armenian_letter_form_charts_from_the_Soviet_Armenian_Encyclopedia (stehen auch in den Wikipedia-Artikeln der Buchstaben) | gescannte Lexikontafeln, 5.–20. Jh., Handschriftenformen je Buchstabe | Bau der Druckform |
| https://en.wikipedia.org/wiki/Question_mark | Artikeltext | ՞ |
| https://r12a.github.io/scripts/geor/ka und https://r12a.github.io/scripts/armn/hy | Text (Schriftnotizen) | Mtavruli, Stellung der Satzzeichen |
| `cldr/confusables.txt` (Unicode) | Tabelle | Verwechslungen |
| eigenes Wissen | – | serifenlose Vereinfachung, mit `?` wo unbelegt |

Offengelegt:
- Es wurde keine Schriftdatei geöffnet, geladen oder gerendert.
- Die Lexikontafeln haben gedruckte Bildunterschriften. Einige Wörter daraus (մինչև, վերջը, միագիծ, մեծատառ, շղագիր, նոտրգիր) wurden vergrößert angesehen, nur um Zonen und Bau zu prüfen (և, չ, ջ, ը, վ, դ, շ, ծ).
- Auch die beiden Pfeil-Diagramme zeigen fertig gezeichnete Buchstaben mit Strichstärken-Wechsel. Hier ist nur der Zugverlauf beschrieben. Der Zeichner soll keine dicken und dünnen Stellen, Tropfen oder Spitzen nachbauen.
- Nicht angesehen: gesetzte Alphabettafeln (z. B. Omniglot) und Bilder einzelner Satzzeichen aus Schriften. Ein TUGboat-Aufsatz über eine georgische Metafont-Schrift (tb60pisk.pdf) war kurz heruntergeladen und wurde ungelesen gelöscht, weil er Schriftdaten enthalten kann.

## Lesehilfe

A Oberlänge, X x-Höhe, M Mitte zwischen X und B (bei Großbuchstaben: Mitte zwischen A und B), B Grundlinie, D Unterlänge; l/m/r = links/Mitte/rechts.
„J-Haken“ = senkrechter Stamm rechts, unten bei D im Bogen nach links, linkes Ende steigt wieder bis knapp unter B und bleibt offen.
„Fuß“ = kurzer waagrechter Strich nach rechts am unteren Ende eines Stamms. „Bogen“ ohne Zusatz ist oben rund und unten offen.

---

## 1. Georgisch Mchedruli

Nur x-Höhe: ა თ ი ო (dazu ჲ). Oberlänge: ბ ზ მ ნ პ რ ს შ ჩ ძ წ ხ ჰ (dazu ჱ ჵ). Unterlänge: გ დ ე ვ კ ლ ჟ ტ უ ფ ღ ყ ც (dazu ჳ ჴ). Beides: ქ ჭ ჯ.
Alles ist rund. Es gibt fast keine waagrechten Balken und keine Füße.

Zeichen | Zonen | Züge | leicht zu verwechseln mit
---|---|---|---
ა | X–B | Xm –kurz abwärts, dann schräg nach rechts→ Mr –Bogen unten→ Bm → Ml, Ende dort frei mit kleinem Einwärtshaken. Eine Schale, oben links offen; der Ansatz oben steht über der Schalenmitte. | ს (hat hohen Stamm), ჰ (mehr Stufen)
ბ | A–B | Ring X–B, geschlossen. Aus der Ringmitte oben Xm –gerade hoch→ fast A, dort –Knick oder Bogen nach links→ Al, Ende frei. Stamm steht mittig auf dem Ring, nicht an seiner Seite. | ხ (Stamm links am Ring, oben gerade), ძ (Stamm rechts)
გ | X–D | Oben Haken: Ml (freies Ende, leicht eingerollt) –Bogen über X→ Mr –zurück zur Mitte→ Bm. Dort beginnt der geschlossene Ring B–D. Sieht aus wie eine 8, deren obere Hälfte links offen ist. | ვ (unten offen), ე
დ | X–D | Links Bogen von Bl hoch über Xl –bis zur Mitte→ Xm; rechts daran Ring X–B, geschlossen. Vom linken Bogenfuß Bl schwingt ein Schrägzug nach rechts unten → Dr (freies Ende). Am Ansatz links ein kurzer Vorstrich nach links knapp unter B. | ლ (drei Bögen statt Bogen + Ring), ღ (zwei Bögen), თ (Ring links, kein Schweif)
ე | X–D | Ml (freies Ende, leicht eingerollt) –Bogen über X→ Xr –gerade→ J-Haken bis D. Rechte Seite glatt, ohne Einschnürung. | ვ (Einschnürung bei B), უ (zwei Bögen oben), ქ (Stamm bis A)
ვ | X–D | Ml –Bogen über X→ Mr –einwärts→ kurze Spitze nach links bei B–M in der Mitte –wieder nach rechts→ Stamm rechts → J-Haken bis D. Wie eine 3 mit großem unterem Teil, beide Teile links offen. | კ (oben kein Bogen nach links unten), ე, ziffer 3
ზ | A–B | Oben links Ring A–X, geschlossen; an seiner rechten Seite Stamm von A hinab bis B; unten rechts am Stamm Ring X–B, geschlossen. Zwei Ringe versetzt: oben links, unten rechts vom selben Stamm. Der kleine Endstrich am unteren Ring mancher Vorlagen entfällt. | ხ (nur unterer Ring), წ, ნ
თ | X–B | Links Ring X–B, geschlossen; aus Xm rechts weiter Bogen –über X→ Mr → Br, Ende leicht einwärts, frei. | ო (links kein Ring), დ (Ring rechts, mit Schweif), ფ (rechts mit Unterlänge)
ი | X–B | Ein Bogen: Bl –hoch über X→ Br. Fast voller Kreis, nur unten offen; beide Enden biegen leicht einwärts. | ო (zwei Bögen), o
კ | X–D | Xm-links (freies Ende, kurz nach links zeigend) –Bogen nach rechts→ Mr –einwärts→ kurze Spitze nach links knapp über B –wieder nach rechts→ J-Haken bis D. Oben nur ein halber Bogen nach rechts, kein Haken links herunter. | პ (gleiche Idee, aber A–B, kleinere Schale), ვ (oben voller Haken)
ლ | X–D | Drei gleiche Bögen nebeneinander: Bl –hoch→ X, zwei kurze Kerben von X nach M, rechts Ende bei M–B frei. Vom linken Fuß Bl Schrägzug nach rechts unten → Dr, mit kurzem Vorstrich links unter B wie bei დ. | ღ (nur zwei Bögen), დ
მ | A–B | Ring X–B links, geschlossen; Stamm an seiner rechten Seite B–A, oben –Bogen nach links→ Al, dann ein Stück abwärts, Ende frei und leicht eingerollt. | ძ (oben gerade), შ (oben zwei Bögen)
ნ | A–B | Stamm links A–B; rechts am Stamm Ring X–B, geschlossen; oben vom Stamm flacher, leicht welliger Strich nach rechts → Ar, Ende frei. | ხ (oben kein Strich), წ (oben zwei Bögen)
ო | X–B | Zwei Bögen nebeneinander: Bl –über X→ kurze Kerbe Xm–M –über X→ Br. Außenfüße reichen bis B, unten offen, Mittelstrich endet frei bei M. | თ, რ (zusätzlich Schrägstrich), ი
პ | A–B | Al-Mitte (freies Ende) –kurz abwärts, schräg nach rechts→ Bogen rechts zwischen A und X –einwärts→ kurze Spitze nach links bei X –wieder nach rechts→ Mr –Bogen über B→ Ml, Ende frei. Steht auf B, keine Unterlänge. | კ (X–D, Haken länger), ჰ (eine Stufe mehr), ვ
ჟ | X–D | Stamm rechts X → J-Haken bis D. Links oben hängt daran eine kleine Schale: vom Stammkopf Xr –schräg nach links→ X/M Mitte, von dort eine kleine Schale wie ein winziges ა nach links bis Ml, bleibt über B. Oben rechts spitzer Winkel. | უ (oben runde Bögen), ყ (Schale steht auf B und geht in den Stamm)
რ | A–B | Zwei Bögen wie ო; aus dem linken Bogen steigt ein Schrägstrich nach rechts oben → Ar, Ende frei. | ო (kein Schrägstrich), თ
ს | A–B | Stamm links A–B, gerade –Bogen unten→ Br –hoch→ Xr. Rechter Arm endet bei X, vor dem Ende eine leichte Einbuchtung nach links, die Spitze zeigt wieder nach rechts. Oben offen wie ein u mit langem linken Arm. | ხ (Schale geschlossen), ც
ტ | über X bis D | Große Schale: links offen beginnend bei X/M –Bogen über D→ rechte Seite hoch –nach links einwärts→ Mitte bei X. Dort kreuzt sich der Zug und bildet eine kleine geschlossene Schleife darüber (zwischen X und A), der zurückkehrende Zug endet unter der Kreuzung als kleiner Haken, frei, innerhalb der Schale. Links oben zwischen Schalenrand und Schleife bleibt eine Lücke. | ც (keine Schleife, rechts Stufe), 8
უ | X–D | Oben links kleiner Bogen: Xl/M (freies Ende) –über X→ kurze Kerbe Xm–M –zweiter Bogen über X→ Stamm rechts → J-Haken bis D. | ე (ein Bogen), ყ (Schale unten statt Bögen oben), ჟ
ფ | X–D | Links Ring X–B, geschlossen; aus Xm Bogen nach rechts –über X→ Mr –einwärts→ kurze Spitze nach links bei B –→ J-Haken bis D. Also Ring + rechte Hälfte von ვ. | თ (ohne Unterlänge), ვ (ohne Ring)
ქ | A–D | Langer Stamm rechts A → J-Haken bis D. Links am Stamm bei X ein kleiner Bogen: vom Stamm nach links über X → Ml, Ende frei, leicht eingerollt. | ე (Stamm nur bis X), ჯ (Querstrich), ყ
ღ | X–D | Zwei Bögen wie ო; der linke Fuß geht in den Schrägzug nach rechts unten → Dr über, mit kurzem Vorstrich links unter B. Rechter Fuß frei bei M–B. | ლ (drei Bögen), დ (rechts Ring), ო (kein Schweif)
ყ | X–D | Linker Arm Xl –abwärts, Schale auf B→ in den rechten Stamm; rechter Stamm X → J-Haken bis D. Oben offen, wie y mit Haken nach links. | ჟ, უ, y
შ | A–B | Ring X–B links, geschlossen; Stamm rechts B–A; oben vom Stamm nach links zwei Bögen: A –Kerbe→ A –abwärts→ links, Ende frei über X. | მ (ein Bogen), წ (gespiegelt: Stamm links)
ჩ | A–B | Stamm links A–B. Oben rechts am Stamm eine schmale geschlossene Schleife von A bis etwa X, die schräg zum Stamm zurückläuft. Darunter Schulterbogen wie bei h: vom Stamm bei X → Mr → Br, Ende frei, leicht einwärts. Unten offen. | ხ (unten geschlossen, oben keine Schleife), h
ც | X–D | Große Schale: Xl (freies Ende) –abwärts, Bogen über D→ rechte Seite hoch bis B, einwärts zu kurzer Spitze nach links bei B, dann –→ kleiner Bogen rechts zwischen B und X, Ende oben Xm-rechts frei. Rechte Seite also mit einer Stufe wie პ, linke Seite glatt. Oben offen. | ტ (Schleife), ს (A–B, keine Stufe)
ძ | A–B | Ring X–B links, geschlossen; Stamm rechts gerade A–B. Wie d. | მ (oben Bogen), ხ (gespiegelt)
წ | A–B | Stamm links A–B; Ring X–B rechts, geschlossen; oben vom Stamm nach rechts zwei Bögen mit kurzer Kerbe, rechtes Ende frei über X. | ნ (oben nur Strich), შ (gespiegelt), ხ
ჭ | A–D | Stamm Mitte A–B, darunter leicht nach rechts ausschwingend → J-Haken bis D. Auf Höhe X–M kreuzt eine liegende Schleife: links kleine geschlossene Schlaufe, rechts zwei freie Arme, einer schräg nach oben, einer schräg nach unten (wie ein liegendes α). | ჯ (nur ein Querstrich)
ხ | A–B | Stamm links gerade A–B; Ring X–B rechts, geschlossen. Wie b. | ბ (Stamm mittig, geknickt), ს (offen), ნ, ჩ
ჯ | A–D | Stamm Mitte A–B, darunter leicht nach rechts ausschwingend → J-Haken bis D. Ein kurzer Querstrich kreuzt bei X–M, leicht von links oben nach rechts unten fallend. Druckform oft stärker schräg (großes X mit Haken); die einfache Form mit senkrechtem Stamm ist richtig und eindeutig. | ჭ (Schlaufe links), ქ (Bogen statt Querstrich)
ჰ | A–B | Wie პ mit einer Stufe mehr: Am (freies Ende) –schräg nach rechts→ Bogen, Spitze nach links, zweiter kleiner Bogen, Spitze nach links bei X, dann große Schale X–B → Ml, Ende frei. Rechts drei Rundungen, links offen. | პ (zwei Rundungen), 3

### Alte Buchstaben und Trenner

Zeichen | Zonen | Züge | leicht zu verwechseln mit
---|---|---|---
ჱ | A–B | Links Schleife wie ein ℓ: kurzer Ansatz links bei X –schräg hoch→ schmale geschlossene Schleife A–X –linke Seite hinab→ Schale über B nach rechts –hoch→ rechte Seite mit zwei kurzen Spitzen nach links (bei X und zwischen X und A), Ende Am-rechts frei. Oben Lücke zwischen Schleife und rechter Seite. | ც (keine Schleife), ჰ (links offen)
ჲ | X–B | Schleife mit gekreuzten Füßen: Bl –leicht steigend→ Kreuzung knapp über B –rechts hoch, über X, links hinab→ Kreuzung → Br. Oben geschlossener Ring, unten zwei kurze flache Füße nach links und rechts. | ი (unten offen, keine Kreuzung), Ω
ჳ | X–D | Querstrich X von l nach r; von Xr Schräge nach links unten → Mm; Knick, dann Bogen nach rechts → J-Haken bis D. Wie ʒ mit Unterlänge. | ვ (oben rund), კ
ჴ | X–D | Oben kleiner Haken: rechts unter X (freies Ende) –über X nach links→ Ml –schräg nach rechts unten→ Br, dann Spitze nach links knapp unter B –→ kleine Schale nach rechts bis D → links, Ende frei. Obere Hälfte wie S, untere wie 3. | კ (oben kein S), S
ჵ | A–B | Senkrechter Stamm rechts der Mitte A–B. Oben links Schlaufe A–X: vom Stammkopf nach links herum, unten waagrecht zurück über den Stamm mit kurzem Überstand nach rechts. Unten links zweite Schlaufe X–B, gespiegelt: oben waagrechter Strich mit Überstand nach rechts knapp unter dem ersten, unten rund in den Stammfuß. Beide Schlaufen geschlossen, dazwischen kurzes Stammstück. | 8, ზ
჻ | X–B, mittig | Drei gleich große Punkte im Dreieck: einer oben Mitte, zwei unten l und r. Spitze oben. | ∴ (gleich gebaut, tiefer/größer)

### Großform Mtavruli (Ა–Ჰ, dazu Ჱ–Ჵ)

- Gleicher Zugverlauf wie Mchedruli, aber alle Buchstaben gleich hoch und alle auf der Grundlinie: A–B, keine Unterlängen. Oberkante darf ganz leicht über der Oberlänge der Kleinform liegen. Runde Mittelteile werden breiter.
- Nur x-Höhe (Ა Თ Ი Ო): auf volle Höhe vergrößert, Bau gleich.
- Mit Unterlänge (Გ Დ Ე Ვ Კ Ლ Ჟ Ტ Უ Ფ Ღ Ყ Ც Ჳ Ჴ): ganz hochgeschoben. D wird B, X wird A, die frühere Grundlinie liegt etwa bei M. Der J-Haken endet auf der Grundlinie. Der Schrägzug von Დ Ლ Ღ endet unten rechts auf B.
- Mit Oberlänge (Ბ Ზ Მ Ნ Პ Რ Ს Შ Ჩ Ძ Წ Ხ Ჰ): bleiben stehen, der Ring darf etwas höher und breiter werden.
- Mit beidem (Ქ Ჭ Ჯ): auf A–B gestaucht, Kreuzung oder Bogen etwa bei M, Haken auf B.
- Achtung Paare, die sonst nur durch die Höhe getrennt sind:
  - Კ/Პ: Bei Პ ist der obere Zug länger und deutlicher geschwungen (beginnt links, läuft schräg nach rechts). Კ hat oben nur den kurzen Halbbogen und unten den längeren Haken.
  - Ე/Მ: Ე unten offener Haken nach links, Მ unten geschlossener Ring.
  - Უ/Შ: Უ unten offener Haken, Შ geschlossener Ring.
  - Ვ/3: Ვ hat den größeren unteren Teil und die Spitze in der Mitte.
- Mtavruli ist keine Satzanfang-Großschreibung, sondern steht für ganze Wörter in Großbuchstaben. Alle Zeichen brauchen daher gleiche Höhe und ruhige Zeile.

---

## 2. Armenisch, Kleinbuchstaben

Nur x-Höhe: ա ո ռ ս տ օ ւ. Oberlänge: ե է ժ ծ հ ձ ճ մ ն և. Unterlänge: բ գ դ զ ը թ լ ղ յ շ չ պ ջ ր ց ք. Beides: ի խ կ վ փ ֆ.
Grundbausteine: gerade Stämme, n-Bogen (oben rund), u-Schale (unten rund), kurzer waagrechter Strich nach rechts. Wo dieser Strich sitzt (B oder D), entscheidet über den Buchstaben.

Zeichen | Zonen | Züge | leicht zu verwechseln mit
---|---|---|---
ա | X–B | Drei Stämme X–B, unten durch zwei u-Schalen verbunden, oben offen. Wie umgedrehtes m. | պ (rechter Stamm bis D), ս (zwei Stämme), w
բ | X–D | Stamm links X–D; oben Bogen nach rechts, rechter Arm kurz, endet frei bei M; dazu Querstrich auf B vom Stamm nach rechts, etwas über den Arm hinaus. Arm und Querstrich berühren sich nicht. | ր (kein Querstrich, Arm bis B), ը (Strich bei D), ք (Ring geschlossen)
գ | X–D | Ring X–B links, geschlossen; Stamm rechts X–D; Querstrich auf B vom Stamm nach rechts. Wie q mit Strich auf der Grundlinie. | զ (Strich bei D), դ (links offen), q
դ | X–D | n-Bogen: linker Arm Xl–B, frei; rechter Stamm X–D; Querstrich auf B vom rechten Stamm nach rechts. Unten offen. | ղ (Strich bei D), գ (Ring geschlossen), ր (langer Stamm links)
ե | A–B | Stamm links A–B, unten u-Schale nach rechts, rechter Arm hoch bis knapp unter X, frei; Querstrich vom Stamm nach rechts etwas über X, frei. Zwischen Querstrich und rechtem Arm bleibt eine Lücke. | է (unten gerader Fuß statt Schale), և (kein Querstrich)
զ | X–D | Ring X–B links, geschlossen; Stamm rechts X–D; Fuß bei D nach rechts. In der Schreibschrift ist der Ring oben offen; für den Druck geschlossen. | գ (Strich auf B), ղ (links offen), ջ (Schlaufe läuft spitz zu), q
է | A–B | Stamm A–B; Querstrich vom Stamm nach rechts bei etwa X, frei; Fuß bei B nach rechts, sein Ende darf kurz nach unten knicken. Keine Schale. | ե (Schale), E (oben kein Balken)
ը | X–D | Stamm links X–D; oben Bogen nach rechts, rechter Arm bis B, frei; Fuß bei D nach rechts. | ր (kein Fuß), բ (Strich auf B), ղ (langer Stamm rechts)
թ | X–D | Stamm links X–D; oben Bogen nach rechts; rechte Seite abwärts bis B, dort nach links eingerollt zu einem kleinen geschlossenen Ring M–B. Der Ring wird oben durch einen Querstrich bei M geschlossen, der die rechte Seite kreuzt und nach rechts übersteht. Ring berührt den linken Stamm nicht. | ք (Ring am Stamm), ր (kein Ring), ը
ժ | A–B | Stamm rechts A–B, unten Bogen nach links zu einem geschlossenen Ring X–B; oben schließt ein Querstrich bei X den Ring, kreuzt den Stamm und steht rechts über. Stamm oben gerade. | ծ (oben geschwungen), d
ի | A–D | Langer Stamm links A–D, gerade; bei X Bogen nach rechts, rechter Arm bis B, frei. | հ (Stamm endet auf B), խ (dritter Arm), ր (Stamm nur bis X)
լ | X–D | Ein Stamm X–D, Fuß bei D nach rechts. | ւ (steht auf B), շ (oben Haken), l
խ | A–D | Langer Stamm links A–D; bei X Bogen nach rechts → mittlerer Arm bis B –u-Schale→ rechter Arm hoch bis X, frei. Also ի, dessen Arm unten in ein u weiterläuft. | ի (nur ein Arm), կ (Schale direkt am langen Stamm)
ծ | A–B | Ring X–B, geschlossen; seine rechte Seite läuft oben weiter: –nach links geneigt hoch→ Am-links, Ende frei, oft mit kurzem Knick. Querstrich bei X schließt den Ring oben, kreuzt den Zug und steht rechts über. Wie δ mit Querstrich. | ժ (gerader Stamm rechts), ճ (Kreuzung, Zug nach rechts oben), δ
կ | A–D | Linker Stamm A–B –unten waagrecht oder mit Schale→ rechter Stamm X–D. Zwei versetzte Stämme, auf B verbunden, oben offen. | վ (umgekehrt: rechts hoch, mit Fuß), խ, ս, պ
հ | A–B | Stamm links A–B, Schulterbogen bei X, rechter Arm bis B. Wie h, Stamm oben gerade. | ի (Stamm bis D), ո (Stamm nur bis X), h
ձ | A–B | Oben Zickzack: Am-links (freies Ende) –kurz abwärts→ knapp über X –waagrecht oder schräg nach rechts→ Ecke Xr –schräg nach links unten→ Bl. Darunter geschlossene Schale M–B: linke Seite vom Schrägzug, Boden auf B, rechte Seite ein Schenkel von M nach Br, der rechts mit kleinem Auslauf auf B endet. In der Schreibschrift sitzt der Buchstabe tiefer (X–D) und hat unten eine Schleife. ? | ճ (oben zwei freie Enden, X-Kreuzung), ծ (Querstrich rechts), չ (keine Schale)
ղ | X–D | n-Bogen: linker Arm X–B, frei; rechter Stamm X–D; Fuß bei D nach rechts. | դ (Strich auf B), ռ (alles auf B), ը (langer Stamm links), զ (Ring)
ճ | A–B | Zwei Züge kreuzen sich bei X: Zug 1 von Ar (freies Ende, kurzer Haken nach rechts) –schräg nach links unten→ Bl –Boden auf B→ Br. Zug 2 von Xl (freies Ende) –Bogen nach rechts→ Mr → Br. Unter der Kreuzung geschlossenes Dreieck mit runder rechter Seite. | ծ (Zug oben nach links, Querstrich rechts), ձ (Zickzack), ժ
մ | A–B | Linker Arm X–B –u-Schale→ rechter Stamm B–A, oben Strich oder Bogen nach rechts, Ende frei. Links nur bis X, rechts bis A. | ս (ohne Oberlänge), ն (gespiegelt: hoher Stamm links, Fahne nach links)
յ | X–D | Stamm X–D, unten Bogen nach links, Ende frei. Kein Punkt. | j, ց (Ring), լ (Fuß nach rechts)
ն | A–B | Linker Stamm A–B, oben Fahne nach links (Ende frei, leicht nach oben) –unten u-Schale→ rechter Arm bis X, frei. | մ, ե (Querstrich nach rechts), և (keine Fahne)
շ | X–D | Oben Haken: Xl (freies Ende) –Bogen nach rechts→ Mr –schräg nach links unten→ Dl –Fuß→ Dr. Wie eine 2 von X bis D. | չ (oben Zickzack), ջ (oben geschlossen), 2
ո | X–B | Stamm links X–B, Schulterbogen, rechter Arm bis B. Wie n. | ռ (Fuß), ղ, n
չ | X–D | Zickzack: Xm-links –kurz abwärts→ zwischen X und M –waagrecht nach rechts→ Ecke r –schräg nach links unten→ Dl –Fuß→ Dr. Ecken deutlich, keine geschlossene Fläche. | շ (runder Haken), ջ, 2
պ | X–D | Drei Stämme ab X, unten auf B durch zwei u-Schalen verbunden; der rechte Stamm geht weiter bis D. Oben offen. | ա (rechts nur bis B), կ (zwei Stämme)
ջ | X–D | Oben geschlossene Schlaufe X–B: runder Kopf, unten spitz zulaufend; aus der Spitze läuft der rechte Zug weiter schräg nach links unten → Dl –Fuß→ Dr. Wie շ mit geschlossenem Kopf. | շ, չ (offen), զ (runder Ring am geraden Stamm rechts)
ռ | X–B | Wie ո, dazu Fuß auf B vom rechten Arm nach rechts. | ո (kein Fuß), ղ (rechter Stamm bis D), n
ս | X–B | Zwei Arme X–B, unten u-Schale, oben offen. Wie u. | ա, կ, u
վ | A–D | Linker Arm X–B –unten verbunden auf B→ rechter Stamm A–D; Fuß bei D nach rechts. | կ (links hoch, kein Fuß), պ, լ
տ | X–B | Linker Arm X–B –u-Schale→ mittlerer Stamm X–B –Schulterbogen→ rechter Arm bis B. Wie u und n mit gemeinsamem Mittelstamm. | ա (rechts u statt n), փ (Mittelstamm A–D), m
ր | X–D | Stamm links X–D; Schulterbogen, rechter Arm bis B, frei. Kein Strich, kein Fuß. | բ, ը, ի (Stamm bis A), դ, p (Ring)
ց | X–D | Ring X–B, geschlossen; Stamm rechts X–D, unten Bogen nach links, Ende frei. Wie einstöckiges g. | գ (gerader Stamm, Strich), զ (Fuß nach rechts), յ, g
ւ | X–B | Stamm X–B, Fuß auf B nach rechts. | լ (bis D), ı
փ | A–D | Langer Mittelstamm A–D. Links Arm Xl–B –unten auf B→ Stamm. Rechts vom Stamm bei X Bogen → rechter Arm bis B, frei. Links also unten, rechts oben verbunden; keine geschlossene Fläche. | տ, ֆ, Փ
ք | X–D | Stamm links X–D; rechts am Stamm Ring von X bis knapp über B, geschlossen; Querstrich auf B kreuzt den Stamm und steht links und rechts über. | բ (rechter Arm offen), p (kein Querstrich), ր
օ | X–B | Ring X–B, geschlossen. | o
ֆ | A–D | Senkrechter Mittelstamm A–D. Darüber ein S-Zug: vom Stammkopf A nach links → kleine Schlaufe A–X, zurück durch den Stamm bei X → große Schale rechts X–B → über B zurück durch den Stamm → links, Ende frei, leicht ansteigend. Zwei geschlossene Flächen: links oben und rechts unten. | փ, ք, $
և | A–B | Linker Stamm A–B –u-Schale→ rechter Arm X–B, Fuß auf B nach rechts. Kein Querstrich oben. | ե (Querstrich, kein Fuß), ն (Fahne links oben), ւ

### Entscheidungshilfe für die ähnlichen Kleinbuchstaben

- Langer Stamm links, X–D: ր (nichts), բ (Strich auf B), ը (Fuß bei D), թ (kleiner Ring rechts), ք (Ring am Stamm + Kreuzstrich).
- Langer Stamm rechts, X–D: դ (Strich auf B), ղ (Fuß bei D), գ (Ring + Strich auf B), զ (Ring + Fuß bei D), ց (Ring + Bogen nach links).
- Zwei Stämme mit Verbindung auf B: ս (beide X–B), կ (links A–B, rechts X–D), վ (links X–B, rechts A–D + Fuß), մ (links X–B, rechts A–B + Fahne nach rechts), ն (links A–B + Fahne nach links, rechts X–B), և (links A–B, rechts X–B + Fuß).
- 2-förmig, X–D: շ (offener runder Haken), չ (eckiger Zickzack), ջ (geschlossener Kopf).

## 3. Armenisch, Großbuchstaben

Alle Großbuchstaben stehen in der serifenlosen Druckform auf B und reichen bis A. Ältere Formen ziehen manche Stämme (Բ Գ Դ Թ Ի Խ Կ Հ Պ Ր Փ Ք) unter die Grundlinie; das ist Zierform und entfällt.
M ist hier die Mitte zwischen A und B.

Zeichen | Zonen | Züge | leicht zu verwechseln mit
---|---|---|---
Ա | A–B | Linker Stamm A–B –u-Schale→ rechter Stamm hoch bis A; am unteren Ende des rechten Stamms kurzer Fuß nach rechts, leicht fallend oder auf B. Die feine innere Bogenlinie alter Formen entfällt. | Ս (kein Fuß), U
Բ | A–B | Stamm links A–B; oben Bogen nach rechts, rechter Arm kurz, endet frei über M; Querstrich vom Stamm nach rechts bei M oder knapp darunter, steht über den Arm hinaus. | Ր (kein Querstrich), Ը (Strich auf B), F
Գ | A–B | Ring A–M links oben, geschlossen; Stamm rechts A–B; auf Höhe der Ringunterkante (M) Querstrich vom Stamm nach rechts. | Դ (links offen), Զ, 9
Դ | A–B | Oben Bogen; linker Arm kurz, frei über M; rechter Stamm A–B; Querstrich vom rechten Stamm nach rechts etwa bei M. | Ղ (Strich auf B), Ռ (linker Stamm bis B), Գ
Ե | A–B | Stamm links A–B –u-Schale→ rechter Arm hoch bis unter M, frei; Querstrich vom Stamm nach rechts über M, frei. Lücke dazwischen. | Է, Ն (Fahne nach links), Լ
Զ | A–B | Runder Ring von A bis unter M, geschlossen; von seiner rechten unteren Seite Zug –schräg nach links unten→ B; dort langer Querstrich auf B, von links des Ansatzes bis nach rechts. | Ջ (Kopf läuft spitz in den Zug), Չ und Ձ (Kopf offen), 2
Է | A–B | Stamm links A–B; Querstrich nach rechts über M; Fuß auf B nach rechts. Oben kein Balken. | Ե (Schale), Ը, E, Լ
Ը | A–B | Stamm links A–B; oben Bogen, rechter Arm kurz, frei etwa bei M; Fuß auf B nach rechts. | Բ, Ր, Ղ (gespiegelter Stamm)
Թ | A–B | Stamm links A–B; oben breiter Bogen; rechte Seite abwärts und unten nach links eingerollt zu kleinem geschlossenem Ring unterhalb M; Querstrich bei M schließt den Ring oben, kreuzt die rechte Seite und steht rechts über. Ring berührt den Stamm nicht. | Ք, Ր, Ո
Ժ | A–B | Stamm rechts der Mitte A–B, unten Bogen nach links → geschlossener Ring M–B links vom Stamm; Querstrich bei M als Ringdach, kreuzt den Stamm und steht rechts über. | Ճ, Ծ, d
Ի | A–B | Stamm links A–B; zwischen A und M Schulterbogen nach rechts, rechter Arm frei, endet unter M, nicht auf B. | Ւ (Arm schwingt nach außen), Խ, h
Լ | A–B | Stamm links A–B, Fuß auf B nach rechts. Wie L. | Է, L
Խ | A–B | Stamm links A–B; zwischen A und M kurzer Querstrich nach rechts zum linken Arm einer u-Schale; Schale endet unten knapp unter M, rechter Arm hoch bis zur Höhe des Querstrichs, frei. Die Schale hängt über B. | Ի (keine Schale), Կ, Մ
Ծ | A–B | Großer Ring B bis knapp unter A, geschlossen; darauf ein aufliegender Strich bei A, breiter als der Ring: linkes Ende knickt nach oben, rechtes nach unten. Strich berührt den Ring oben Mitte. | Շ (rechts offen), Օ (kein Strich), Ō
Կ | A–B | Linker Stamm von A bis unter M –Bogen oder waagrecht nach rechts→ rechter Stamm; der beginnt zwischen A und M und geht bis B. Zwei versetzte Stämme, Verbindung über B. | Վ (rechts höher, mit Fuß), Ս, Ч
Հ | A–B | Ar-Mitte (freies Ende) –schräg nach links unten→ spitze Ecke links etwa bei M –flacher schräg nach rechts unten→ rechts über B –kurz senkrecht→ Br. Nur Geraden, rechts offen. | Շ, Z, <
Ձ | A–B | Oben offener Haken: links zwischen A und M (freies Ende) –Bogen über A→ rechts –schräg nach links unten→ B; dort kleine liegende geschlossene Schlaufe nach links, der Zug läuft daraus nach rechts auf B weiter, Ende leicht hoch. | Չ (Strich statt Schlaufe), Զ, 2
Ղ | A–B | Oben Bogen; linker Arm kurz, frei über M; rechter Stamm A–B; Fuß auf B nach rechts. | Դ (Strich bei M), Ը, Ո
Ճ | A–B | Zwei Züge kreuzen sich über M: Zug 1 von Am-rechts –abwärts nach links→ runde linke Seite → Boden auf B → Br. Zug 2 von links knapp unter A –gerade schräg nach rechts unten→ Br. Unten geschlossene Fläche mit runder linker Seite, oben zwei freie Arme. | Ծ, Ժ, X, &
Մ | A–B | Linker Stamm A–B –u-Schale→ rechter Stamm B–A; am Kopf des rechten Stamms Strich nach rechts, frei. | Ս (kein Strich), Ա (Fuß unten), Ն
Յ | A–B | Wie 3: oberer Bogen links offen, untere größere Schale links offen; an der Einschnürung bei M ein Querstrich nach links, der über beide Teile hinausreicht. | Ց (oben geschlossen), 3
Ն | A–B | Linker Stamm A–B, am Kopf Strich nach links, frei –unten u-Schale→ rechter Arm hoch bis etwa M, frei. | Մ, Ս, Ե, Լ
Շ | A–B | Große C-Rundung, rechts offen, unten Ende rechts leicht hoch; darauf bei A ein Strich, der links übersteht und rechts schräg nach unten abfällt. C und Strich treffen sich oben. | Ծ (geschlossen), C, G
Ո | A–B | Stamm links B–A –Rundbogen→ rechts bis B. Unten offen, kein Fuß. | Ռ (Strich rechts), Ղ, ∩
Չ | A–B | Oben offener Haken wie Ձ: links zwischen A und M –Bogen über A→ rechts –schräg nach links unten→ kurz über B Mitte; dort ein kurzer, schräger Strich, von links oben nach rechts unten fallend, Ende auf B. Keine Schlaufe. | Ձ, Զ (Kopf geschlossen), 2
Պ | A–B | Oben Bogen über drei Stämme: linker Arm kurz, frei etwa bei M; mittlerer Stamm hängt vom Bogen herab, endet frei unter M; rechter Stamm bis B. Unten offen. | Ո, Ռ, M
Ջ | A–B | Tropfenkopf: oben runder Bogen bei A, linke und rechte Seite laufen unten zusammen (linke Seite schwingt nach rechts ein, rechte Seite schräg nach links); aus dem Treffpunkt unter M kurzer Zug → B; dort langer Querstrich auf B, links und rechts überstehend. | Զ (runder Ring, Zug von rechts), Չ, 2
Ռ | A–B | Wie Ո, beide Stämme bis B; vom rechten Stamm Querstrich nach rechts etwas unter M. | Ո, Դ (linker Arm kurz)
Ս | A–B | Zwei Stämme, unten u-Schale, oben offen. | Ա, Մ, U
Վ | A–B | Linker Arm beginnt zwischen A und M, abwärts –Bogen unter M→ rechter Stamm; rechter Stamm A–B, höher als der linke; Fuß auf B nach rechts. | Կ (links höher, kein Fuß), Լ
Տ | A–B | S-Zug: oben rechts frei, unten links frei. | S
Ր | A–B | Stamm links A–B; oben Bogen, rechter Arm kurz, frei etwa bei M. Sonst nichts. | Բ, Ը, Ո (rechter Arm bis B), Ի
Ց | A–B | Oben kleiner Ring A bis über M, geschlossen; darunter größere Schale: links bei M (freies Ende) –unter dem Ring entlang, ihn berührend→ rechts –Bogen über B→ links hoch, frei. Unterer Teil links offen. Wie eine 8, unten links offen. | Յ (oben offen), 8, 9
Ւ | A–B | Stamm links A–B; zwischen A und M kurzer Zug nach rechts, der abwärts schwingt und unter M waagrecht nach außen (rechts) ausläuft, frei. | Ի (Arm endet senkrecht), Ր, Բ
Փ | A–B | Senkrechter Mittelstamm A–B; Ring, geschlossen, vom Stamm halbiert; Ring etwas kleiner als der Stamm, oben und unten steht er über. | Ֆ, Φ
Ք | A–B | Stamm links A–B; rechts oben am Stamm Ring A–M, geschlossen; Querstrich zwischen M und B kreuzt den Stamm, links kurz, rechts länger. | Բ (rechts offen), P, ₽
Օ | A–B | Ring, geschlossen. | O, Ծ
Ֆ | A–B | Senkrechter Mittelstamm A–B; S-Zug darüber: vom Stammkopf nach links → kleine Schlaufe A–M, durch den Stamm bei M → große Schale rechts M–B → auf B zurück zum Stamm und weiter nach links, Ende leicht hoch, frei. | Փ, $, Տ

## 4. Armenische Satzzeichen

Hohe Zeichen sitzen um A, über der x-Höhe; ՛ ՜ ՞ stehen über und leicht rechts vom betonten Vokal. Alle klein.

Zeichen | Zonen | Züge | leicht zu verwechseln mit
---|---|---|---
՚ | bei A | Apostroph: kleiner Bogen, rechts bauchig, nach links offen (wie kleine hohe schließende Klammer oder 9-förmiges Komma). | ’, ՝
՛ | bei A | Betonung: kurzer gerader Strich, von links unten nach rechts oben steigend. | ´, ՝ (fällt)
՜ | bei A | Ausruf: kurze Welle, schräg von links unten nach rechts oben ansteigend, linkes Ende rollt etwas ein. ? | ~, ՛ (gerade), ՞
՝ | bei A | Kurze Pause: kurzer gerader Strich, von links oben nach rechts unten fallend. | `, ՛ (steigt)
՞ | bei A, größer als ՛ | Frage: kleiner, fast voller Kreis, unten offen; beide Enden frei, eines läuft als kurzer Schwanz aus. Kein Punkt darunter. Lage der Öffnung unsicher. ? | °, ՜, ?
՟ | über A | Abkürzung: flacher waagrechter, leicht gewellter Strich über den Buchstaben, breiter als die anderen Zeichen. Nur historisch. ? | ~, ¯
։ | X–B | Satzende: zwei gleiche Punkte übereinander, einer auf B, einer unter X. | : (gleich gebaut)
֊ | um M | Trennstrich: kurzer waagrechter Strich, etwas kürzer als ein normaler Bindestrich; in manchen Vorlagen am rechten Ende leicht ansteigend. ? | -, ՝
