# Afrika: Äthiopisch, N'Ko, Tifinagh (Beschreibung in Worten)

Rolle: Beschreiber. Es wurde keine Schriftdatei geöffnet, geladen oder gerendert, und es steht hier keine Koordinate. Hilfsbilder lagen nur im Scratchpad.

## Quellen

Handschrift und gemalte Schrift (Bild angesehen):
- https://commons.wikimedia.org/wiki/File:Ethiopic_letters_on_the_wall_of_Abyssinia,_Brighton.jpg – Foto einer Wand mit aufgemalter äthiopischer Zeichentafel, alle 7 Ordnungen. Hauptquelle Äthiopisch.
- https://commons.wikimedia.org/wiki/File:Zgh_tåvlea_letes.jpg – handgemalte Schultafel Tifinagh mit Lautnamen. Hauptquelle Tifinagh.
- https://commons.wikimedia.org/wiki/File:Neo_Tifinagh_handwriting.jpg und …/File:Neo-Tifinagh_handwrting.jpg – Handschrift.
- https://commons.wikimedia.org/wiki/File:Online_N'ko_classroom_via_WhatsApp.jpg – Foto einer Wandtafel, Kreide.
- https://commons.wikimedia.org/wiki/File:Grave_of_Kanté_Soulemane,_inventeur_de_l'alphabet_N'Ko.jpg – gemaltes Schild (Ziffern 1922, 1987).
- https://www.unicode.org/wg2/docs/n2765.pdf – N'Ko-Antrag: gelesen wurde der Text. Angesehen wurden nur die eingebetteten Scans (Fibel 2003, handgeschriebene Alphabettafel, Briefe, Manuskript 1952), die Zeichentabellen der Seiten nicht.

Bücher (Text und Scan alter Drucke, Bleisatz):
- https://archive.org/details/ethiopicgrammar00dill_0 – Dillmann, Ethiopic Grammar, 1907, §§ 14–16 (beschreibt die Vokalbildung in Worten) und Tafel I.
- https://archive.org/details/b28741286 – Isenberg, Grammar of the Amharic Language, 1842, S. 3–4 und Alphabettafel.

Text: Unicode Core Spec 16 Kap. 19; https://www.w3.org/TR/elreq/ (Namen der Satzzeichen); https://r12a.github.io/scripts/nkoo/nqo.html (Verbindung, Tonzeichen); Wikipedia „Geʽez script“ und „N'Ko script“; Unicode `confusables.txt`.

Offengelegt, weil es keine Handschrift ist: Angesehen wurden auch https://commons.wikimedia.org/wiki/File:Amharic_alphabet_Fidel_ፊደል.gif (kleine, vermutlich mit einer Schrift gesetzte Tabelle; diente am Anfang als Überblick, auch über die -wa-Formen und Labiovelare) und https://commons.wikimedia.org/wiki/File:Panneau_informatif_en_alphasyllabaire_Gueze.jpg (Foto eines gedruckten Banners). Auch Teile der N'Ko-Fibel und die beiden Grammatiken sind gedruckt. Beschrieben ist überall nur der Bau der Zeichen, keine Proportion. Die Satzzeichen, die meisten -wa-Formen und die Zuordnung ߯/߱ stützen sich zum Teil auf Vorwissen.

---

# 1. Äthiopisch

Geschrieben von links nach rechts, keine Groß- und Kleinbuchstaben, nichts verbunden. Alle Zeichen stehen auf B und reichen bis A. M ist die halbe Höhe. Eine echte Unterlänge gibt es nicht: „langes Bein“ heißt, dass der Körper nach oben rückt und kleiner wird und nur dieses Bein B erreicht.

## Bausteine

- **Tick**: kurzer senkrechter Abschluss am Ende eines Querstrichs, zeigt nach unten.
- **Arm rechts**: kurzer Querstrich vom Bein nach rechts, am Ende Tick. Sitzt um M.
- **Fuß rechts**: Bein biegt an B nach rechts, kurzer Querstrich, am Ende Tick.
- **Fuß links**: dasselbe nach links.
- **Fußring**: das Bein endet an B in einem kleinen geschlossenen Ring, der rechts am Bein liegt.
- **Dach**: waagerechter Strich ganz oben, an beiden Enden ein Tick, auf einem kurzen Stiel über dem Buchstaben.
- **Knick**: der Stamm bricht ab, springt ein kleines Stück waagerecht zur Seite und läuft weiter.
- **wa-Balken**: Querstrich an B quer unter dem Bein, steht links und rechts über, an beiden Enden Tick.

## Regel für die Ordnungen

| Ordnung | Regel |
|---|---|
| 1. ä | Grundform |
| 2. u | Arm rechts am rechten Bein, um M |
| 3. i | Fuß rechts am rechten Bein |
| 4. a | rechtes Bein lang, die übrigen enden um M. Bei nur einem Bein: Fuß links |
| 5. e | wie 3., aber Fußring statt Fuß |
| 6. ə | unregelmäßig, siehe Reihe |
| 7. o | linkes Bein lang, die übrigen enden um M; oder kleiner Ring oben. Siehe Reihe |

## Grundformen (1. Ordnung)

ሀ | A–B | Al –gerade→ Bl –bogen unten→ Br –gerade→ Ar. Oben offen, runder Boden | U, ህ
ለ | A–B | kurzer Stiel Am, daraus zwei Beine: leicht gespreizt nach Bl und Br. Unten offen | Λ, ሰ
ሐ | A–B | Bogen mit drei Beinen (l, m, r) nach B, der mittlere Strich ragt oben über den Bogen bis A | ጠ (oben glatt)
መ | A–B | zwei gleich große geschlossene Ringe nebeneinander, oben durch einen Strich verbunden, der Zwischenraum ist unten offen | ወ
ሠ | A–B | drei Striche l, m, r von A nach unten, unten durch zwei runde Bögen verbunden, oben offen | ш, W
ረ | A–B | Am –leicht schräg→ Ml –bogen→ Bl –gerade→ Br mit Tick nach unten. Rechts offen | ሪ
ሰ | A–B | runder Bogen mit zwei senkrechten Beinen Bl, Br, oben in der Mitte ein kurzer Stiel bis A | በ (ohne Stiel), ለ
ሸ | A–B | ሰ mit Dach auf dem Stiel | ቨ
ቀ | A–B | geschlossener Ring, senkrechter Strich mitten hindurch, der oben und unten über den Ring ragt | ወ (Strich nur innen), Φ
ቐ | A–B | ቀ mit Dach auf dem oberen Strichende | ቀ
በ | A–B | runder Bogen mit zwei senkrechten Beinen, oben glatt, unten offen | ሰ, ሀ umgedreht
ቨ | A–B | በ mit Dach, kurzer Stiel zwischen Dach und Bogen | ሸ
ተ | A–B | senkrechter Stamm Am→Bm, Querstrich im oberen Drittel, an beiden Enden Tick | ቸ, †
ቸ | A–B | ተ mit zusätzlichem Dach oben auf dem Stamm, also zwei Querstriche übereinander | ተ
ኀ | A–B | Stamm von Am, daran links ein kurzer Querstrich mit Tick; darunter Knick nach rechts, dann gerade nach B | ነ (ohne linken Strich), ገ
ነ | A–B | kurzer Stamm Am, um M Knick nach rechts, dann gerade nach B | ኀ, 1
ኘ | A–B | ነ mit Dach | ፐ
አ | A–B | kurzer Hals oben, Knick nach rechts, von dort langes schräges Bein nach Bl; aus dessen Mitte zweigt rechts mit rundem Ansatz ein Bein nach Br ab | ከ
ከ | A–B | kurzer Hals oben links, unten daran Ansatz eines runden Bogens mit zwei senkrechten Beinen Bl, Br | አ (schräg), በ mit Hals links
ኸ | A–B | ከ mit Dach auf dem Hals | ከ
ወ | A–B | breiter geschlossener Ring, senkrechter Strich innen von oben bis unten, ragt nicht hinaus | ቀ, መ
ዐ | A–B | hoher schmaler geschlossener Ring, innen leer | O, ፀ
ዘ | A–B | zwei Senkrechte l und r von A nach B, Querstrich um M | H
ዠ | A–B | wie ዘ, beide Senkrechten biegen oben nach außen um, mit Tick (linke nach links, rechte nach rechts) | ዘ
የ | A–B | senkrechter Stamm links A–B, oben rechts daran ein geschlossener Ring A–M | P
ደ | A–B | wie የ, unten am Stamm Fußstrich nach beiden Seiten, beide Enden mit Tick | የ
ጀ | A–B | ደ mit Dach | ደ
ገ | A–B | links oben Tick, davon Strich oder Bogen nach rechts, dann rechtes Bein gerade nach B | 7, ኀ
ጠ | A–B | glatter Bogen oben, drei Beine l, m, r nach B, unten offen | ሐ, m
ጨ | A–B | ጠ, jedes der drei Beine endet in einem Fußring | ጠ
ጰ | A–B | oben kleiner geschlossener Ring mit kurzem Stiel darüber bis A; unter dem Ring spreizen zwei Beine nach Bl und Br | ጸ
ጸ | A–B | wie ጰ ohne Stiel | ጰ, 8
ፀ | A–B | ዐ mit Querstrich innen um M, von Rand zu Rand | θ, ዐ
ፈ | A–B | Hals von Am schräg nach links wie ረ, untere Hälfte ist eine geschlossene Schlinge M–B; an B läuft die Grundlinie rechts weiter und endet mit Tick | ረ (offen)
ፐ | A–B | Dach, darunter ein senkrechter Stamm bis B | T, ተ

## Ordnungen je Reihe

„Regel“ heißt: genau die Tabelle oben. Reihen mit Dach (ሸ ቐ ቨ ቸ ኘ ኸ ጀ) verhalten sich wie ihre Grundreihe (ሰ ቀ በ ተ ነ ከ ደ), das Dach kommt oben darauf.

**Zweibeinige Reihen, 2.–5. nach Regel, 7. = linkes Bein lang, rechtes endet um M:**
ሰ/ሸ, በ/ቨ, አ, ከ/ኸ, ዘ, ዠ, ጰ, ጸ. Beispiel: ቡ Arm rechts, ቢ Fuß rechts, ባ linkes Bein kurz, ቤ Fußring, ቦ rechtes Bein kurz.
Bei ዘ und ዠ bleibt der obere Teil beider Senkrechten stehen, kürzer wird nur der Teil unter dem Querstrich. Der Arm der 2. Ordnung sitzt dort unter dem Querstrich.
Die 6. Ordnung in diesen Reihen:
- ስ ሽ: der Stiel oben ist geknickt, sein oberes Stück nach links versetzt.
- ብ ቭ: kurzer Strich mit Tick vom linken Bein nach **links**, etwas über M.
- እ: zweiter Knick im Hals, der Hals hat also zwei Stufen statt einer.
- ክ ኽ: das linke Bein ist unter dem Bogen geknickt, der untere Teil läuft schräg nach Bl.
- ዝ: die linke Senkrechte biegt oben nach links um, mit Tick; rechte glatt.
- ዥ: zusätzlicher Knick oder kurzes Häkchen auf dem linken oberen Haken. ?
- ጵ ጽ: kurzer Strich mit Tick vom **oberen Ring** nach rechts.

**ሀ** | ሁ Arm rechts am rechten Strich. ሂ ሃ ሄ: das U wird eine kleine Schale in der oberen Hälfte, der rechte Strich läuft weiter nach B (ሃ glatt, ሂ Fuß rechts, ሄ Fußring). ህ: der linke Strich hat oben einen Knick, das obere Stück ist nach links versetzt. ሆ: rechter Strich trägt oben außen rechts einen kleinen Ring.
**ለ** | 2.–5. Regel. ል: linkes Bein endet unten in einem kleinen Ring, der nach innen zeigt, rechtes gerade. ሎ: Arm rechts, an dessen Ende ein kleiner Ring statt Tick; beide Beine gleich lang.
**ሐ** | 2., 3., 5. Regel am rechten Bein. ሓ rechtes Bein lang, linkes und mittleres kurz. ሕ: der Stiel über dem Bogen ist geknickt, oberes Stück nach links. ሖ linkes Bein lang, mittleres und rechtes kurz.
**መ** | ሙ Arm rechts am rechten Ring, tief angesetzt. ሚ ማ ሜ: Ringe rücken nach oben, die rechte Seite des **rechten** Rings läuft als Bein nach B (ማ glatt, ሚ Fuß rechts, ሜ Fußring). ም: Bein unter dem **linken** Ring, leicht schräg nach links unten. ሞ: Bein unter dem linken Ring, gerade, als Verlängerung von dessen rechter Seite, also fast in der Mitte des Zeichens.
**ሠ** | ሡ Arm rechts. ሢ ሣ ሤ: rechter Strich als Bein nach B (Fuß rechts / glatt / Fußring), Bögen enden um M. ሥ: **linker** Strich als Bein nach B. ሦ: **mittlerer** Strich als Bein nach B.
**ረ** (ganz unregelmäßig) | ሩ: an der Stelle, wo der Bogen B erreichen würde, ein kurzer Stamm nach unten, daneben nach rechts Arm mit Tick. ሪ: wie ረ, aber das rechte Ende der Grundlinie biegt nach **oben**. ራ: Grundlinie steigt rechts hoch bis etwa M, geht kurz nach rechts und fällt als kurzes Bein nach B. ሬ: kleiner Ring am rechten Ende der Grundlinie. ር: C-Form, oben rechts kurzer Haken nach unten, unten rechts Fuß mit Tick. ሮ: wie ር, oben rechts kleiner geschlossener Ring statt Haken.
**ቀ/ቐ** (ein Stamm) | ቁ Arm rechts am Stamm unter dem Ring. ቂ Fuß rechts. ቃ Fuß links. ቄ Fußring. ቅ: oberes Strichende geknickt, nach links versetzt. ቆ: kleiner Ring oben auf dem Strichende (bei ቖ Dach darüber).
**ተ/ቸ** (ein Stamm) | ቱ zweiter, tieferer Arm nur rechts. ቲ Fuß rechts. ታ Stamm biegt unten zu Fuß links. ቴ Fußring. ት: oberes Stammende geknickt, nach links versetzt. ቶ: kleiner Ring oben auf dem Stamm (bei ቾ Dach darüber).
**ኀ** | ኁ Arm rechts. ኂ Fuß rechts. ኃ Stamm biegt unten nach links. ኄ Fußring. ኅ: wie ኀ, der obere Teil ist noch einmal gebrochen. ? ኆ: wie ኖ, dazu links oben der kurze Strich mit Tick.
**ነ/ኘ** | ኑ Arm rechts. ኒ Fuß rechts. ና: oben rechts Tick, Bogen nach links, um M Knick zurück zur Mitte, dann Stamm nach B. ኔ Fußring. ን: oben links Tick, kurzer Strich nach rechts, Knick, dann Stamm nach B. ኖ: wie ና, oben rechts kleiner Ring statt Tick. Mit Dach ebenso ኛ ኝ ኞ.
**ወ** | ዉ Arm rechts **unten** am Ring. ው Arm rechts **um M oder höher** am Ring (nur diese Höhe unterscheidet beide). ዊ ዋ ዌ: Ring nach oben, Stamm aus der Ringmitte nach B (Fuß rechts / glatt / Fußring). ዎ: Ring fast in voller Größe, darunter kurzer Fuß, der nach links ausweicht.
**ዐ** | ዑ Arm rechts. ዒ ዓ ዔ: kleiner Ring oben links, Bein von dessen **rechter** Seite nach B (Fuß rechts / glatt / Fußring). ዕ: ganzer Ring, oben kurzer Stiel. ዖ: kleiner Ring oben rechts, Bein von dessen **linker** Seite schräg nach Bl.
**ፀ** | genau wie ዐ, der Querstrich bleibt im Ring: ፁ ፂ ፃ ፄ ፅ ፆ.
**የ** | ዩ Arm rechts am Stamm unter dem Ring. ዪ: Arm rechts, der noch eine Stufe nach unten rechts macht. ያ Fuß links. ዬ: Ring rechts am Ende eines kurzen Arms, der Stamm läuft weiter bis B. ይ: Fußstrich nach beiden Seiten, links Tick nach unten, rechts nach oben gebogen. ዮ: Arm rechts mit Tick oben am Ring.
**ደ/ጀ** | ዱ: Fußstrich rückt hoch, rechts darunter kurzer Stamm nach B mit Arm rechts. ዲ: Fußstrich rückt hoch, nur links mit Tick, rechts führt ein Bein weiter nach B mit Fuß rechts. ዳ: wie ዲ ohne Fuß. ዴ: Fußstrich, links Tick, rechts Ring. ድ: Grundform mit Arm rechts oben am Ring (wie ዮ). ዶ: Stamm läuft unter dem Ring nach links aus bis Bl, rechts um M kurzer Strich mit Tick.
**ገ** | ጉ ጊ ጌ Regel. ጋ: Bein biegt unten nach links, mit Tick. ግ: der linke obere Haken schließt sich zu einem kleinen Ring. ጎ: kurzer Stiel senkrecht oben auf dem Strich.
**ጠ** | ጡ ጢ ጤ Regel. ጣ rechtes Bein lang, zwei kurz. ጥ: mittlerer Stamm lang mit Knick, die äußeren Beine nur kurz (wie Ticks). ጦ linkes Bein lang, zwei kurz.
**ጨ** (Ringe bleiben) | ጩ Arm rechts, hoch. ጪ rechtes Bein ohne Ring, dafür Fuß rechts. ጫ rechtes Bein lang mit Ring, die anderen kurz mit Ring. ጬ: alle drei Fußringe, dazu rechts oben ein kurzer Arm mit kleinem Ring. ጭ mittleres Bein lang mit Ring, äußere kurz mit Ring. ጮ linkes Bein lang mit Ring, die anderen kurz mit Ring.
**ፈ** (unregelmäßig) | ፉ: Schlinge rückt hoch, darunter Bein leicht schräg nach links bis B, rechts Arm mit Tick. ፊ: wie ፈ, rechtes Ende der Grundlinie nach oben gebogen. ፋ: wie ፉ, Bein senkrecht unter der Schlinge, Arm rechts kürzer. ? ፌ: Ring am rechten Ende der Grundlinie. ፍ: oben C-Bogen mit Haken rechts, darunter Schlinge, darunter kurzes Bein mit Arm rechts. ፎ: C-Bogen mit kleinem Ring oben rechts, Schlinge unten, Grundlinie rechts mit Tick.
**ፐ** | ፑ Arm rechts. ፒ Fuß rechts. ፓ Fuß links. ፔ Fußring. ፕ Knick im Stamm unter dem Dach. ፖ: Stamm läuft unten schräg nach links aus, **ohne** Tick (Unterschied zu ፓ).

## Labiovelare

Grundkörper: ቀ, ኀ, ከ, ገ in der 1. Ordnung; bei ኳ ኴ der Körper von ካ (linkes Bein kurz).

ቈ ኈ ኰ ጐ | Arm rechts um M, am Ende **kleiner geschlossener Ring**. Kein Tick | ቆ, ሎ
ቊ ኊ ኲ ጒ | Arm rechts, kreuzt einen kurzen senkrechten Strich, von dessen unterem Ende Strich nach rechts unten mit Tick | ቍ
ቋ ኋ ኳ ጓ | wa-Balken unter dem Bein | ቃ, ካ
ቌ ኌ ኴ ጔ | wa-Balken, links Tick, rechts statt Tick ein Ring | ቄ
ቍ ኍ ኵ ጕ | Arm rechts mit Tick, auf dem Arm steht ein kurzer senkrechter Strich nach **oben** | ቊ (Strich geht nach unten weiter), ቁ

Die ቐ- und ኸ-Reihe (ቘ–ቝ, ዀ–ዅ) genauso, mit Dach.

## -wa-Formen

Regel: Körper der 4. Ordnung, statt des glatten Beinendes der wa-Balken an B.
ሏ (aus ላ), ሗ (ሓ), ሟ (ማ), ሧ (ሣ), ሷ (ሳ), ሿ (ሻ), ቧ (ባ), ቯ (ቫ), ዟ (ዛ), ዧ (ዣ), ጧ (ጣ), ጷ (ጳ), ጿ (ጻ).
ቷ ቿ ፗ | gerader Stamm von ተ ቸ ፐ, darunter wa-Balken; nicht aus der gebogenen 4. Ordnung.
ጯ | ጫ, wa-Balken unter dem Ring des langen Beins. ?
ኗ ኟ | ና ኛ mit wa-Balken. ?
ሯ | ረ, unter der Grundlinie kurzer Stamm und wa-Balken. ?
ዷ ጇ | ዳ ጃ mit wa-Balken. Das Zeichen hat dann zwei Querstriche: links oben den halben Fußstrich, unten den Balken. ?
ፏ | ፋ mit wa-Balken unter dem Bein (alte Drucke nehmen ፍ). ?

## Ziffern

Jede Ziffer steht zwischen zwei waagerechten Strichen, einem an A und einem an B, beide etwas breiter als das Zeichen. Der Körper liegt dazwischen, mit kleinem Abstand oder leicht berührend. In einer Zahl schließen die Striche benachbarter Ziffern fast aneinander.

፩ 1 | geschlossener Ring, der oben spitz in einen kurzen Hals ausläuft | ፬, ዕ
፪ 2 | senkrechter Stamm links, rechts zwei geschlossene Bögen übereinander | B
፫ 3 | Stamm links, oben Strich nach rechts mit Tick | Γ
፬ 4 | schmaler geschlossener Ring, leer | ዐ
፭ 5 | wie ራ: schräger Hals, Grundbogen, rechts kurzes Bein | ፯
፮ 6 | Z-Form: oben Strich, Schräge von rechts oben nach links unten, unten Strich nach rechts mit Tick; Schräge in der Mitte gebrochen | ፯, Z ?
፯ 7 | oben links Tick und Strich, Schräge nach rechts bis M, dann zurück nach Bl, unten Strich nach rechts mit Tick; wirkt wie Σ | ፮ ?
፰ 8 | oben Dach, gerader Stamm, unten wa-Balken | I mit Querstrichen, ፷
፱ 9 | geschlossener Ring mit Querstrich um M | ፀ
፲ 10 | einfacher senkrechter Stamm | I
፳ 20 | oben Dach, von dessen Mitte langes schräges Bein nach Bl, daraus rechts ein zweites Bein mit rundem Ansatz nach Br | አ mit Dach
፴ 30 | Welle: von Al nach unten, Bogen unten, hoch zur Mitte, Bogen oben, rechts hinab nach B; also U und umgekehrtes U verbunden | ሠ
፵ 40 | wie ሣ | ፴
፶ 50 | wie ሃ | ፵
፷ 60 | wie ፰, der Stamm hat in der Mitte einen Knick | ፰
፸ 70 | wie ሮ: C-Form, oben rechts kleiner Ring, unten Fuß mit Tick | ፫
፹ 80 | oben Dach, darunter **zwei** senkrechte Beine | Π
፺ 90 | wie ኀ: oben links Tick und Strich, Stamm mit Knick nach B | ፯
፻ 100 | wie የ | P
፼ 10000 | zwei ፻ nebeneinander, durch einen kurzen Strich verbunden, mit gemeinsamen Querstrichen oben und unten | ፻

## Satzzeichen

Punkte rund oder quadratisch wie die i-Punkte der Schrift.
፡ | zwei Punkte übereinander, einer in der oberen, einer in der unteren Hälfte | :
። | vier Punkte im Quadrat (zwei ፡ nebeneinander) | ::
፣ | zwei Punkte übereinander, **ein** waagerechter Strich über dem oberen Punkt („einfacher Strich“) | ፤ ?
፤ | zwei Punkte übereinander, **zwei** Striche: einer über dem oberen, einer unter dem unteren Punkt („doppelter Strich“) | ፣ ?
፥ | Punkt, waagerechter Strich um M, Punkt | ÷
፦ | zwei Punkte übereinander, rechts daneben um M ein kurzer Strich | :-
፧ | drei Punkte übereinander | ⋮
፨ | sieben Punkte: einer in der Mitte, sechs im Kreis darum | ※

---

# 2. N'Ko

Von rechts nach links, auch die Zahlen (höchste Stelle rechts). Eine Höhe: Buchstaben von B bis X, höhere Striche bis A. Links und rechts unten sind so gemeint, wie man sie auf dem Papier sieht.

**Verbindung:** Alle Buchstaben verbinden nach beiden Seiten. Es ändert sich **nur der Verbindungsstrich**: ein waagerechter Strich genau auf B, am Anfang nach links, am Ende nach rechts, in der Mitte nach beiden Seiten. Die Grundform bleibt gleich. Jeder Buchstabe muss dafür B berühren. Wo die Grundform unten einen eigenen Strich hat (ߏ ߐ ߛ ߡ ߘ), geht er im Verbindungsstrich auf. Einzeln steht der Buchstabe ohne Verbindungsstrich.

## Ziffern (nicht verbunden)

߀ 0 | A–B | hoher geschlossener Ring | O, ߋ
߁ 1 | A–B | Senkrechte Am→Bm, oben kurze Fahne schräg nach **rechts** unten, unten kurzer Fußstrich nach beiden Seiten | ߗ (Fahne links), gespiegelte 1
߂ 2 | A–B | lange Senkrechte **links** Al→Bl, um M Strich nach rechts, dann rechts hoch bis A | ߞ (gespiegelt)
߃ 3 | A–B | lange Senkrechte **rechts**, zwei kurze Striche nach **links**: um M und an B | ߔ (Striche oben und um M)
߄ 4 | A–B | Ar –gerade→ Mr –gerade→ Ml –gerade→ Bl –gerade→ Br. Eckig oder mit rundem Bauch links | 2, ߆ (gespiegelt)
߅ 5 | A–B | lange Senkrechte **links**, um M ein kurzer Strich nach **rechts** | ߃, ⊢
߆ 6 | A–B | Al –gerade→ Ml –gerade→ Mr –gerade→ Br. Stufe, nichts geschlossen | ߤ (Querstrich höher), ߞ
߇ 7 | A–B | Senkrechte links Al→Bl, von Bl Strich schräg nach rechts oben, endet offen, tiefer als A | V, ߈
߈ 8 | A–B | wie ߇, der schräge Strich ist oben durch einen Querstrich mit der Senkrechten geschlossen: schmales Dreieck rechts am Stamm, der Stamm ragt oben hinaus | ߇, b
߉ 9 | A–B | geschlossener Ring A–M, darunter Senkrechte aus der Ringmitte nach B | 9, ߐ (mit Fußstrich)

## Vokale und N

ߊ a | A–B | eine Senkrechte | l, I
ߋ ee | X–B | geschlossener Kreis, steht auf B | O, ߀
ߌ i | X–B | zwei Schrägen von Xl und Xr treffen sich um M, von dort Senkrechte nach B | Y
ߍ e | X–B | Bl –gerade→ Xm –gerade→ Br. Unten offen | Λ, ߡ
ߎ u | X–B | Xl –gerade→ Bl –bogen→ Br –gerade→ Xr. Oben offen | U
ߏ oo | X–B | Xl –gerade→ Xr –gerade→ Br –gerade→ Bl. Rechteck, **links offen** | ߛ, ]
ߐ o | A–B | geschlossener Ring oben, kurze Senkrechte nach B, an B kurzer Fußstrich nach beiden Seiten | ߉, ߦ
ߑ dagbasinna | – | Form aus den zugelassenen Quellen **nicht gesichert**, bitte nicht nach Vermutung zeichnen ?
ߒ n | A–B | oben links kleiner geschlossener Ring, dessen Strichende unten links als kurzer Stummel herausragt; vom Ring rechts Querstrich nach rechts, dann Senkrechte nach Br | ߟ, ߣ

## Konsonanten

ߓ ba | A–B | Senkrechte **links**, zwei Striche nach **rechts**: an A und um M | F, ߔ
ߔ pa | A–B | Senkrechte **rechts**, zwei Striche nach **links**: an A und um M | ߓ, ߃
ߕ ta | A–B | Senkrechte links A–B, rechts unten geschlossener Bauch M–B | b
ߖ ja | A–B | Al –gerade→ Ar; vom **linken** Ende Schräge nach rechts unten bis B | 7 gespiegelt, ߗ
ߗ cha | A–B | Senkrechte Am→Bm, oben kurze Fahne schräg nach **links** unten; die Fibel setzt einen kurzen Fußstrich darunter, der einzeln wegfallen darf | 1, ߁
ߘ da | X–B | gerader Strich an B, darauf zwei geschlossene Bögen nebeneinander, gemeinsame Mittelsenkrechte | liegendes B, ߛ
ߙ ra | A–B | Senkrechte, Querstrich im oberen Drittel, beidseitig | †, ߚ
ߚ rra | A–B | **zwei** Senkrechte nebeneinander, **ein** gemeinsamer Querstrich im oberen Drittel, ragt beidseitig hinaus | ߙ, #
ߛ sa | X–B | liegendes geschlossenes Rechteck | ߏ, ߝ
ߜ gba | X–B | geschlossenes Dreieck, Spitze unten auf B, gerader Strich oben | ߡ, ▽
ߝ fa | A–B | geschlossenes Rechteck links M–B; seine rechte Seite läuft nach oben weiter und schließt rechts oben einen kleinen Ring A–M, der auf die Oberkante des Rechtecks zurückläuft | ߛ, ߟ
ߞ ka | A–B | lange Senkrechte **rechts** A–B; um M Strich nach links, dort kurze Senkrechte nach oben bis A | ߂, ߤ, Ч
ߟ la | A–B | geschlossener Ring oben links, dessen rechte Seite als Senkrechte nach B läuft; Querstrich um M vom Ring durch die Senkrechte, ragt rechts hinaus | ߒ, ߉
ߠ na woloso | A–B | Querstrich an A, Senkrechte aus der Mitte nach B | T
ߡ ma | X–B | geschlossenes Dreieck, Spitze oben, gerader Strich an B | ߍ, ߜ
ߢ nya | A–B(D) | Querstrich an A nach rechts, Senkrechte rechts von A nach B und unter den Bauch hinaus; links daran um M ein geschlossener Bauch, der **über** B endet | ߥ, q
ߣ na | A–B | links oben kurzer Tick nach unten, Querstrich an A nach rechts, Senkrechte rechts nach B | ߤ (Tick nach oben), ገ
ߤ ha | A–B | links kurze Senkrechte von A nach unten bis X, dort Querstrich nach rechts, dann Senkrechte rechts nach B. Rechts ragt nichts über den Querstrich | ߞ, ߆
ߥ wa | A–B | Querstrich an A nach rechts, Senkrechte rechts nach B; links daran geschlossener Bauch, dessen Boden **auf** B liegt | ߢ, a
ߦ ya | A–B | geschlossener Ring um M, kurze Senkrechte oben und unten daran, innen leer | Φ (Strich innen), ߐ
ߧ nya woloso | A–B | wie ߦ, das obere Strichende trägt einen kurzen Querstrich an A | ߦ

## Kombinierende Zeichen

Über dem Buchstaben, alle auf einer Höhe in der Zeile, kräftig. Nur ߲ sitzt darunter.
߫ kurz hoch | gerader waagerechter Strich | Makron
߬ kurz tief | Tilde, links tief, rechts hoch auslaufend | ˜
߭ kurz steigend | ein Punkt | ˙
߮ lang fallend | Winkel, Spitze oben | ^
߯ lang hoch | kleiner Winkel, Spitze **rechts**, links offen | >
߰ lang tief | Welle wie Tilde, größer, mit senkrechten Enden: links nach oben, rechts nach unten | ߬
߱ lang steigend | kleiner Winkel, Spitze **links**, rechts offen | < ?
߲ Nasal | ein Punkt **unter** dem Buchstaben, unter B | Punkt unten
߳ | zwei Punkte nebeneinander über dem Buchstaben | ¨

## Zeichen

ߴ hoher Ton | X–M | Apostroph in 9-Form: Punkt oben, Schweif nach unten links | ’
ߵ tiefer Ton | X–M | umgekehrter Apostroph in 6-Form: Punkt unten, Schweif nach oben rechts | ‘
߷ | X–B | drei gleiche Ringe, die sich im Dreieck berühren (drei Herdsteine); in jedem darf ein Punkt sitzen. Ältere Hand: ein Kreis mit drei Punkten | ⚜, ∴
߸ Komma | M–B | kurzer waagerechter Strich auf B, ein Punkt mittig darüber. Verbindet nicht | ∸
߹ Ausruf | A–B | Senkrechte oder leicht schräger Strich, darunter mit Abstand ein Punkt | ! ?
ߺ | B | waagerechter Strich genau auf B in Strichstärke der Verbindung, reicht von Rand zu Rand und verbindet beidseitig | _

---

# 3. Tifinagh (IRCAM)

Von links nach rechts, nicht verbunden, eine Höhe A–B, geometrisch gezeichnet.

ⴰ ya | um M | **kleiner** geschlossener Kreis, etwa halbe Höhe, in der Handschrift tief gesetzt | ⵔ (volle Höhe)
ⴱ yab | A–B | voller Kreis, waagerechter Strich innen von Rand zu Rand | ⵀ, θ
ⴳ yag | A–B | Querstrich Al→Ar, von beiden Enden Schrägen, die sich um M kreuzen und nach Br und Bl laufen. Oben geschlossenes Dreieck, unten offen | X, ⴽ
ⴷ yad | A–B | Bl –gerade→ Am –gerade→ Br | Λ
ⴹ yadd | A–B | Senkrechte links, drei Striche nach rechts an A, M, B; der mittlere kürzer | E, ⵟ
ⴻ yey | A–B | kleiner Kreis, darunter waagerechter Strich um M, darunter kleiner Kreis | ÷, ⵓ
ⴼ yaf | A–B | zwei Senkrechte, Querstrich um M verbindet sie; an A und B gehen von jeder Senkrechten kurze Striche nach **außen** | H, ⵊ
ⴽ yak | A–B | Senkrechte links A–B, Querstrich an A nach Ar, von Ar Schräge nach Bl (geschlossenes Dreieck); aus der Mitte der Schräge Bein nach Br | ⵇ, K
ⵀ yah | A–B | voller Kreis, senkrechter Strich innen von Rand zu Rand | ⴱ, Φ
ⵃ yahh | A–B | lange Schräge Ar→Bl, aus ihrer Mitte Schräge nach Br | λ gespiegelt, ⴷ
ⵄ yaɛ | A–B | Senkrechte Am→Mm, dort Querstrich l–r, von beiden Enden Senkrechte nach B | ⵖ (umgedreht)
ⵅ yax | A–B | X, dazu Senkrechte von Am nur bis zur Kreuzung um M | X, ⵣ
ⵇ yaq | A–B | Dreieck wie bei ⴽ (Senkrechte links, Querstrich oben, Schräge Ar→Bl), an B Querstrich von Bl nach rechts. Kein Bein | ⴽ, Z
ⵉ yi | A–B | Zickzack: Ar→l→Mr→l→Br, vier Schrägen, beide Enden rechts, offen | Σ, ⵢ
ⵊ yaj | A–B | Senkrechte, an A und B je ein Querstrich über die ganze Breite | I
ⵍ yal | A–B | zwei Senkrechte l und r, verbunden durch eine Schräge von links unten nach rechts oben; ihre Enden sitzen an den Senkrechten, nicht ganz in den Ecken | И, N (falsche Richtung)
ⵎ yam | A–B | Querstrich A, Senkrechte links, Querstrich B. Eckig, **rechts offen** | [, ⵛ
ⵏ yan | A–B | eine Senkrechte | l, ⵍ
ⵓ yu | A–B | zwei kleine geschlossene Kreise übereinander, mit kleinem Abstand | ⴻ, 8
ⵔ yar | A–B | voller geschlossener Kreis | ⴰ, O
ⵕ yarr | A–B | voller Kreis, kurze Schräge unten rechts: beginnt innen, kreuzt den Rand, endet außen | Q, ⵚ
ⵖ yagh | A–B | links und rechts kurze Senkrechte von A bis M, dort durch Querstrich verbunden, aus der Mitte Senkrechte nach B | ⵄ, Y
ⵙ yas | A–B | voller Kreis, Punkt in der Mitte | ⵔ
ⵚ yass | A–B | voller Kreis, kurze Schräge **oben rechts**: beginnt innen, kreuzt den Rand, endet außen | ⵕ
ⵛ yac | A–B | runder, rechts offener Bogen, beide Enden rollen sich nach innen zu je einem kleinen Kreis | C, ⵎ
ⵜ yat | A–B | Senkrechte und Waagerechte kreuzen sich um M, gleich lang | +
ⵟ yatt | A–B | wie ⴹ, der mittlere Strich hat rechts eine kurze Senkrechte quer darüber (kleines Kreuz) | ⴹ
ⵡ yaw | A–B | Al→Bl→Br→Ar, eckiger Boden, oben offen | U, ⵎ
ⵢ yay | A–B | Blitz: Ar→Xl, kurz zurück nach rechts um M, dann Schräge nach Bl | S, ⵉ
ⵣ yaz | A–B | Senkrechte A–B; oben kreuzt eine nach **oben** offene Schale, unten eine nach **unten** offene, beide berühren den Stamm mit dem Scheitel | ⵥ, ж
ⵥ yazz | A–B | wie ⵣ, zusätzlich kurzer Querstrich durch den Stamm um M | ⵣ
ⵯ | hochgestellt | kleines ⵡ, etwa halbe Größe, oben an A, steht rechts nach ⴳ oder ⴽ | ⵡ
