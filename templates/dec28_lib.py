# Shared helpers for the 28-30 Dec 2026 batch: two new inner-slide layouts. Baby photos come from BABY_DIR (private library), never from this repo.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec23_lib import *
from dec23_lib import _text
DATE="28 Dec 2026"

# A: white "sale tag" - pink panel with the item, a hanging navy price tag "CHECK n" (punched hole + string), optional mint sticker, navy text.
def saletag_slide(n,vis,title,body,src="",small="",sticker=""):
    stk=(f'<div class="h" style="position:absolute;right:92px;top:92px;background:{MINT};color:{NAVY};font-size:26px;padding:12px 22px;border-radius:30px;'
         f'transform:rotate(5deg);box-shadow:0 0 0 6px #fff">{sticker}</div>') if sticker else ""
    tag=f'''<svg style="position:absolute;left:150px;top:30px" width="60" height="80" viewBox="0 0 60 80"><path d="M30 0 C 10 25, 50 45, 30 78" fill="none" stroke="{NAVY}" stroke-width="4" stroke-linecap="round"/></svg>
<div style="position:absolute;left:96px;top:100px;transform:rotate(-8deg);transform-origin:50% 0">
<div style="width:0;height:0;margin:0 auto;border-left:84px solid transparent;border-right:84px solid transparent;border-bottom:44px solid {NAVY}"></div>
<div class="h" style="width:168px;background:{NAVY};color:#fff;font-size:34px;text-align:center;padding:6px 0 18px;border-radius:0 0 18px 18px;letter-spacing:.03em">CHECK<div style="font-size:64px;line-height:1">{n}</div></div>
<div style="position:absolute;left:72px;top:16px;width:24px;height:24px;border-radius:50%;background:{PINK}"></div></div>'''
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:630px;background:{PINK};border-radius:44px;display:flex;align-items:center;justify-content:center;gap:30px;padding-left:120px">{vis}</div>
{tag}{stk}{_text(740,title,body,NAVY,small)}{src_line(src)}'''

# C: pink "tape measure" - white panel with a mint tape-measure strip across the top (navy ticks), navy round number, navy text below.
def tape_slide(n,vis,title,body,src="",small="",label=""):
    ticks="".join(f'<div style="position:absolute;left:{20+i*24}px;top:0;width:3px;height:{30 if i%5==0 else 16}px;background:{NAVY};opacity:.7"></div>' for i in range(39))
    lab=f'<div class="h" style="position:absolute;right:96px;top:150px;background:{ROSE};color:{NAVY};font-size:26px;padding:10px 20px;border-radius:22px">{label}</div>' if label else ""
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:640px;background:#fff;border-radius:44px;overflow:hidden">
<div style="position:absolute;left:0;right:0;top:0;height:64px;background:{MINT}">{ticks}</div>
<div style="position:absolute;inset:80px 30px 20px;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div></div>
<div class="h" style="position:absolute;left:96px;top:150px;width:104px;height:104px;border-radius:50%;background:{NAVY};color:#fff;font-size:56px;display:flex;align-items:center;justify-content:center">{n}</div>{lab}
{_text(740,title,body,NAVY,small)}{src_line(src)}'''

def noshadow(html): return html.replace(SH,"")
