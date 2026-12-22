#!/usr/bin/env python3
# Author: Moritz
# Prüft Baupläne: Schreibweise, Vollständigkeit und Strichzahlen gegen die Unicode-Fakten.
import json, os, sys
W = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(W, "sources"))
from groove.han import satz
F = json.load(open(os.path.join(W, "sources", "groove", "han", "fakten.json"), encoding="utf8"))
ST = F["striche"]
EIGEN = {"⺼": [4], "⺮": [6], "⻊": [7], "⺀": [2], "⺌": [3], "⺍": [3], "⻗": [8], "⺶": [6], "⺷": [6], "⺈": [2], "⺊": [2],
         "⺧": [4], "⺄": [1], "龶": [4], "龷": [4], "⺕": [3], "⺆": [2], "⺁": [2], "⻌": [3], "⺘": [3], "⺡": [3], "⺾": [3],
         "辶": [3, 4], "艹": [3, 4], "飠": [8, 9], "礻": [4, 5], "糹": [6], "阝": [2, 3], "攵": [4], "罒": [5], "覀": [6]}
# Zeichen ab 7 Strichen, die als Ganzes gezeichnet werden dürfen
GANZ = "東事果重車言貝見長門雨非隹革韋面馬鳥魚鹿黑黒龜龟龍齊齒鬼鼠鼎亞亜垂乗乘兼兩並甫更束里身豕走足酉釆臣承函奉秉肅肃爾禺禹禽弟我卵帚或武來隶曲曳表坐巫夾爽畢華単單無為爲象兔免龠黽黹鬯鬲高鬥風飛食首香骨音頁青阜金辰辛辵谷豆赤島烏焉與興叟垔壺壷戔既旣典具其直真真酋重乖乘垂熏壽嗇嚴囊夒寅寮將尃巽庸戚曹豊豐彧甚豖羽肉虎虍舛血衣角麥麦黃黄黍鼓鼻卑卸拜看祭登發祟夜疌疐肩盾帛帝亮京彔象毒每美羌羔芻莽畢畏禺県眉盡冓冊奐巻表丽兩麻黽業叢"
GANZ_RADIKAL = {c: (F["radikal"].get(c, 0),) for c in GANZ}
def blaetter(b):
    return [b] if isinstance(b, str) else [x for k in b[1:] for x in blaetter(k)]
CJ = F["cangjie"]                       # Eingabecodes: letzter Buchstabe = letztes Teil des Zeichens
CJE = {"亻": "O", "氵": "E", "扌": "Q", "忄": "P", "犭": "KH", "艹": "T", "⺮": "H", "釒": "C", "飠": "OI", "糹": "VF", "纟": "VM",
       "讠": "IV", "钅": "XC", "饣": "NV", "礻": "IF", "衤": "L", "刂": "N", "灬": "F", "⺼": "B", "罒": "WL", "疒": "K", "彳": "HO",
       "冫": "IM", "宀": "J", "冖": "B", "攵": "K", "爫": "B", "覀": "W", "⻊": "RM", "阝": "NL", "辶": "Y"}
RAD = {9: "亻人入𠆢", 18: "刂刀", 26: "卩㔾", 30: "口", 32: "土", 38: "女", 40: "宀", 46: "山", 60: "彳", 61: "忄心⺗", 64: "扌手",
       72: "日", 75: "木", 85: "氵水氺", 86: "火灬", 94: "犭犬", 96: "王玉", 104: "疒", 109: "目", 112: "石", 118: "⺮竹", 120: "糹纟糸",
       130: "⺼月肉", 140: "艹", 142: "虫", 145: "衤衣", 149: "言讠", 154: "貝贝", 157: "⻊足", 159: "車车", 162: "辶", 163: "阝邑", 167: "釒钅金",
       169: "門门", 170: "阝阜", 173: "⻗雨", 181: "頁页", 184: "飠饣食", 187: "馬马", 195: "魚鱼", 196: "鳥鸟"}
def cj_ok(b, c):
    """Vergleicht ersten und letzten Buchstaben des Eingabecodes mit den äußeren Teilen."""
    if b[0] not in "⿰⿱" or c not in CJ:
        return True
    k = CJE.get(b[1], CJ.get(b[1])) if isinstance(b[1], str) else None
    if k and k[0] != CJ[c][0]:
        return False
    k = CJE.get(b[2], CJ.get(b[2])) if isinstance(b[2], str) else None
    return not k or k[-1] == CJ[c][-1]
def striche(c):
    c = c[0]
    return EIGEN.get(c) or ST.get(c)
def pruefe(c, plan):
    try:
        b = satz.baum(plan)
    except satz.PlanFehler as e:
        return str(e)
    bl = blaetter(b)
    if isinstance(b, str):
        if b == c and min(ST.get(c, [0])) >= 7 and F["radikal"].get(c, 0) not in GANZ_RADIKAL.get(c, ()):
            return "nicht zerlegt (Radikal Nr. %d): bitte Teile nennen" % F["radikal"].get(c, 0)
        return None if b == c or striche(b) else "unbekannt"
    if c in bl:
        return "enthält sich selbst"
    if "⿻" in plan:
        return "⿻ nicht erlaubt"
    r = RAD.get(F["radikal"].get(c, 0))
    if r and isinstance(b[1], str) and not any(x[0] in r for x in bl) and all(x in "亻氵扌忄犭糹纟讠钅釒饣飠礻衤艹⺮辶疒⺼" for x in bl[:1]):
        return "Radikal %s fehlt" % r[0]
    lo = hi = 0
    for x in bl:
        s = striche(x)
        if not s:
            return "Strichzahl von %s (U+%04X) unbekannt, anderes Teil nehmen" % (x, ord(x[0]))
        lo += min(s); hi += max(s)
    soll = ST.get(c, [0])
    if max(soll) < lo - 1 or min(soll) > hi + 1 or (lo == hi and lo not in soll and len(bl) == 2 and abs(lo - soll[0]) > 1):
        return "Soll %s Striche, Teile ergeben %s" % ("/".join(map(str, soll)), lo if lo == hi else "%d-%d" % (lo, hi))
    if not cj_ok(b, c):
        return "Aufbau passt nicht zum Zeichen (falsches Teil?)"
    return None
def main(datei):
    pfad = datei if os.path.exists(datei) else os.path.join(W, "sources", "groove", "han", datei)
    da, n = {}, 0
    for i, z in enumerate(open(pfad, encoding="utf8"), 1):
        z = z.split("#")[0].strip().replace(" ", "").replace("=", "")
        if not z:
            continue
        c, p = z[0], z[1:] or z[0]
        f = pruefe(c, p)
        if c in da:
            f = "doppelt"
        da[c] = p
        if f:
            n += 1
            print("Zeile %d %s: %s" % (i, z, f))
    liste = pfad.replace("plan_", "liste_")
    if os.path.exists(liste):
        soll = "".join(open(liste, encoding="utf8").read().split())
        fehlt = [c for c in soll if c not in da]
        zuviel = [c for c in da if c not in soll]
        if fehlt:
            print("Es fehlen %d: %s" % (len(fehlt), "".join(fehlt)))
        if zuviel:
            print("Nicht in der Liste: " + "".join(zuviel))
    print("%d Zeilen, %d Meldungen" % (len(da), n))
if __name__ == "__main__":
    main(sys.argv[1])
