#!/usr/bin/env python3
# Author: Moritz
# Leitet Baupläne aus reinen Unicode-Fakten ab (Unihan: Radikal, Strichzahl, Eingabecode, Lautgruppe).
# Regel des Eingabecodes: Kopf = erster + letzter Buchstabe des ersten Teils, Rumpf = erster, ein
# mittlerer und letzter Buchstabe des zweiten. Passt genau ein Teil in Code und Strichzahl, steht der Plan.
#   planrechnen.py <Unihan-Ordner>
import collections, glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planpruefung as pp
D = collections.defaultdict(dict)
for f in glob.glob(os.path.join(sys.argv[1], "Unihan_*.txt")):
    for l in open(f, encoding="utf8"):
        if l[0] == "U":
            c, k, v = l.rstrip("\n").split("\t")
            if k in ("kTotalStrokes", "kRSUnicode", "kCangjie", "kPhonetic", "kUnihanCore2020", "kFourCornerCode"):
                D[chr(int(c[2:], 16))][k] = v
ST = {c: [int(x) for x in d["kTotalStrokes"].split()] for c, d in D.items() if "kTotalStrokes" in d}
CJ = {c: d["kCangjie"].split() for c, d in D.items() if "kCangjie" in d}
PH = {c: set(x.strip("*x") for x in d["kPhonetic"].split()) for c, d in D.items() if "kPhonetic" in d}
# Radikal -> [(Form, Operator, vorn?, Codes, Striche)]
R = {}
def r(nr, form, op, vorn, codes, st):
    R.setdefault(nr, []).append((form, op, vorn, codes.split(), st))
for z in """9 亻 ⿰ 1 O 2|9 人 ⿱ 1 O 2|15 冫 ⿰ 1 IM 2|18 刂 ⿰ 0 LN 2|18 刀 ⿱ 0 SH 2|19 力 ⿰ 0 KS 2|19 力 ⿱ 0 KS 2|14 冖 ⿱ 1 B 2
26 卩 ⿰ 0 SL 2|27 厂 ⿸ 1 MH 2|30 口 ⿰ 1 R 3|30 口 ⿱ 0 R 3|31 囗 ⿴ 1 W 3|32 土 ⿰ 1 G 3|32 土 ⿱ 0 G 3|37 大 ⿱ 1 K 3|37 大 ⿱ 0 K 3
38 女 ⿰ 1 V 3|38 女 ⿱ 0 V 3|39 子 ⿰ 1 ND 3|39 子 ⿱ 0 ND 3|40 宀 ⿱ 1 J 3|41 寸 ⿰ 0 DI 3|41 寸 ⿱ 0 DI 3|44 尸 ⿸ 1 S 3|46 山 ⿰ 1 U 3|46 山 ⿱ 1 U 3|46 山 ⿱ 0 U 3
50 巾 ⿰ 1 LB 3|50 巾 ⿱ 0 LB 3|53 广 ⿸ 1 I 3|54 廴 ⿺ 0 NK 3|57 弓 ⿰ 1 N 3|60 彳 ⿰ 1 HO 3|61 忄 ⿰ 1 P 3|61 心 ⿱ 0 P 4|62 戈 ⿰ 0 I 4|63 户 ⿸ 1 HS IS 4
64 扌 ⿰ 1 Q 3|64 手 ⿱ 0 Q 4|66 攵 ⿰ 0 OK 4|69 斤 ⿰ 0 HML 4|70 方 ⿰ 1 YS 4|72 日 ⿰ 1 A 4|72 日 ⿱ 1 A 4|72 日 ⿱ 0 A 4|74 月 ⿰ 1 B 4|74 月 ⿰ 0 B 4
75 木 ⿰ 1 D 4|75 木 ⿱ 0 D 4|76 欠 ⿰ 0 NO 4|78 歹 ⿰ 1 MN 4|79 殳 ⿰ 0 HNE 4|82 毛 ⿰ 0 HQU 4|85 氵 ⿰ 1 E 3|85 水 ⿱ 0 E 4|86 火 ⿰ 1 F 4|86 灬 ⿱ 0 F 4|86 火 ⿱ 0 F 4
93 牛 ⿰ 1 HQ 4|94 犭 ⿰ 1 KH 3|94 犬 ⿰ 0 IK 4|96 王 ⿰ 1 MG 4|96 玉 ⿱ 0 MGI 5|98 瓦 ⿰ 0 MVNI 4|102 田 ⿰ 1 W 5|102 田 ⿱ 0 W 5|104 疒 ⿸ 1 K 5|108 皿 ⿱ 0 BT 5
109 目 ⿰ 1 BU 5|109 目 ⿱ 0 BU 5|111 矢 ⿰ 1 OK 5|112 石 ⿰ 1 MR 5|112 石 ⿱ 0 MR 5|113 礻 ⿰ 1 IF 4|113 示 ⿱ 0 MMF 5|115 禾 ⿰ 1 HD 5|116 穴 ⿱ 1 JC 5|117 立 ⿰ 1 YT 5
118 ⺮ ⿱ 1 H 6|119 米 ⿰ 1 FD 6|119 米 ⿱ 0 FD 6|120 糹 ⿰ 1 VF 6|120 纟 ⿰ 1 VM 3|120 糸 ⿱ 0 VIF 6|122 罒 ⿱ 1 WL 5|124 羽 ⿱ 0 SMSIM 6|124 羽 ⿰ 0 SMSIM 6|123 羊 ⿰ 1 TQ 6
127 耒 ⿰ 1 QD 6|128 耳 ⿰ 1 SJ 6|128 耳 ⿱ 0 SJ 6|130 ⺼ ⿰ 1 B 4|130 月 ⿱ 0 B 4|137 舟 ⿰ 1 HY 6|140 艹 ⿱ 1 T 3|141 虍 ⿸ 1 YP 6|142 虫 ⿰ 1 LI 6|142 虫 ⿱ 0 LMI LI 6
145 衤 ⿰ 1 L 5|145 衣 ⿱ 0 YHV 6|147 見 ⿰ 0 BUHU 7|147 见 ⿰ 0 BHU 4|148 角 ⿰ 1 NB 7|149 言 ⿰ 1 YR 7|149 言 ⿱ 0 YMMR 7|149 讠 ⿰ 1 IV 2|153 豸 ⿰ 1 BH 7
154 貝 ⿰ 1 BC 7|154 貝 ⿱ 0 BUC 7|154 贝 ⿰ 1 BO 4|154 贝 ⿱ 0 BO 4|156 走 ⿺ 1 GO 7|157 ⻊ ⿰ 1 RM 7|157 足 ⿱ 0 RYO 7|158 身 ⿰ 1 HH 7|159 車 ⿰ 1 JJ 7|159 車 ⿱ 0 JWJ 7
159 车 ⿰ 1 KQ 4|162 辶 ⿺ 0 Y 3|163 阝 ⿰ 0 NL 2|164 酉 ⿰ 1 MW 7|165 釆 ⿰ 1 HD 7|166 里 ⿰ 1 WG 7|167 釒 ⿰ 1 C 8|167 钅 ⿰ 1 XC OV C 5|167 金 ⿱ 0 C 8|169 門 ⿵ 1 AN 8|169 门 ⿵ 1 LS ILS 3
170 阝 ⿰ 1 NL 2|172 隹 ⿰ 0 OG 8|172 隹 ⿱ 0 OG 8|173 ⻗ ⿱ 1 MB 8|177 革 ⿰ 1 TJ 9|178 韋 ⿰ 1 DQ 9|180 音 ⿰ 1 YA 9|181 頁 ⿰ 0 MBUC 9|181 页 ⿰ 0 MBO 6|182 風 ⿺ 1 HNI HI 9|184 飠 ⿰ 1 OI 8
184 饣 ⿰ 1 NV OV 3|184 食 ⿱ 0 OIAV 9|187 馬 ⿰ 1 SF 10|187 馬 ⿱ 0 SQSF 10|187 马 ⿰ 1 NM 3|187 马 ⿱ 0 NVSM 3|188 骨 ⿰ 1 BB 10|190 髟 ⿱ 1 SH 10|194 鬼 ⿺ 1 HI 10|195 魚 ⿰ 1 NF 11|195 鱼 ⿰ 1 NM 8
196 鳥 ⿰ 0 HAYF 11|196 鳥 ⿱ 0 HAYF 11|196 鸟 ⿰ 0 PYM 5|196 鸟 ⿱ 0 PYM 5|199 麥 ⿺ 1 JN 11|203 黑 ⿰ 1 WF 12|211 齒 ⿰ 1 YU 15|211 齿 ⿰ 1 YU 8|29 又 ⿰ 0 E 2|42 小 ⿱ 1 F 3|59 彡 ⿰ 0 HHH 3|20 勹 ⿹ 1 P 2
22 匚 ⿷ 1 S 2|80 毋 ⿱ 0 WJ 4|87 爫 ⿱ 1 B 4|105 癶 ⿱ 1 NO 5|106 白 ⿰ 1 HA 5|125 老 ⿱ 1 JP 6|135 舌 ⿰ 1 HR 6|139 色 ⿰ 0 NAU 6|146 覀 ⿱ 1 MW 6|185 首 ⿰ 1 TU 9|201 黃 ⿰ 1 TC 12""".replace("\n", "|").split("|"):
    t = z.split()
    r(int(t[0]), t[1], t[2], t[3] == "1", " ".join(t[4:-1]), int(t[-1]))

def kopf(k):
    return k if len(k) <= 2 else k[0] + k[-1]
def rumpf(k):
    if len(k) <= 3:
        return {k}
    return {k[0] + k[i] + k[-1] for i in range(1, len(k) - 1)}
nach = collections.defaultdict(list)
X = [c for c in ST if c in CJ and 0x4E00 <= ord(c) <= 0x9FFF or c in "㐱㐬㒸㔾㕯㕻㚇㚔㝵㠯㡀㢆㤅㦰㬎㬜㯱㷉㸚䍃䍜䜌䏍䖝䖵䙴𠂉"]
for c in X:
    for k in CJ.get(c, []):
        nach[k[-1]].append((c, k))
# Zeichen, deren Radikal oben steht statt links (der Code allein unterscheidet das nicht)
OBEN = {"人": "今介仏仑令会合全余企伞舎舍倉傘倉仓佥侖俞念含食金命仝盒龠衾",
        "日": "早旦是星昌昊昂景晨晃晁晏暑最冕曼旻昴昱晶曇暴晟昆易旱旲昇晕暈暮昙旯昜昃晷暹曩旮晔曐晉晋",
        "山": "岸崖嵐崔嵩岩崇岑岔岚岌炭崩崗嶺巌崑嵒岂豈巖巍峯岡崽崴岳嶷岗崗峑崟巒嵌崮崭嶄嵬崒岢岽崠岭崙",
        "田": "界畏異胃累畀畧", "口": "只兄足吊呈員员另号吴呂吕另囂品喿骂罵吳咒噐", "木": "查杳", "立": "音章竟竞童意妾竪", "目": "", "石": "", "大": "", "土": "", "女": ""}
def kandidaten(c):
    d = D[c]
    out = []
    for rs in d.get("kRSUnicode", "").split():
        nr = int(rs.split(".")[0].strip("'"))
        for form, op, vorn, codes, s in R.get(nr, []):
            for k in CJ.get(c, []):
                for (x, kx) in nach[k[-1]] if vorn or op == "⿺" else X2:
                    if x == c or x == form:
                        continue
                    diff = min(abs(t - s - u) for t in ST[c] for u in ST[x])
                    if diff > (1 if s in (3, 8, 7) or form in "艹辶飠阝" else 0):
                        continue
                    if op == "⿺" and form in "辶廴":
                        ok = any(k in {a + b for b in ({kx} if len(kx) <= 3 else {kopf(kx)} | rumpf(kx))} for a in codes)
                    elif vorn:
                        ok = any(k[:len(a)] == a and k[len(a):] in rumpf(kx) for a in codes)
                    else:
                        ok = any(k == kopf(kx) + b for a in codes for b in rumpf(a) | {a})
                    if ok:
                        w = (4 if PH.get(c, set()) & PH.get(x, {0}) else 0) - 2 * diff + (1 if x in pp.F["radikal"] else 0) + (1 if "kUnihanCore2020" in D[x] else 0)
                        if form in ("亻", "日", "山", "人", "田", "口", "木", "立") and vorn:
                            o = OBEN.get("人" if form == "亻" else form, "")
                            if (op == "⿱") != (c in o):
                                if form in "亻人" or R.get(nr) and form != "日" and op == "⿱":
                                    continue
                                op2 = "⿱" if c in o else "⿰"
                            else:
                                op2 = op
                        else:
                            op2 = op
                        if diff and not (PH.get(c, set()) & PH.get(x, {0})):
                            w -= 4
                        plan = op2 + (form + x if vorn or op == "⿺" else x + form)
                        out.append((w, plan))
    return sorted(set(out), reverse=True)
X2 = [(c, k) for c in X for k in CJ.get(c, [])]
idx = collections.defaultdict(list)
for c, k in X2:
    idx[kopf(k)].append((c, k))
class _X2:                             # Kopf-Suche über Index statt über alle Zeichen
    pass
def main():
    global X2
    H = os.path.join(pp.W, "sources", "groove", "han")
    alle = list(pp.F["umfang"])
    erg, mehr, nichts = {}, {}, []
    def rechne(c):
        global X2
        ks = CJ.get(c, [])
        X2 = [q for k in ks for i in (1, 2) for q in idx.get(k[:i], [])]
        return kandidaten(c)
    fertig, warte = set(), list(alle)
    while warte:
        c = warte.pop()
        if c in fertig:
            continue
        fertig.add(c)
        q = rechne(c)
        if not q:
            nichts.append(c)
        else:
            if q[0][0] < 0 or len(q) > 1 and q[0][0] - q[1][0] < 1:
                mehr[c] = [p for w, p in q[:4]]
            erg[c] = q[0]
            if c not in pp.GANZ:
                for x in q[0][1][1:]:
                    if x in D and x not in fertig:
                        warte.append(x)
    json.dump(dict(erg=erg, mehr=mehr, nichts=nichts), open(os.path.join(pp.W, "build", "rechnung.json"), "w"), ensure_ascii=False)
    u = set(alle)
    print("im Umfang: berechnet %d, mehrdeutig %d, ohne Ergebnis %d" % (len([c for c in erg if c in u]), len([c for c in mehr if c in u]), len([c for c in nichts if c in u])))
    gut = {z[0]: z.strip()[1:] for z in open(H + "/plan_00_gut.txt", encoding="utf8")}
    ver = [c for c in gut if c in erg and gut[c] and c not in mehr]
    print("Vergleich:", len([c for c in ver if gut[c] == erg[c][1]]), "von", len(ver))
    print(" ".join("%s:%s/%s" % (c, gut[c], erg[c][1]) for c in ver if gut[c] != erg[c][1]))
    sicher = {c: erg[c][1] for c in erg if c not in mehr and c not in pp.GANZ}
    with open(H + "/plan_10_gerechnet.txt", "w", encoding="utf8") as f:
        f.write("".join(c + p + "\n" for c, p in sorted(sicher.items())))
    print("sicher", len(sicher), "davon im Umfang", len([c for c in sicher if c in u]))
    offen = [c for c in alle if c not in sicher and c not in pp.GANZ]
    v = {c: gut[c] for c in offen if gut.get(c)}
    print("offen", len(offen), "davon Agent-Plan vorhanden", len(v))
    print("Agent:", " ".join(c + v[c] for c in offen if c in v))
    print("mehrdeutig:", " ".join(c + "/".join(mehr[c][:2]) for c in offen if c in mehr and c not in v))
    print("ohne:", "".join(c for c in offen if c not in mehr and c not in v))
main()
