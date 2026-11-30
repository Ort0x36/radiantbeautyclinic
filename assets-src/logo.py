"""Gera o logo da Radiant Beauty Clinic em SVG (curvas), fiel ao voucher e ao uniforme:
lua crescente envolvendo o R, "Radiant" em serifa e "BEAUTY CLINIC" espaçado embaixo.
Uso: python3 assets-src/logo.py  -> grava assets-src/marca.svg.txt (lido pelo build.py) e ../logo.svg"""
import math, pathlib, re
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.varLib import instancer
HERE = pathlib.Path(__file__).resolve().parent; F = HERE / "fontes-logo"

def texto(font, s, x, y, size, track=0):
    gs = font.getGlyphSet(); cmap = font.getBestCmap(); upm = font["head"].unitsPerEm
    sc = size / upm; pen = SVGPathPen(gs); cx = x
    for ch in s:
        g = cmap[ord(ch)]
        tp = TransformPen(pen, (sc, 0, 0, -sc, cx, y)); gs[g].draw(tp)
        cx += gs[g].width * sc + track
    d = pen.getCommands()
    d = re.sub(r"-?\d+\.\d+", lambda m: f"{float(m.group()):.1f}".rstrip("0").rstrip("."), d)
    return d, cx

serif = TTFont(F / "CormorantUpright-SemiBold.ttf")
onest = instancer.instantiateVariableFont(TTFont(F / "Onest.ttf"), {"wght": 600})

# crescente: círculo externo menos círculo interno deslocado para a direita e para cima
cx1, cy1, r1 = 33, 51, 31
cx2, cy2, r2 = 38, 47.5, 28
# interseções dos dois círculos
dx, dy = cx2 - cx1, cy2 - cy1; d = math.hypot(dx, dy)
a = (r1*r1 - r2*r2 + d*d) / (2*d); h = math.sqrt(r1*r1 - a*a)
xm, ym = cx1 + a*dx/d, cy1 + a*dy/d
p1 = (xm + h*dy/d, ym - h*dx/d); p2 = (xm - h*dy/d, ym + h*dx/d)
top, bot = (p1, p2) if p1[1] < p2[1] else (p2, p1)
f = lambda v: f"{v:.1f}"
lua = (f"M{f(top[0])} {f(top[1])}A{r1} {r1} 0 1 0 {f(bot[0])} {f(bot[1])}"
       f"A{r2} {r2} 0 1 1 {f(top[0])} {f(top[1])}Z")
wd, end = texto(serif, "Radiant", 15, 66, 44)
sub, end2 = texto(onest, "BEAUTY CLINIC", 58, 82, 8.2, track=2.2)
W = math.ceil(max(end, end2) + 4)
svg = (f'<svg viewBox="0 0 {W} 100" role="img" aria-label="Radiant Beauty Clinic">'
       f'<path class="m-lua" d="{lua}"/><path class="m-nome" d="{wd}"/><path class="m-sub" d="{sub}"/></svg>')
(HERE / "marca.svg.txt").write_text(svg, encoding="utf-8")
# favicon: só a lua com um R
rd, _ = texto(serif, "R", 16, 66, 44)
fav = (f'<svg viewBox="-4 18 72 72"><rect x="-4" y="18" width="72" height="72" rx="16" fill="#3f3b2d"/>'
       f'<path d="{lua}" fill="#cfdcd6"/><path d="{rd}" fill="#f6f1e8"/></svg>')
(HERE / "favicon.svg.txt").write_text(fav, encoding="utf-8")
(HERE.parent / "logo.svg").write_text(svg.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    .replace('class="m-lua"', 'fill="#8fa59f"').replace('class="m-nome"', 'fill="#3f3b2d"').replace('class="m-sub"', 'fill="#3f3b2d"'), encoding="utf-8")
print("W", W, "top", top, "bot", bot, len(svg))
