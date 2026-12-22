#!/usr/bin/env python3
# Author: Moritz
# Setzt Textzeilen mit HarfBuzz aus einer fertigen Schriftdatei von Moritz Groove und zeichnet sie als SVG/PNG.
#   satzprobe.py <Schriftdatei im Projekt> <Ziel ohne Endung> [Zeilen-Datei]
import os, sys
W = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path[:0] = [os.path.join(W, "scripts"), os.path.join(W, "sources")]
import uharfbuzz as hb
import blatt
ZEILEN = """Hamburgefonstiv Größe Äpfel 0123456789 €
Tiếng Việt: Đường phố rất đẹp, ở ữ ợ ặ ẫ
Съешь же ещё этих мягких французских булок, да выпей чаю
Љубав, Њујорк, Ђак, ћевапи · Україна їжак ґанок · Қазақ Әліппе
Ξεσκεπάζω την ψυχοφθόρα βδελυγμία · ἀρχὴ ἥμισυ παντός
שָׁלוֹם עולם, איך קוראים לך? עברית
مرحبا بالعالم، كيف حالك؟ اللغة العربية الجميلة لا إله ١٢٣
سلام دنیا، گفتگو و پژوهش چگونه ۴۵۶
สวัสดีชาวโลก ภาษาไทย ที่นี่ น้ำ ผู้ใหญ่ ๑๒๓
اردو زبان، پښتو ژبه، کوردستان ژیان ئێمە، سنڌي ٻولي، ئۇيغۇر
ܫܠܡܐ ܣܘܪܝܝܐ ܒܪܫܝܬ ܐܝܬܘܗܝ ܗܘܐ ܡܠܬܐ
საქართველო ყველა ადამიანი იბადება თავისუფალი ᲗᲑᲘᲚᲘᲡᲘ
Հայաստան, Բոլոր մարդիկ ծնվում են ազատ ՀԱՅԵՐԵՆ
ሰላም ኢትዮጵያ፣ አማርኛ ትግርኛ፣ የሰው ልጅ ሁሉ ፲፪፻።
ⴰⵎⴰⵣⵉⵖ ⵜⴰⵎⴰⵣⵉⵖⵜ ⴰⵣⵓⵍ ⲧⲙⲛⲧⲣⲙⲛⲕⲏⲙⲉ
ߒߞߏ ߊߟߎ ߛߐߘߐ߲
𞤀𞤣𞤤𞤢𞤥 𞤆𞤵𞤤𞤢𞤪
Ɓala ɗaki ƙasa · Yorùbá ẹ̀kọ́ · Igbo ụlọ · Kiswahili
नमस्ते दुनिया, हिन्दी भाषा क्या है? प्रेम धर्म कर्म १२३
いろはにほへと ちりぬるを ガギグゲゴ パピプペポ キャット
日本語の漢字と仮名、東京都渋谷区「こんにちは」。
简体中文：我们在学习汉字，天气很好！
繁體中文：臺灣的風景真漂亮，謝謝您。
안녕하세요 세계! 한국어 글꼴을 읽었습니다 뷁
ㄅㄆㄇㄈ ①②③ ⅓ ⅷ Ⅻ ™ ← → ⇒ ∀x∈ℝ ∑ ∫ √ ≠ ≤ ♠♥♦♣ ☀☂☎ ✓✗
∮𝐁·d𝐥 = μ₀𝐼, 𝐸 = 𝑚𝑐², ∇×𝐄 = −∂𝐁/∂𝑡, ℏ, ℒ, ⟨ψ|φ⟩, 𝔸 ⊂ ℂ, a⃗, ⏚ ⎓ ㎏ ㎯
ˈfoʊnɪks ðə ʃɪp ŋ ɹ ʒ ʔ ə ɛ ɔ ʊ ┌─┬─┐ │ ├═╬═┤ ░▒▓█ ⠓⠑⠇⠇⠕"""
def setze(datei, zeilen, ziel, gr=44, breite=1400):
    f = hb.Font(hb.Face(hb.Blob.from_file_path(datei)))
    o, y, fehlt = [], 0, []
    for z in zeilen:
        b = hb.Buffer(); b.add_str(z); b.guess_segment_properties()
        hb.shape(f, b, {})
        y += gr * 1.45; x = 20.0; s = gr / 1000.0
        for i, p in zip(b.glyph_infos, b.glyph_positions):
            if i.codepoint == 0: fehlt.append(z[i.cluster])
            o.append('<path transform="translate(%.2f %.2f) scale(%.4f %.4f)" d="%s"/>' % (x + p.x_offset * s, y - p.y_offset * s, s, -s, f.draw_glyph_with_pen and pfad(f, i.codepoint)))
            x += p.x_advance * s
    H = y + gr * 0.6
    open(ziel + ".svg", "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"><rect width="100%%" height="100%%" fill="#fff"/>%s</svg>' % (breite, H, breite, H, "".join(o)))
    return blatt.png(ziel + ".svg"), fehlt
_c = {}
def pfad(f, gid):
    if gid not in _c:
        from fontTools.pens.svgPathPen import SVGPathPen
        p = SVGPathPen(None, ntos=lambda v: "%g" % round(v, 1)); f.draw_glyph_with_pen(gid, p); _c[gid] = p.getCommands()
    return _c[gid]
if __name__ == "__main__":
    z = open(sys.argv[3], encoding="utf8").read().splitlines() if len(sys.argv) > 3 else ZEILEN.splitlines()
    print(setze(sys.argv[1], z, sys.argv[2]))
