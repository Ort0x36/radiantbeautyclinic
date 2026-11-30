"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
MARCA = (HERE / "marca.svg.txt").read_text(encoding="utf-8")
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Upright:wght@600;700&family=Onest:wght@500;600&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#efe9df;font-family:Onest,sans-serif;color:#2a271f;position:relative}}
.esq{{position:absolute;left:70px;top:60px;width:600px}}
.esq svg{{width:430px;height:auto;display:block}}
.m-lua{{fill:#8fa59f}} .m-nome,.m-sub{{fill:#3f3b2d}}
h1{{font-family:"Cormorant Upright",serif;font-weight:700;font-size:60px;line-height:1.02;margin-top:26px;color:#2c291f}}
p{{font-size:26px;margin-top:16px;color:#5d584a}}
.selos{{display:flex;gap:14px;margin-top:30px}}
.selos span{{background:#3f3b2d;color:#f9f6f0;border-radius:999px;padding:12px 22px;font-size:23px;font-weight:600}}
.selos span.c{{background:#f9f6f0;color:#3f3b2d;border:2px solid #3f3b2d}}
.foto{{position:absolute;right:-40px;top:55px;width:520px;height:520px;border-radius:50%;overflow:hidden}}
.foto img{{width:100%;height:100%;object-fit:cover;object-position:46% 40%}}
.lua{{position:absolute;right:-90px;top:15px;width:600px;height:600px}}
.lua path{{fill:#8fa59f}}
</style></head><body>
<div class="esq">{MARCA}
<h1>Laser hair removal, facials and body care</h1>
<p>Regiane Macedo · Ormond Quay, Dublin 7</p>
<div class="selos"><span>5.0 Google</span><span class="c">5.0 Fresha · 99 reviews</span></div></div>
<svg class="lua" viewBox="0 0 100 100"><path d="M50 3A47 47 0 1 0 97 50A43 43 0 1 1 50 3Z" transform="rotate(-40 50 50)"/></svg>
<div class="foto"><img src="{IMG}/regiane-massage.jpg"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
