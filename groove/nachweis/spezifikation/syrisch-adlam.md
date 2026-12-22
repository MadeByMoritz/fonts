# Beschreibung: Syrisch (Estrangela) und Adlam

Rolle: Beschreiber. Es wurde keine Schriftdatei (ttf/otf/woff/ufo) geöffnet, geladen oder gerendert, keine Systemschrift benutzt, und es stehen hier keine Koordinaten, Maße oder Pfade. Hilfsbilder lagen nur im Scratchpad, nicht im Projekt.

## Quellen

Alle abgerufen am 22.12.2026.

| Nr. | Quelle | Art | benutzt für |
|---|---|---|---|
| Q1 | https://hmmlschool.org/syriac-usual-estrangela/ | Lehrtext mit Wortbeschreibungen der Buchstaben, Fotos von Handschriften | Syrisch, Hauptquelle |
| Q2 | https://hmmlschool.org/assets/img/school/SyriacUsualEstrangelaHero.jpg, .../CodAmbrA126ra.jpg | Fotos von Pergamenthandschriften | Syrisch, verbundene Formen |
| Q3 | https://commons.wikimedia.org/wiki/File:Estrangela.jpg | Foto Handschrift, 9. Jh. (MS 574) | Syrisch, Endformen |
| Q4 | https://commons.wikimedia.org/wiki/File:Noeldeke_Syrische_Grammatik_1_Aufl_002.png | Scan der Buchstabentafel, Grammatik von 1880 (alter Bleisatz) | Syrisch, Einzelformen |
| Q5 | https://www.unicode.org/L2/L1998/98050-syriac-proposal.pdf | Kodierungsantrag: Text, Buchscans, eine grobe Rasterabbildung der Zeichentafel | Satzzeichen, Vokalzeichen, Sonderbuchstaben |
| Q6 | https://www.unicode.org/Public/UCD/latest/ucd/ArabicShaping.txt, NamesList.txt, UnicodeData.txt; Core Spec Kap. 9.3 | Text | Verbindungsart, Lage, Bedeutung |
| Q7 | https://en.wikipedia.org/wiki/Syriac_alphabet, https://en.wikipedia.org/wiki/Garshuni, https://en.wikipedia.org/wiki/Adlam_script, https://r12a.github.io/scripts/syrc/aii.html | Text | Vokalzeichen, Zeichenbedeutung |
| Q8 | https://unlocked.microsoft.com/wp-content/uploads/2023/04/AdLam_Learn-to-Write-ADLaM_English_SPREAD_MP_030623.pdf | Schreiblehrheft mit Strichfolge und Pfeilen | Adlam: 28 Grundbuchstaben groß/klein und Ziffern, Hauptquelle |
| Q9 | https://www.unicode.org/L2/L2014/14219r-n4628-adlam.pdf | Kodierungsantrag; nur Text und eingescannte Handschriftproben angesehen | Adlam: Zeichen, Satzzeichen, Verbindung |
| Q10 | https://www.unicode.org/L2/L2019/19119r-adlam-font-repl.pdf, https://www.unicode.org/L2/L2024/24205-adlam-chart-update.pdf | Text; eingebettete Fotos von Schülerhandschriften, Plakaten, Bildschirmfotos | Adlam: heutige Formen, Zusatzbuchstaben |
| Q11 | https://www.unicode.org/L2/L2018/18282r-adlam.pdf | Text; ein Rasterbild der Zeichentafel von 2018 | nur Zusatzbuchstaben U+1E91C–21, U+1E93E–43 und U+1E949 (alte Form) |
| Q12 | /home/moritz/moritz-groove-work/cldr/confusables.txt | Unicode-Verwechslungstabelle | Zeichen und Satzzeichen |

**Offenlegung:** Die Rasterbilder in Q5 und Q11 sowie Plakate und Bildschirmfotos in Q10 zeigen gesetzte Schrift, sind also Schriftmuster als Bild, keine Schriftdateien. Q8 zeigt gezeichnete Lehrbuchstaben; zur Ansicht wurden die PDF-Seiten gerastert, dabei wurden die dort eingebetteten lateinischen Schriften der Beschriftung mitgerastert. Übernommen ist nur der Aufbau der Zeichen in Worten. Wer das strenger auslegt, streicht die Zeilen mit dem Vermerk [Q5] oder [Q11]. Bilder auf Commons, die laut Beschreibung mit einer Schrift gesetzt sind (z. B. „Syriac Estrangela *.svg“), wurden nicht benutzt.

Zonen: A Oberlänge, X x-Höhe, M Mitte, B Grundlinie, D Unterlänge; l, m, r = links, Mitte, rechts. „l“ und „r“ gelten immer im Bild, nicht in Leserichtung.

---

# Teil 1: Syrisch, Estrangela

## Gemeinsames

- Schreibrichtung rechts nach links. Alle Verbindungen sitzen **auf der Grundlinie B** als waagerechter Strich.
- Der Körper der meisten Buchstaben liegt zwischen B und X. Bis A gehen nur ܠ, ܛ, ܬ, und etwas niedriger der Arm von ܐ und ܓ.
- **Nur nach rechts verbunden** (kein Strich nach links): ܐ ܕ ܖ ܗ ܘ ܙ ܨ ܪ ܬ ܞ. Sie haben nur zwei Formen: allein und mit Anschluss von rechts.
- **Beidseitig verbunden:** ܒ ܓ ܔ ܚ ܛ ܜ ܝ ܟ ܠ ܡ ܢ ܣ ܤ ܥ ܦ ܧ ܩ ܫ.
- Regel für beidseitige Buchstaben, wenn nichts anderes steht:
  - **allein und Ende:** der Grundstrich läuft links ein Stück frei über den Körper hinaus und endet mit einem kleinen Ansatz nach oben.
  - **Anfang und Mitte:** der Grundstrich läuft links ohne Ansatz in die Verbindung.
  - **Mitte und Ende:** von rechts kommt der Verbindungsstrich auf B in die rechte untere Ecke.
- Regel für Rechtsverbinder: angeschlossene Form = Einzelform + kurzer Strich auf B von rechts in den rechten Fuß.
- **Eigene Endformen** haben nur ܟ ܡ ܢ. ܐ und ܬ haben in Estrangela keine Sonderform; die abweichenden Endformen von ܐ gehören zu Serto und zur ostsyrischen Schrift.

## Buchstaben

Zeichen | Zonen | Züge | leicht zu verwechseln mit

ܐ U+0710 Alaph | B–A niedrig | Hauptstrich: Ar (Kopf, verdickt oder leicht aufgebogen) –schräg, unten flach→ Xl. Linkes Bein: Xl –gerade, kurz→ Bl. Rechtes Bein: ab der Mitte des Hauptstrichs –schräg→ Br, endet mit kleinem Fuß nach rechts. Drei Enden offen, nichts geschlossen. Rechts angeschlossen: Fuß bei Br läuft in den Verbindungsstrich, sonst gleich. | ܬ (hat Ring); hebr. א
ܒ U+0712 Beth | B–X | Xm-l –gerade→ Xr –Ecke→ Br –Ecke→ Bl. Nach links offener Kasten. Oberer Strich **kürzer** als der untere. | ܟ (oben Haken statt Balken), ܢ (kein oberer Balken), ܩ (geschlossen)
ܓ U+0713 Gamal | D–A niedrig | Langer Schrägstrich: Al (Kopf) –gerade, schräg fallend→ Dr (endet unter der Grundlinie, dort Punkt/Verdickung). Zweiter, kürzerer Arm: Bl –leicht steigend, dann im Schrägstrich endend→ Bm-r. Bild: flach liegendes Ypsilon, Gabel nach links offen. Verbindung nach links läuft aus dem kurzen Arm auf B. Verbindung von rechts trifft den Schrägstrich auf B, die Spitze hängt darunter weiter nach rechts unten. | ܥ (endet auf B), ܠ
ܕ U+0715 Dalath | B–X, Punkt D | Xl –gerade, kräftig, kurz→ Xr –Ecke→ Br. Winkel, unten und links offen. **Ein Punkt unter** dem Buchstaben, links vom Fuß bei B/D. | ܪ (Punkt oben), ܖ (kein Punkt)
ܖ U+0716 Dalath-Rish ohne Punkt | B–X | Körper wie ܕ, ohne Punkt. | ܕ ܪ
ܪ U+072A Rish | B–X, Punkt A | Körper wie ܕ. **Ein Punkt über** dem Balken, mittig. Mit Mehrzahlpunkten (U+0308) stehen statt des einen Punkts nur zwei Punkte oben. | ܕ
ܗ U+0717 He | B–X | Oberer Strich Xr –→ Xl. Rechts: Xr –gerade→ Br mit kurzem Fuß nach innen (links). Mitte: Xm –gerade→ Bm, frei. Links: Xl –runder Bogen nach außen→ Bl, dort nach innen gerollt, Ende frei. Unten zwei Öffnungen, ähnlich einem rundlichen m. | ܡ, ܚ; lat. m
ܘ U+0718 Waw | B–X | Br –gerade, kurz→ Xr –Bogen oben→ Xl –Bogen→ Bl, nach innen gerollt, endet frei bei Bm. Ring, unten rechts mit Lücke. Schlichte Druckform darf fast geschlossen sein; Lücke unterscheidet von ܩ. Rechtsanschluss am rechten Fuß. | ܩ (eckig, geschlossen, Schwanz links)
ܙ U+0719 Zain | B–X | Ein kurzer Strich: X (dickerer Kopf, leicht links) –fast senkrecht, leicht nach rechts fallend→ B. Geht nicht unter B. | ܢ Mitte, ܝ
ܚ U+071A Heth | B–X | Zwei Zacken auf einem Grundstrich: Xr –→ Br –kleine Mulde→ Xm –→ Bm –→ Bl. Beide Zacken gleich hoch, etwa wie ܝ oder wenig höher, Mulden rund. | zwei ܝ hintereinander; ܫ
ܛ U+071B Teth | D–A | Langer Schrägstrich: Al (Kopf) –gerade, nach rechts fallend→ quert B in der Mitte → Dm-r –Ecke/enge Kehre→ steigt zu Br –→ Querstrich auf B nach links bis Bl. Unter B rechts entsteht eine **geschlossene** kleine Schlaufe (dreieckig oder rund). Anschluss links am Querstrich, rechts bei Br. | ܠ (keine Schlaufe), ܬ (Ring über B)
ܝ U+071D Yudh | B–M | allein: kleines Komma auf der Grundlinie: Kopf M, kurzer Schwung nach links unten zu B, mit oder ohne kurzen Schwanz links. Anfang/Mitte: ein niedriger Zacken, B bis M, auf dem Grundstrich. Ende: Zacken und links kurzer Grundstrich. | ܢ (höher, bis X)
ܟ U+071F Kaph, Anfang und Mitte | B–X | Ml (Punkt, Haken) –kleiner Bogen oben→ Xm-r –schräg oder rund→ Br –Ecke→ Bl. Oben ein nach unten geöffneter Haken, Körper links offen. | ܒ (gerader Balken), ܦ (Schlaufe höher, zugerollt)
ܟ U+071F Kaph, allein und Ende | D–X | Xl (Punkt) –Mulde nach unten→ Mm-l –steigt→ Xm –enger Bogen oben→ dünner Schwanz, schräg nach rechts unten → Dr. Bild: liegendes S mit langem Schwanz nach rechts. Ende: Verbindungsstrich trifft von rechts auf B den Schwanz ? | ܢ Ende
ܠ U+0720 Lamadh | B–A | Al-m (verdickter Kopf) –lang, steil, nach rechts fallend→ Br –spitze Ecke→ Bl. Der höchste Buchstabe. | ܥ (gleicher Bau, nur bis X)
ܡ U+0721 Mim, Anfang und Mitte | B–X | Xl (kleiner Kopf, leicht hoch) –Balken→ Xr –Ecke→ Br –Ecke→ Bm-r, dort kurzes freies Ende. Zweiter Zug: vom Balken bei Xm –schräg/bogig nach links unten→ Bl, geht in die Verbindung über. Kasten rechts unten mit kleiner Lücke zwischen beiden Zügen. | ܗ, ܩ
ܡ U+0721 Mim, allein und Ende | D–X | Geschlossener Kasten Xm–Xr–Br–Bm. Der obere Balken ragt links über den Kasten hinaus bis Xl (Kopf). Von der linken unteren Kastenecke ein kurzer dünner Schwanz –schräg→ Dl. Kein Strich nach links auf B. | ܩ (kein Schwanz unten, Balken ragt nicht über)
ܢ U+0722 Nun, Anfang und Mitte | B–X | Anfang: Xr –senkrecht, dicker Kopf→ Br –Ecke→ Bl. Mitte: ein senkrechter Zacken B–X auf dem Grundstrich. | ܝ (nur bis M), ܥ (schräg)
ܢ U+0722 Nun, allein | D–B | dicker Kopf links bei Bl/M –langer, dünner, flach nach rechts fallender Strich→ Dr. | Komma, ܟ allein
ܢ U+0722 Nun, Ende | D–M | Verbindungsstrich kommt von rechts auf B, läuft nach links, endet mit kleinem Kopf bei Ml; dort beginnt der dünne Schwanz –schräg, steiler als allein→ Dm. | ܝ Ende
ܣ U+0723 Semkath | B–X | Zwei geschlossene Ringe nebeneinander mit gemeinsamer Mittelwand auf gemeinsamem Grundstrich, liegende 8. **Linker Ring höher** (etwas über X), rechter niedriger. Heute beidseitig verbunden: links kurzer Strich auf B. (Alt: nur nach rechts.) | ܗ (unten offen), ∞
ܤ U+0724 End-Semkath | D–X | wie ܣ, dazu unten in der Mitte ein kurzer Schwanz nach D, leicht nach links. Gleichwertig mit ܣ benutzt. [Q5] ? | ܣ
ܥ U+0725 ʿE | B–X | Xl-m (Kopf) –schräg nach rechts fallend→ Br –spitze Ecke→ Bl. Wie ein kleines ܠ, Winkel eng. | ܠ, ܢ Anfang
ܦ U+0726 Pe | B–X hoch | Br –schräg/rund nach links oben→ X –Schlaufe gegen den Uhrzeigersinn→ rollt nach innen, schließt sich als kleiner Ring über der Grundlinie. Von Br Grundstrich nach Bl. Zwischen Ring und Grundstrich links offen. Ring reicht etwas über X. | ܟ Anfang (Haken offen), ܘ
ܧ U+0727 gedrehtes Pe | B–X hoch | Spiegelbild von ܦ (links/rechts getauscht): Ecke bei Bl, Grundstrich nach Br, Ring oben, Schlaufe rollt andersherum ein. Verbindungen weiter auf B. [Q5] | ܦ, lat. e
ܨ U+0728 Sadhe | D–X | Xr (kleiner keilförmiger Kopf) –kurz waagerecht→ Xm-l –enge Kehre→ schräg nach rechts → Br –Kehre unter der Grundlinie→ dünner Schwanz nach links → Dl. Bild: Z mit runden Ecken, Schwanz unten lang. Rechtsanschluss auf B an der rechten Kehre ? | ܟ allein, Ziffer 3 gespiegelt
ܩ U+0729 Qaph | B–X | Geschlossener eckiger Kasten B–X; der Grundstrich ragt links über den Kasten hinaus bis Bl. | ܡ Ende, ܘ, ܒ
ܫ U+072B Shin | B–X | Kräftiger Grundstrich Bl–Br. Mittig darauf ein kurzer, dicker Keil oder Kelch: oben breit bei X, nach unten schmal zu Bm. Strichfassung: kleine Schale (u oder v) bei X auf kurzem Stiel. | ܚ, umgedrehtes T
ܬ U+072C Taw | B–A | Stamm: Am-l (Kopf) –leicht schräg nach rechts fallend→ X. Am Stammfuß links ein **geschlossener Ring** B–X. Von der Stamm-Ring-Stelle Bogen nach rechts: Xm –→ Xr –gerade→ Br. Rechtsanschluss bei Br. | ܛ (Schlaufe unter B), ܐ
ܔ U+0714 Gamal Garschuni | D–A niedrig | wie ܓ, dazu ein Punkt oder ganz kurzer Strich **in der Gabel** zwischen beiden Armen, nahe beim Zusammenlauf. [Q5] ? | ܓ
ܜ U+071C Teth Garschuni | D–A | wie ܛ, dazu ein Punkt **in der geschlossenen Schlaufe** unter B. [Q5] | ܛ
ܞ U+071E Yudh-He | B–X, Punkte A und D | rechts ein ܝ, auf B nach links direkt in ein ܗ übergehend. Darüber drei Punkte als Dreieck (einer oben, zwei unten), darunter ein Punkt. Nur nach rechts verbunden. [Q5] ? | ܝܗ

Übliche, nicht zwingende Verbindungen: ܠܐ und ܬܐ am Wortende. Zwingend: ܪ mit zwei Punkten oben (statt eigenem Punkt).

## Satzzeichen U+0700–U+070D

Alle Punkte gleich groß, in der Buchvorlage rautenförmig, sonst rund.

܀ U+0700 Absatzende | B–X | vier Punkte als auf der Spitze stehendes Viereck: oben, unten, links, rechts.
܁ U+0701 | X | ein Punkt hoch, bei X.
܂ U+0702 | B | ein Punkt auf der Grundlinie.
܃ U+0703 | X–A | Doppelpunkt senkrecht, hoch gesetzt.
܄ U+0704 | B–D | Doppelpunkt senkrecht, tief gesetzt: oberer Punkt auf B, unterer darunter.
܅ U+0705 | M | zwei Punkte waagerecht nebeneinander.
܆ U+0706 | M | zwei Punkte schräg: links oben, rechts unten.
܇ U+0707 | M | zwei Punkte schräg: rechts oben, links unten.
܈ U+0708 | X–A | zwei Punkte schräg, hoch gesetzt: links oben, rechts unten.
܉ U+0709 | B–D | zwei Punkte schräg, tief gesetzt: links oben, rechts unten. (Der Unicode-Name „skewed right“ gilt als Irrtum.)
܊ U+070A Kürzung | B–X | waagerechter Balken bei X, darauf zwei kurze Zacken/Striche nach oben; darunter mittig zwei Punkte senkrecht übereinander. ?
܋ U+070B Obelus | M–X | waagerechter Strich, **ein** Punkt mittig darunter (kein Punkt darüber). | ÷ (zwei Punkte)
܌ U+070C Metobelus | B–A | dünner Pfeil, schräg von links oben nach rechts unten, Pfeilspitze unten rechts.
܍ U+070D Asteriskus | B–X | Pluskreuz, in jedem der vier Winkel ein Punkt. | ※, U+074A
U+070F Abkürzungszeichen | über A | unsichtbares Steuerzeichen. Wirkung: waagerechter Strich über der Buchstabengruppe mit je einem Punkt am Anfang, in der Mitte und am Ende.

## Punkte und Vokalzeichen U+0730–U+074A

Alle mittig zum Buchstaben, klein, außer wenn anders genannt. „oben“ = über dem Buchstaben, „unten“ = unter der Grundlinie.

ܰ U+0730 Pthaha oben | oben | kurzer Schrägstrich von links unten nach rechts oben; links an seiner oberen Hälfte ein kleines geschlossenes Dreieck. Bild: kleines schräg liegendes A.
ܱ U+0731 Pthaha unten | unten | dasselbe um eine halbe Drehung gedreht: Schrägstrich /, Dreieck rechts an der unteren Hälfte.
ܲ U+0732 Pthaha gepunktet | oben und unten | ein Punkt oben und ein Punkt unten.
ܳ U+0733 Zqapha oben | oben | kleiner geschlossener Ring, vom rechten Rand ein kurzer Schwanz nach links unten, wie eine winzige 9.
ܴ U+0734 Zqapha unten | unten | dasselbe um eine halbe Drehung gedreht, wie eine winzige 6.
ܵ U+0735 Zqapha gepunktet | oben | zwei Punkte schräg: links tiefer, rechts höher.
ܶ U+0736 Rbasa oben | oben | kleines rundliches Epsilon, eine Vierteldrehung gelegt: zwei kleine Bögen, nach unten offen, rechter Schenkel länger. ?
ܷ U+0737 Rbasa unten | unten | dasselbe um eine halbe Drehung gedreht, Öffnungen nach oben. ?
ܸ U+0738 Zlama waagerecht | unten | zwei Punkte waagerecht nebeneinander.
ܹ U+0739 Zlama schräg | unten | zwei Punkte schräg: links tiefer, rechts höher.
ܺ U+073A Hbasa oben | oben | zwei kurze waagerechte Striche übereinander, in der Mitte durch einen sehr kurzen Steg verbunden (liegendes H).
ܻ U+073B Hbasa unten | unten | gleiche Form wie U+073A.
ܼ U+073C Hbasa-Esasa gepunktet | unten | ein Punkt.
ܽ U+073D Esasa oben | oben | kleines umgekehrtes Ypsilon (Gabel nach unten offen, schräg), in der Gabel ein winziger Ring oder Punkt. ?
ܾ U+073E Esasa unten | unten | dasselbe um eine halbe Drehung gedreht: Gabel nach oben offen, Ring in der Gabel. ?
ܿ U+073F Rwaha | oben | ein Punkt.
݀ U+0740 weiblicher Punkt | oben **links** neben dem Buchstaben | ein Punkt, auf Höhe der Oberkante, nicht mittig.
݁ U+0741 Quschaja | oben | ein Punkt, kleiner als U+073F.
݂ U+0742 Rukkacha | unten | ein Punkt, kleiner als U+073C. Bei ܕ etwas rechts vom Buchstabenpunkt.
݃ U+0743 | oben | zwei Punkte senkrecht übereinander.
݄ U+0744 | unten | zwei Punkte senkrecht übereinander.
݅ U+0745 | oben | drei Punkte als Dreieck, Spitze oben (einer oben, zwei unten).
݆ U+0746 | unten | drei Punkte als Dreieck, Spitze unten (zwei oben, einer unten).
݇ U+0747 | oben | kurzer Schrägstrich, links unten nach rechts oben (wie Akut).
݈ U+0748 | unten | kurzer Schrägstrich, links oben nach rechts unten. ?
݉ U+0749 Musik | oben | Schrägstrich von links oben nach rechts unten, von mehreren kurzen parallelen Querstrichen gekreuzt (Gräte/Leiter).
݊ U+074A Barrech | oben | kleines Pluskreuz mit vier Punkten in den Winkeln (kleines ܍).

---

# Teil 2: Adlam

## Gemeinsames

- Schreibrichtung rechts nach links, auch bei den Ziffern.
- Großbuchstaben B–A. Kleinbuchstaben B–X; einzelne haben einen Stamm bis A oder D. Groß und Klein haben oft denselben Bau.
- **Verbindung:** alle Buchstaben verbinden beidseitig, die Verbindung ist freiwillig. Der Strich ist waagerecht und sitzt **auf der Grundlinie B**, rechts und links am Fuß des Buchstabens. Buchstaben, die unten schon einen Grundstrich haben (z. B. 𞤣 𞤤 𞤥 𞤦 𞤪), verlängern ihn; Buchstaben mit senkrechtem Stamm bekommen den Strich am Stammfuß. Bei Buchstaben mit Stamm unter B kreuzt oder berührt der Strich den Stamm auf B. In Mitte und Ende werden kurze Oberstämme (𞤢 𞤣 𞤦 𞤪 𞤳 𞤹) auf X gekürzt, damit die Zeichen darüber Platz haben. Ziffern und Satzzeichen verbinden nicht. Zeichen über den Buchstaben unterbrechen die Verbindung nicht.
- Die Grundform für diese Schrift ist die unverbundene (Titel- und Lehrform).

## Großbuchstaben U+1E900–U+1E91B

𞤀 U+1E900 Alif | B–A | Ar –gerade→ Al (rund) –→ Bl (rund) –→ Bm –Bogen→ Br –→ Mr. Oben auf dem rechten Bogen ein kurzer Querstrich bei M, vom rechten Rand (leicht überstehend) nach innen bis Mm. Lücke rechts zwischen oberem Balken und Querstrich. | lat. G
𞤁 U+1E901 Daali | B–A | Rechter Stamm Ar –gerade→ Br –Ecke→ Bl. Linker Arm Al –gerade→ über M –Bogen nach rechts fallend→ mündet unter M in den rechten Stamm. | 𞤘; lat. Y
𞤂 U+1E902 Laam | B–A | Haken links: kurz unter Al (freies Ende) –Bogen oben→ Am-r –gerade→ B –Ecke→ Bl. Eigener senkrechter Stamm ganz rechts Ar–Br. Beide durch kurzen Schrägstrich verbunden, vom rechten Stamm oberhalb M nach links unten zum mittleren Stamm. | 𞤤 (ohne rechten Stamm)
𞤃 U+1E903 Miim | B–A | Ar (Ende kurz nach unten) –Bogen oben→ Al –→ schräg durch Mm –→ rechter unterer Bogen –Ecke→ gerader Grundstrich → Bl. S mit gerader Fußlinie. | 𞤥 (nur kleiner); lat. S
𞤄 U+1E904 Ba | B–A | Linker Stamm Al–Bl. Mittlerer Stamm Am –→ Bm –Ecke→ Br. Schüssel: Am –Bogen→ rechts außen –→ zurück bei M durch den mittleren Stamm –→ endet am linken Stamm. | 𞤗 (gespiegelter Bau)
𞤅 U+1E905 Sinnyiiyhe | B–A | Zwei u nebeneinander: Al –→ B (rund) –→ kurzer Mittelstamm, der nur bis über M reicht –→ B (rund) –→ rechts hoch bis Ar –Ecke→ Balken oben nach links, endet frei über dem Mittelstamm. | 𞤧; lat. W
𞤆 U+1E906 Pe | B–A | Stamm Al –→ Bl –Ecke→ Grundstrich bis Br, etwas überstehend. Oben Al –→ Bogen rechts –→ zurück zum Grundstrich, trifft ihn rechts der Mitte. Fläche geschlossen. | lat. D (kein Überstand), 𞤨 (offen)
𞤇 U+1E907 Bhe | B–A | Ar –gerade→ Al (rund) –→ Mm-l –→ Bein schräg nach links unten → Bl. Kurzer Querstrich bei M zum rechten Stamm. Rechter Stamm beginnt erst über M und geht bis Br; über ihm ist Luft zum oberen Balken. | kyrill. Я
𞤈 U+1E908 Ra | B–A | Stamm Al –→ Bl –Ecke→ Br. Rechts Ar –gerade, dann Bogen nach links→ mündet bei M in den Stamm. | 𞤁 gespiegelt
𞤉 U+1E909 E | knapp D–A | Stamm links A –→ etwas unter B. Bogen oben Al → Ar-m → fällt schräg nach links unten; vom Stammfuß kurzer Anstrich hinauf zu dieser Schräge. Unten rechts ein geschlossener Ring B–M, in den die Schräge übergeht. | ß, &
𞤊 U+1E90A Fa | D–A | Stamm links Al–Bl, oben Ecke mit Balken nach rechts bis Ar. Vom Stamm über M –Bogen→ rechtes Bein –gerade→ Dr. Rechtes Bein tiefer als das linke. | lat. h, kyrill. ђ
𞤋 U+1E90B I | B–A | Al –→ B rund –→ Ar. Reines U. Seit 2024 empfohlene Lesehilfe: zusätzlich ein innerer Schrägstrich (Lage in den Quellen nicht gezeigt ?); ohne ihn weiter richtig. | lat. U
𞤌 U+1E90C O | D–A | Ar (Ende kurz abwärts) –Bogen oben→ links –→ Bm-l –→ Grundstrich gerade bis Br. Unten links kleiner Sporn vom Knick schräg nach links unter B. | lat. C
𞤍 U+1E90D Dha | B–A | Linker Stamm Al–Bl. Rechter Stamm Ar–Br, oben mit kurzem Balken nach links, der vor dem linken Stamm frei endet. Dazwischen in der unteren Hälfte ein geschlossenes Oval (Bogen bei M und Bogen bei B), das beide Stämme berührt. | 𞤯
𞤎 U+1E90E Yhe | B–A | Körper: unter A rechts –→ links rund –→ Bl –→ Grundstrich → Br (C mit gerader Fußlinie, Oberkante unter A). Darauf kurzer Schrägstrich von Am nach rechts unten bis zum rechten oberen Ende des Körpers. | 𞤰
𞤏 U+1E90F Waw | B–A | Linker Stamm Bl –→ Al (runde Ecke) –Balken→ über Ar hinaus. Rechter Stamm vom Balken → Br mit kurzem Fuß nach rechts. Kurzer Querstrich bei M vom linken Stamm nach innen, endet frei. | 𞤜 (Querstrich rechts), lat. A
𞤐 U+1E910 Nun | B–A | Kurz unter Al (Haken) –Bogen oben→ Ar-m –→ schräg nach links unten → Bogen links –→ Grundstrich bis Bm. Rechts daneben ein freier kurzer Stamm M–B mit kleinem Fuß nach rechts. | 𞤲; Ziffer 2
𞤑 U+1E911 Kaf | B–A | Balken Al –→ Ar –Ecke→ Stamm → Br. Querstrich bei M vom Stamm nach links, endet frei bei l. Mittelstamm von über M, kreuzt den Querstrich –→ B –Ecke→ Bl. | 𞤳
𞤒 U+1E912 Ya | B–A | Al –→ Bogen rechts oben –→ Mm. Neuer Ansatz Ml –→ nach rechts, Bogen rechts unten –→ Grundstrich gerade → Bl. | Ziffer 3
𞤓 U+1E913 U | B–A | Breites, unten rundes Gefäß: Al –→ B rund –→ Ar. Oben vom linken Rand Bogen nach rechts, biegt ab und läuft als Schrägstrich nach links unten ins Innere, endet frei bei M. Der Bogen berührt oben den rechten Stamm. | 𞤵; Ø
𞤔 U+1E914 Jiim | D–A | Linker Stamm A –→ knapp unter B, frei. Bogen oben → Mittelstamm, endet frei bei M. Zweiter, etwas niedrigerer Bogen → rechter Stamm → Br –Ecke→ Grundstrich nach links, endet frei vor dem linken Stamm. | 𞤚
𞤕 U+1E915 Chi | B–A | Balken Al –→ Ar –Ecke→ Stamm → Br. Schrägstrich von links über M –leicht fallend→ trifft Stamm bei M. Darunter links: Bogen vom Schrägstrich –→ Bl –→ Bm, endet frei vor dem Stamm. | 𞤑, 𞤐
𞤖 U+1E916 Ha | B–A | Dachstrich bei A nach links bis Al, rechts mit kleinem Anstieg. Vom rechten Ende großer Bogen nach außen –→ B –→ Grundstrich gerade → Bl. | gespiegeltes C; 𞤸
𞤗 U+1E917 Qaaf | B–A | Rechter Stamm Ar –→ Br –Ecke→ Grundstrich → Bl. Links oben geschlossene Schlaufe A–M; ihr rechter Rand läuft als kurzer Schwanz bis unter M; ihr unterer Rand läuft bei M als Querstrich zum Stamm. | 𞤄, 𞤹
𞤘 U+1E918 Ga | B–A | Linker Arm Al –→ über M –Bogen→ Mm –→ Bogen rechts unten –→ Grundstrich → Bl. Oben rechts kleiner Haken: Am –→ Bogen rechts –→ zurück zur Mitte bei M. | 𞤁, 𞤒
𞤙 U+1E919 Nya | D–A | Ar (Ende kurz abwärts) –Bogen oben→ Al –→ schräg nach rechts durch M –→ rechtes Bein –gerade→ Dr. Links unten: Bogen von Mm-l –→ Bl –→ Bm, endet frei vor dem Bein. | 𞤐
𞤚 U+1E91A Tu | D–A | Linker Stamm knapp D –→ A, Bogen → Mitte. Mittelstamm Am –→ Bm –Ecke→ Br. Zweiter Bogen von der Mitte → rechter Stamm, endet frei unter M, über dem Grundstrich. | 𞤔
𞤛 U+1E91B Nha | knapp D–A | Kurz unter Al (Haken) –→ Balken oben –→ Bogen rechts –→ zurück bei M durch die Mitte –→ Bogen links unten –→ endet knapp unter B mit kleinem Haken nach innen. Mittelstamm A –→ B –Ecke→ Br. | 𞤄

## Kleinbuchstaben U+1E922–U+1E93D

𞤢 U+1E922 alif | B–A | Al –→ B rund –→ Bogen rechts –→ X; oben darauf kurzer Querstrich vom rechten Rand nach innen. Linker Stamm höher als rechts. | 𞤀 (dort oben Balken)
𞤣 U+1E923 daali | B–X | wie 𞤁, beide Arme bis X. | 𞤁
𞤤 U+1E924 laam | B–X | Xl (freies Ende bei M) –Bogen oben→ Xr –gerade→ Br –Ecke→ Bl. | 𞤂, 𞤸
𞤥 U+1E925 miim | B–X | wie 𞤃. | 𞤃
𞤦 U+1E926 ba | B–A | Stamm Al –→ Bl –Ecke→ Br. Über dem Grundstrich eine Spirale: vom Stamm unter M –Bogen unten→ rechts –→ X –→ nach links bis Mitte –→ kurzes Stück abwärts, endet frei innen. | 𞤹 (gespiegelter Bau)
𞤧 U+1E927 sinnyiiyhe | B–A | runde w-Form; linker Stamm bis A, Mitte und rechts nur bis X. Oben offen, kein Balken. | 𞤅
𞤨 U+1E928 pe | B–X | Stamm Xl –→ Bl –Ecke→ Br. Oben Xl –→ Bogen rechts –→ knickt unten nach links, endet frei **über** dem Grundstrich. | 𞤆 (geschlossen)
𞤩 U+1E929 bhe | B–knapp A | Ar –schräg gerade→ Ml –enger Bogen→ kurzer Strich unter M nach rechts zum Stamm. Rechter Stamm M/X –→ Br –Ecke→ Bl. | Ziffer 5, 𞤇
𞤪 U+1E92A ra | B–A | wie 𞤈; linker Stamm bis A, rechter Arm bis X. | 𞤈
𞤫 U+1E92B e | knapp D–X | wie 𞤉. | 𞤉
𞤬 U+1E92C fa | D–X | Stamm links Xl –→ knapp Dl, oben Balken nach rechts bis Xr. Vom Stamm bei M –Bogen→ rechts –→ Br –→ rollt nach links bis Bm, endet frei vor dem Stamm. | 𞤊, Ziffer 5
𞤭 U+1E92D i | B–X | wie 𞤋. | 𞤋
𞤮 U+1E92E o | knapp D–X | Rechter Stamm Xr –→ knapp Dr. Bogen oben Xr –→ Xl –→ Bl –→ Grundstrich kurz nach rechts, endet frei **vor** dem Stamm. | lat. a, q
𞤯 U+1E92F dha | B–A | Linker Stamm Xl–Bl, rechter Stamm Ar–Br. Dazwischen geschlossenes Oval X–B, berührt beide. | lat. d, 𞤍
𞤰 U+1E930 yhe | B–X | Balken bei X von rechts (dort kleiner Anstieg) nach links. Darunter vom Balken links der Mitte –Bogen links→ Bl –→ Grundstrich → Br. | arab. ح-Form, 𞤎
𞤱 U+1E931 waw | D–X | Linker Stamm knapp Dl –→ X, Bogen → rechter Stamm. Rechter Stamm X –→ Br mit kurzem Fuß nach rechts. Kurzer Querstrich bei M vom linken Stamm nach innen, frei. | 𞤾, 𞤏
𞤲 U+1E932 nun | B–X | Xl –→ Bogen rechts oben –→ schräg nach links –→ Bogen links unten –→ Br. Runde Z-Form. | 𞤥 gespiegelt; Ziffer 2
𞤳 U+1E933 kaf | B–X | Balken Xl –→ Xr –Ecke→ Stamm → Br. Mittelstamm von über M –→ B –Ecke→ Bl. Kurzer Querstrich bei M nur zwischen Mittelstamm und Stamm, nicht darüber hinaus. | 𞤑
𞤴 U+1E934 ya | B–X | wie 𞤒. | 𞤒
𞤵 U+1E935 u | B–X | wie 𞤓; innerer Schrägstrich kürzer, rechter Stamm ragt etwas über X. | 𞤓
𞤶 U+1E936 jiim | D–X | m-Form: linker Stamm knapp D, Mittelstamm und rechter Stamm bis B; zweiter Bogen etwas niedriger. | lat. m, 𞤔
𞤷 U+1E937 chi | knapp D–X | Schleife: Xl –→ schräg/bogig nach rechts –→ Bogen rechts –→ Dr. Zweiter Zug über Xr –schräg nach links unten, kreuzt den ersten knapp unter X→ Bogen links –→ B –→ endet frei rechts der Mitte. | gespiegeltes Alpha; Ziffer 8
𞤸 U+1E938 ha | B–knapp A | Links oben kurzer senkrechter Anstrich bis über X, dann bei X nach rechts –großer Bogen rechts→ B –→ Bl. | 𞤖, 𞤤
𞤹 U+1E939 qaaf | B–A | Rechter Stamm Ar–Br, frei stehend, ohne Grundstrich. Links geschlossene Schlaufe M–X; ihr rechter Rand läuft als Stamm → B –Ecke→ Bl; ihr unterer Rand läuft bei M als Querstrich zum rechten Stamm. | 𞤦, 𞤗
𞤺 U+1E93A ga | B–A | wie 𞤘; linker Arm bis A, Haken rechts bis X. | 𞤘
𞤻 U+1E93B nya | D–X | wie 𞤙. | 𞤙
𞤼 U+1E93C tu | D–X | Linker Stamm knapp Dl –→ X, Bogen → Mitte, dort Ende über M. Daneben: Xr –schräg nach links unten→ Mm –Bogen→ B –→ Br; rechts oben ein kurzer Stamm, vom Ansatz der Schräge bis M, frei. | 𞤶, 𞤚
𞤽 U+1E93D nha | knapp D–X | wie 𞤛. | 𞤛

## Zusatzbuchstaben U+1E91C–U+1E921 und U+1E93E–U+1E943

Nur für Lehnwörter. Sie wurden 2019 und 2024 stark umgestaltet, die Quellen zeigen die neuen Formen nicht deutlich. „alt“ = Form der Tafel von 2018 [Q11], „neu“ = nur nach Worten in Q10. Alle außer 𞥃 mit ?.

𞤜 U+1E91C Va | B–A | wie 𞤏, aber der kurze Querstrich bei M sitzt am **rechten** Stamm und endet frei nach links. ? | 𞤏
𞤾 U+1E93E va | B–X | alt: wie 𞤜 klein. neu: 𞤱 als Ganzes gespiegelt (Stamm mit Querstrich und Unterlänge rechts, Stamm mit Fuß links). ? | 𞤱
𞤝 U+1E91D Kha | B–A | alt: Stamm Al –→ Bl –Ecke→ Br; oben Bogen nach rechts, der spiralig nach innen läuft und frei endet, ohne den Grundstrich zu berühren. neu: an 𞤑 angelehnt, Einzelheiten unbekannt. ? | 𞤆, 𞤦
𞤿 U+1E93F kha | B–X | alt: wie 𞤝 klein. neu: an 𞤳 angelehnt. ? | 𞤨
𞤞 U+1E91E Gbe | B–A | alt: wie 𞤘, aber statt des offenen linken Arms eine schmale Schlaufe links oben; rechter Arm Ar läuft zu M; unten Bogen rechts und Grundstrich → Bl. neu: an 𞤇 angelehnt. ? | 𞤘
𞥀 U+1E940 gbe | B–X | alt: wie 𞤞 klein. neu: an 𞤩 angelehnt. ? | 𞤺
𞤟 U+1E91F Zal | B–A | alt: rechter Stamm Ar–Br, oben mit Haken nach links; linker Arm Al –→ M –→ schräg nach rechts zum Stamm bei B; Grundstrich → Bl. neu: Züge umgestellt, Einzelheiten unbekannt. ? | 𞤁
𞥁 U+1E941 zal | D–X | alt: wie 𞤟 klein, rechter Stamm bis D. ? | 𞤣
𞤠 U+1E920 Kpo | B–A | alt: wie 𞤆, im Innern ein zusätzlicher kurzer Bogenhaken, oben mitte –→ nach links unten. neu: gleiche Idee, rechte Seite bis zur Grundlinie heruntergezogen. ? | 𞤆
𞥂 U+1E942 kpo | B–X | alt: wie 𞤠 klein. ? | 𞤨
𞤡 U+1E921 Sha | B–A | alt: wie 𞤈, zusätzlich in der Gabel ein dritter kurzer Strich von A bis M, also drei Zinken über dem Grundstrich. neu: gleicher Bau, nur schlichter. ? | 𞤈, hebr. ש
𞥃 U+1E943 sha | B–A | neu: wie 𞤧, zusätzlich ein waagerechter Balken darüber. alt: wie 𞤡 klein. | 𞤧

## Zeichen U+1E944–U+1E94A

Alle oben mittig über dem Buchstaben, über Großbuchstaben höher gesetzt.

𞥄 U+1E944 Alif-Länger | oben | kurzer waagerechter Strich, dessen rechtes Ende in ein kleines Häkchen übergeht: kurz nach unten und mit feiner Spitze nach rechts oben. Nur über Alif oder dessen Trägerbuchstaben.
𞥅 U+1E945 Vokal-Länger | oben | winziges C mit gerader, nach rechts verlängerter Fußlinie (kleines 𞤰 ohne Balken).
𞥆 U+1E946 Verdopplung | oben | waagerechter Strich (Makron); über Großbuchstaben breiter.
𞥇 U+1E947 Hamza | oben | kleiner, fast geschlossener Kringel, oben offen; das rechte Ende läuft als Häkchen nach rechts oben hinaus.
𞥈 U+1E948 Konsonantenzeichen | oben | kleines v (Häkchen), rechter Schenkel dünner und länger.
𞥉 U+1E949 verdoppeltes Konsonantenzeichen | oben | wie 𞥈, dazu rechts ein zweiter paralleler Schrägstrich. [Q11]
𞥊 U+1E94A Nukta | oben; bei langem E und O **unter** dem Buchstaben | ein Punkt.
(U+1E94B Nasalzeichen, nicht verlangt: kurzer gerader senkrechter Strich bei A, nicht gebogen, unterbricht die Verbindung nicht.)

## Ziffern U+1E950–U+1E959

Alle B–A, Lauf rechts nach links.

𞥐 U+1E950 Null | Kurz über M links (freies Ende) –→ Al –Bogen oben→ rechts –→ Bogen unten –→ Bl, freies Ende unter M. Hohes Oval, links mit Lücke. | gespiegeltes C, 𞤤
𞥑 U+1E951 Eins | Stamm Am –leicht nach links geneigt→ Bm mit kleinem Fuß nach rechts; oben kurzer Strich nach links. (Handform: nur senkrechter Strich.) | lat. l, Ziffer 1
𞥒 U+1E952 Zwei | kurzer Schrägstrich Am –→ links oberhalb M. Von seiner Mitte Bogen nach rechts –→ Stamm gerade → Br. | 1
𞥓 U+1E953 Drei | Kleines u oben: Al –→ M ← Ar. Vom u-Boden läuft der Strich nach links –→ Bogen links unten –→ Grundstrich → Br. Rechter Arm und unterer Teil sind ein Zug. | 𞤈
𞥔 U+1E954 Vier | Rechts oberhalb M –schräg nach links unten→ Bogen links –→ Bl –→ Br. Dazu kurzer Stamm Am –→ trifft die Schräge bei M. | 𞥓, 𞤎
𞥕 U+1E955 Fünf | Oben geschlossene Raute, Spitze A, untere Spitze bei M. Von der unteren Spitze links –Bogen→ Bl –→ B –→ rechts hoch, endet frei bei Mr. | &, 𞥗
𞥖 U+1E956 Sechs | Al –→ Ar –→ schräg nach links unten –→ Bogen links –→ B –→ rechts. Aus der Schräge bei M ein gerader Schrägstrich → Br; er schließt unten eine kleine Fläche. | Ziffer 2, &. (Alte Form: k-artig, nicht mehr benutzen.)
𞥗 U+1E957 Sieben | Geschlossener Ring A–M, darunter kreuzen sich die Enden: ein Bein → Bl, eines → Br. Unten offen. | 𞥘 kopfstehend, Ziffer 8
𞥘 U+1E958 Acht | Ring unten M–B geschlossen, darüber gekreuzte, nach oben offene Arme → Al und Ar. | 𞥗 kopfstehend, 𞤷
𞥙 U+1E959 Neun | Geschlossener Ring A–M; vom rechten Rand Strich schräg nach links unten → unter M, dann kleiner Bogen → Bm mit Ende nach rechts. | ?, Ziffer 9

## Satzzeichen

Beide stehen am Satz**anfang** (rechts); am Satzende stehen ! und ؟.

𞥞 U+1E95E Ausrufezeichen am Anfang | D–A | alte Handform [Q9]: Balken bei A, rechts leicht steigend. Von seiner Mitte Stamm → B. Um den Stamm ein Bogen: links Bl –→ X –→ rechts, rechtes Bein gerade bis Dr. Die Form wurde 2019 neu gestaltet; neue Form in den Quellen nicht deutlich gezeigt. ?
𞥟 U+1E95F Fragezeichen am Anfang | D–A | heutige Form (nach unscharfen Plakatfotos): Ecke Ar; von dort kurzer Schrägstrich nach links unten und Stamm nach unten bis M. Vom Stammfuß Bogen nach links –→ Bl –→ Br, von dort Schwanz schräg nach links unten → Dm. ? Alte Handform [Q9]: Haken oben l –→ r, zurück zu X, davon Bogen links unten (offen) und rechtes Bein gerade bis Dr.

---

## Unsicher (Zusammenfassung)

- Syrisch: Anschluss der Endform von ܟ, Rechtsanschluss von ܨ; ܔ (Lage des Punkts), ܞ, ܤ; U+070A; Vokalzeichen U+0736, 0737, 073D, 073E; Neigung von U+0748.
- Adlam: Zusatzbuchstaben U+1E91C–1E921 und U+1E93E–1E942 (neue Formen nur in Worten belegt), innerer Strich bei 𞤋/𞤭, Satzzeichen U+1E95E und U+1E95F.
