#!/usr/bin/env python3
# Author: Moritz
# Musterseite: eine HTML-Datei, die Moritz Groove (WOFF2 im Projekt) in allen Schriftsystemen und Gewichten zeigt.
import os, sys
W = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(W, "scripts")); sys.path.insert(0, os.path.join(W, "sources"))
import html, satzprobe, config
G = [("ExtraLight", 200), ("Light", 300), ("Regular", 400), ("Medium", 500), ("SemiBold", 600), ("Bold", 700)]
z = "".join('<p dir="auto">%s</p>' % html.escape(l) for l in satzprobe.ZEILEN.splitlines())
g = "".join('<div class="g" style="font-weight:%d"><small>%s %d</small><p>Жук ξένος 日本語 漢字 한국어 ไทย हिन्दी <span dir="rtl">العربية עברית</span></p></div>' % (w, n, w) for n, w in G)
open(os.path.join(W, "specimen", "index.html"), "w", encoding="utf8").write("""<!DOCTYPE html>
<html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Moritz Groove</title>
<style>
@font-face{font-family:"Moritz Groove";src:url("%s/webfonts/MoritzGroove%%5Bwght%%5D.woff2") format("woff2");font-weight:200 700}
body{font-family:"Moritz Groove";margin:0 auto;max-width:1100px;padding:32px 20px;font-size:26px;line-height:1.5;color:#111;background:#fff}
h1{font-size:64px;font-weight:700;margin:0}p{margin:.2em 0;overflow-wrap:anywhere}small{font-size:14px;color:#666}.g{border-top:1px solid #ddd;padding:10px 0;font-size:34px}
textarea{font:inherit;width:100%%;box-sizing:border-box;min-height:4em;margin:20px 0;padding:12px;border:1px solid #bbb}
</style><h1>Moritz Groove</h1><p>Ausweichschrift zu Moritz Beat</p><textarea placeholder="Eigenen Text eingeben"></textarea>%s<h2>Schriftproben</h2>%s</html>
""" % (os.path.relpath(config.SCHRIFTEN, os.path.join(W, "specimen")), g, z))
print("specimen/index.html")
