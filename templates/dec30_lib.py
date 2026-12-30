# Shared helpers for the 30 Dec 2026 - 1 Jan 2027 batch: two new inner-slide layouts. Baby photos come from BABY_DIR (private library), never from this repo.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec28_lib import *
from dec23_lib import _text
DATE="30 Dec 2026"
MOON='<svg viewBox="0 0 40 40" width="{s}" height="{s}"><path d="M27 6a15 15 0 1 0 8 23A13 13 0 0 1 27 6z" fill="{c}"/></svg>'

# A: mint "night sky" - white panel with soft mint dots, a navy disc with a pink crescent moon and CHECK n, small stars, navy text below.
def moon_slide(n,vis,title,body,src="",small=""):
    dots="".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{r}px;height:{r}px;border-radius:50%;background:{MINT}"></div>' for x,y,r in [(820,90,26),(880,170,14),(760,200,10),(120,520,18),(70,440,10),(850,520,12)])
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:640px;background:#fff;border-radius:44px;overflow:hidden">{dots}
<div style="position:absolute;inset:40px 30px 30px;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div></div>
<div style="position:absolute;left:96px;top:96px;display:flex;align-items:center;gap:14px"><div style="width:96px;height:96px;border-radius:50%;background:{NAVY};display:flex;align-items:center;justify-content:center">{MOON.format(s=54,c=PINK)}</div>
<div class="h" style="color:{NAVY};font-size:34px;letter-spacing:.03em">CHECK {n}</div></div>
{star(960,110,30,NAVY,.85)}{star(920,190,18,NAVY,.5)}
{_text(744,title,body,NAVY,small)}{src_line(src)}'''

# B: white "nappy tab" - pink panel, a mint fastening-tab shape on the left edge with TIP n, navy dotted stitch line, navy text below.
def tab_slide(n,vis,title,body,src="",small=""):
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:630px;background:{PINK};border-radius:44px;overflow:hidden">
<div style="position:absolute;left:30px;right:30px;bottom:30px;border-top:5px dotted {NAVY};opacity:.25"></div>
<div style="position:absolute;inset:20px 30px 50px 200px;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div></div>
<div style="position:absolute;left:30px;top:150px;width:200px;height:150px;background:{MINT};border-radius:24px 75px 75px 24px;box-shadow:0 10px 18px rgba(5,31,69,.12);display:flex;flex-direction:column;align-items:center;justify-content:center;color:{NAVY}">
<div style="font-weight:800;font-size:24px;letter-spacing:.08em;opacity:.7">TIP</div><div class="h" style="font-size:72px;line-height:1">{n}</div></div>
{_text(744,title,body,NAVY,small)}{src_line(src)}'''
