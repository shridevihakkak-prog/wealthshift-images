# -*- coding: utf-8 -*-
"""Render queue.json posts in the exact LOA001-003 style. python render.py [ID ...]"""
import asyncio, base64, json, os, sys
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
# bg -> (text colour, shadow, box width %, font px, brand-line bottom px, brand font px)
STYLE = {"bg1": ("#fff6e6", "0 3px 14px rgba(70,10,0,.85)", 62, 60, 300, 26),
         "bg2": ("#f3d98b", "0 3px 12px rgba(0,0,0,.8)", 66, 62, 150, 26),
         "bg3": ("#6b0f1a", "none", 46, 50, 330, 22)}
async def main(ids):
    q = json.load(open(os.path.join(HERE, "queue.json"), encoding="utf-8"))
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1080})
        for e in q:
            if ids and e["id"] not in ids: continue
            col, sh, w, fs, hb, hf = STYLE[e["bg"]]
            data = base64.b64encode(open(os.path.join(HERE, "backgrounds", e["bg"] + ".jpg"), "rb").read()).decode()
            lines = "<br>".join(e["quote"].split("|"))
            html = f'''<html><head><link href="https://fonts.googleapis.com/css2?family=Tiro+Devanagari+Hindi&family=Mukta:wght@600&display=swap" rel="stylesheet">
<style>body{{margin:0;width:1080px;height:1080px;background:url(data:image/jpeg;base64,{data}) center/cover;display:flex;align-items:center;justify-content:center;font-family:'Tiro Devanagari Hindi',serif}}
.q{{width:{w}%;text-align:center;color:{col};text-shadow:{sh};font-size:{fs}px;line-height:1.45}}
.h{{position:absolute;bottom:{hb}px;width:100%;text-align:center;font-family:Mukta,sans-serif;font-size:{hf}px;letter-spacing:1px;color:{col};text-shadow:{sh};opacity:.9}}</style></head>
<body><div class="q">{lines}</div><div class="h">✦ लॉ ऑफ़ अट्रैक्शन हिंदी ✦</div></body></html>'''
            await pg.set_content(html); await pg.wait_for_load_state("networkidle"); await pg.evaluate("document.fonts.ready")
            # flag any line that wrapped (would break the 3-line layout)
            n = await pg.evaluate("Math.round(document.querySelector('.q').getBoundingClientRect().height / (parseFloat(getComputedStyle(document.querySelector('.q')).fontSize)*1.45))")
            await pg.screenshot(path=os.path.join(HERE, e["image"]), type="jpeg", quality=90)
            print(e["id"], e["bg"], "lines", n, "WRAPPED" if n != len(e["quote"].split("|")) else "")
        await b.close()
asyncio.run(main(sys.argv[1:]))
