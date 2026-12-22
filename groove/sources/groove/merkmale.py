# Author: Moritz
# OpenType-Merkmale von Moritz Groove: die von Moritz Beat, dazu Akzentanker, Arabisch und Indisch.
import unicodedata

from baukasten import features
from . import bau


def _kl(namen):
    return "[" + " ".join(namen) + "]"


def marken(gl):
    """mark/mkmk aus den Ankern: Klassen nach Ankernamen."""
    out, k = [], {}
    for n, g in gl.items():
        if getattr(g, "marke", False):
            for a, (x, y) in g.anker.items():
                if a.startswith("_"):
                    k.setdefault(a[1:], []).append((n, x, y))
    z = []
    for a in sorted(k):
        for n, x, y in sorted(k[a]):
            z.append("markClass %s <anchor %d %d> @M_%s;" % (n, round(x), round(y), a))
    out.append("\n".join(z))
    basen, mm = [], []
    for n, g in sorted(gl.items()):
        an = [(a, p) for a, p in sorted(g.anker.items()) if a in k]
        if not an:
            continue
        t = " ".join("<anchor %d %d> mark @M_%s" % (round(p[0]), round(p[1]), a) for a, p in an)
        if getattr(g, "marke", False):
            mm.append("    pos mark %s %s;" % (n, t))
        else:
            basen.append("    pos base %s %s;" % (n, t))
    if basen:
        out.append("feature mark {\n" + "\n".join(basen) + "\n} mark;")
    if mm:
        out.append("feature mkmk {\n" + "\n".join(mm) + "\n} mkmk;")
    return "\n".join(out)


VERBUNDEN = (("arab", 0x600, 0x6FF), ("nko ", 0x7C0, 0x7FF), ("syrc", 0x700, 0x74F))


def arabisch(gl):
    """Lagenformen der verbundenen Schriften (Arabisch, N'Ko, Syrisch) und die Lam-Alef-Ligaturen."""
    out = []
    for f in ("init", "medi", "fina"):
        z = []
        for skript, a, b in VERBUNDEN:
            p = sorted(n for n in gl if n.endswith("." + f) and n[:-5] in gl and n.startswith("uni") and (a <= int(n[3:7], 16) <= b or (skript == "arab" and 0x750 <= int(n[3:7], 16) <= 0x77F)))
            if p:
                z.append("    script %s;\n%s" % (skript.strip(), "\n".join("    sub %s by %s;" % (n[:-5], n) for n in p)))
        if z:
            out.append("feature %s {\n%s\n} %s;" % (f, "\n".join(z), f))
    if "lamalef" in gl:
        l = []
        for suf, vor in (("", "uni0644.init"), (".fina", "uni0644.medi")):
            for a, n in (("uni0627", "lamalef"), ("uni0622", "lamalefmadda"), ("uni0623", "lamalefhamza"), ("uni0625", "lamalefhamzaunten")):
                if n + suf in gl and a + ".fina" in gl:
                    l.append("    sub %s %s.fina by %s%s;" % (vor, a, n, suf))
        out.append("feature rlig {\n    script arab;\n    lookupflag IgnoreMarks;\n%s\n} rlig;" % "\n".join(l))
    return "\n".join(out)


def devanagari(gl):
    """Halbformen, Reph, Rakar und drei feste Ligaturen; die Reihenfolge der Zeichen ordnet das Textsystem."""
    if "uni0915" not in gl:
        return ""
    k = [n[:-5] for n in gl if n.endswith(".half")]
    alle = sorted(n for n in gl if n.startswith("uni09") and len(n) == 7 and (0x915 <= int(n[3:], 16) <= 0x939))
    f = lambda tag, z: "feature %s {\n    script dev2;\n%s\n    script deva;\n%s\n} %s;" % (tag, "\n".join(z), "\n".join(z), tag)
    out = [f("akhn", ["    sub uni0915 uni094D uni0937 by kssa.deva;", "    sub uni091C uni094D uni091E by jnya.deva;"]),
           f("rphf", ["    sub uni0930 uni094D by repha;"]),
           f("rkrf", ["    sub %s uni094D uni0930 by %s.ra;" % (n, n) for n in alle if n + ".ra" in gl]),
           f("half", ["    sub %s uni094D by %s.half;" % (n, n) for n in sorted(k)])]
    return "\n".join(out)


def kern(gruppen, werte):
    """Klassen-Kerning (Latein) als Feature-Text; werte: {(links, rechts): Zahl}."""
    z = []
    for n, m in sorted(gruppen.items()):
        z.append("@%s = %s;" % (n.replace(".", "_"), _kl(m)))
    z.append("feature kern {")
    f = lambda n: "@" + n.replace(".", "_") if n in gruppen else n
    einzeln = [q for q in sorted(werte) if q[0] not in gruppen or q[1] not in gruppen]
    for a, b in einzeln:
        z.append("    enum pos %s %s %d;" % (f(a), f(b), round(werte[(a, b)])))
    for a, b in sorted(werte):
        if a in gruppen and b in gruppen:
            z.append("    pos %s %s %d;" % (f(a), f(b), round(werte[(a, b)])))
    z.append("} kern;")
    return "\n".join(z)


def erzeuge(gl, kerntext=""):
    t = features.erzeuge(gl)
    skripte = ["grek dflt", "cyrl dflt", "arab dflt", "nko dflt", "syrc dflt", "ethi dflt", "adlm dflt", "tfng dflt", "copt dflt", "hebr dflt", "thai dflt", "dev2 dflt", "deva dflt", "hani dflt", "kana dflt", "hang dflt", "armn dflt", "geor dflt"]
    t = t.replace("languagesystem latn dflt;", "languagesystem latn dflt;\n" + "\n".join("languagesystem %s;" % s for s in skripte))
    return "\n".join([t, arabisch(gl), devanagari(gl), kerntext, marken(gl)])
