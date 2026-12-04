import asyncio, base64, sys
from playwright.async_api import async_playwright
IMG="C:/Users/shrid/AppData/Local/Temp/claude/3b8191017a9fab37/5f03f873-4cf6-4e4c-8f49-5e6350512113/images"; OUT="C:/Users/shrid/AppData/Local/Temp/claude/3b8191017a9fab37/5f03f873-4cf6-4e4c-8f49-5e6350512113/scratchpad/loa"
# (background, text colour, shadow, box width %, font size px, quote)
S=[("1.jpg","#fff6e6","0 3px 14px rgba(70,10,0,.85)",62,60,"जो सोच रोज़ दोहराई जाती है,<br>वही धीरे-धीरे<br>जीवन बन जाती है।"),
   ("2.jpg","#f3d98b","0 3px 12px rgba(0,0,0,.8)",66,62,"माँगने से पहले<br>जो मिला है,<br>उसके लिए धन्यवाद कहिए।"),
   ("3.jpg","#6b0f1a","none",46,50,"आज की शांति<br>कल की सबसे<br>बड़ी ताक़त है।")]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":1080,"height":1080})
        for i,(bg,col,sh,w,fs,q) in enumerate(S,1):
            data=base64.b64encode(open(f"{IMG}/{bg}","rb").read()).decode()
            html=f'''<html><head><link href="https://fonts.googleapis.com/css2?family=Tiro+Devanagari+Hindi&family=Mukta:wght@600&display=swap" rel="stylesheet">
<style>body{{margin:0;width:1080px;height:1080px;background:url(data:image/jpeg;base64,{data}) center/cover;display:flex;align-items:center;justify-content:center;font-family:'Tiro Devanagari Hindi',serif}}
.q{{width:{w}%;text-align:center;color:{col};text-shadow:{sh};font-size:{fs}px;line-height:1.45}}
.h{{position:absolute;bottom:{ {'1.jpg':'300','2.jpg':'150','3.jpg':'330'}[bg] }px;width:100%;text-align:center;font-family:Mukta,sans-serif;font-size:{22 if bg=='3.jpg' else 26}px;letter-spacing:1px;color:{col};text-shadow:{sh};opacity:.9}}</style></head>
<body><div class="q">{q}</div><div class="h">✦ लॉ ऑफ़ अट्रैक्शन हिंदी ✦</div></body></html>'''
            await pg.set_content(html); await pg.wait_for_load_state("networkidle"); await pg.evaluate("document.fonts.ready")
            await pg.screenshot(path=f"{OUT}/loa_{i:03d}.jpg",type="jpeg",quality=90)
        await b.close()
asyncio.run(main())
