# Shared helpers for the 23-25 Dec 2026 batch: three new inner-slide layouts. Baby photos come from BABY_DIR (private library), never from this repo.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec21_lib import *
DATE="23 Dec 2026"
GOV="Source: GOV.UK"

def _text(top,title,body,col=NAVY,small="",fs=62):
    return f'''<div style="position:absolute;left:70px;right:70px;top:{top}px;color:{col}"><div class="h" style="font-size:{fs}px">{title}</div><div class="b" style="margin-top:14px;font-size:35px">{body}</div>{note(small,col)}</div>'''

# A: pink "inspection tag" - white panel with the item, a navy luggage tag "CHECK n" with a punched hole and string,
# a deeper-pink round sticker with a short word, navy text below.
def tag_slide(n,vis,title,body,src="",small="",sticker=""):
    stk=(f'<div class="h" style="position:absolute;right:92px;top:88px;width:150px;height:150px;border-radius:50%;background:{ROSE};color:{NAVY};'
         f'font-size:30px;display:flex;align-items:center;justify-content:center;text-align:center;transform:rotate(8deg);line-height:1.05;padding:10px">{sticker}</div>') if sticker else ""
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:630px;background:#fff;border-radius:44px;display:flex;align-items:center;justify-content:center;gap:30px;padding-top:40px">{vis}</div>
<svg style="position:absolute;left:84px;top:40px" width="80" height="80" viewBox="0 0 80 80"><path d="M10 70 C 30 30, 50 60, 70 10" fill="none" stroke="{NAVY}" stroke-width="4" stroke-linecap="round"/></svg>
<div style="position:absolute;left:120px;top:96px;display:flex;align-items:center;transform:rotate(-6deg)">
<div style="width:0;height:0;border-top:36px solid transparent;border-bottom:36px solid transparent;border-right:30px solid {NAVY}"></div>
<div class="h" style="background:{NAVY};color:#fff;font-size:32px;height:72px;padding:0 28px 0 14px;display:flex;align-items:center;gap:16px;border-radius:0 16px 16px 0;letter-spacing:.03em">
<span style="width:18px;height:18px;border-radius:50%;background:{PINK}"></span>CHECK {n}</div></div>{stk}
{_text(736,title,body,NAVY,small)}{src_line(src)}'''

# B: navy "wrapped gift" - white panel crossed by deeper-pink ribbon bands with a bow, mint number disc, white text below.
def gift_slide(n,vis,title,body,src="",small=""):
    bow=(f'<svg style="position:absolute;left:{540-95}px;top:28px" width="190" height="90" viewBox="0 0 190 90">'
         f'<path d="M95 45 C 60 0, 10 5, 20 45 C 10 85, 60 90, 95 45 Z" fill="{ROSE}"/><path d="M95 45 C 130 0, 180 5, 170 45 C 180 85, 130 90, 95 45 Z" fill="{ROSE}"/>'
         f'<circle cx="95" cy="45" r="18" fill="{PINK}"/></svg>')
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:630px;background:#fff;border-radius:44px;overflow:hidden">
<div style="position:absolute;left:0;right:0;bottom:70px;height:34px;background:{ROSE};opacity:.9"></div>
<div style="position:absolute;top:0;bottom:0;left:{480-17}px;width:34px;background:{ROSE};opacity:.9"></div>
<div style="position:absolute;inset:40px 30px 110px;display:flex;align-items:center;justify-content:center;gap:30px;z-index:2">{vis}</div></div>{bow}
<div class="h" style="position:absolute;left:96px;top:96px;width:110px;height:110px;border-radius:50%;background:{MINT};color:{NAVY};font-size:58px;display:flex;align-items:center;justify-content:center;z-index:3">{n}</div>
{_text(736,title,body,"#fff",small)}{src_line(src,1188,"#fff")}'''

# C: white "warning light" - pink panel, navy CHECK n pill, a dashboard-style round light (deeper-pink "!" or mint tick) at top right, navy text.
def light_slide(n,kind,vis,title,body,src="",small=""):
    if kind=="ok": lamp=f'<div style="width:120px;height:120px;border-radius:50%;background:{MINT};display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 10px #fff">{TICK.format(s=70,c=NAVY)}</div>'
    else: lamp=f'<div class="h" style="width:120px;height:120px;border-radius:50%;background:{ROSE if kind=="warn" else NAVY};color:{NAVY if kind=="warn" else "#fff"};font-size:76px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 10px #fff">!</div>'
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:620px;background:{PINK};border-radius:44px;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div>
<div class="h" style="position:absolute;left:96px;top:96px;background:{NAVY};color:#fff;font-size:28px;padding:12px 24px;border-radius:26px;letter-spacing:.04em">CHECK {n}</div>
<div style="position:absolute;right:96px;top:90px">{lamp}</div>
{_text(730,title,body,NAVY,small)}{src_line(src)}'''

def two_prices(bg,items,kick,title,body,date=DATE,card="#fff"):
    def pk(src,h,price,name): return f'<div style="flex:1;background:{card};border-radius:36px;padding:24px 14px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;text-align:center;height:540px"><img src="{src}" style="height:{h}px;max-width:100%;object-fit:contain;{SH}"><div class="h" style="font-size:42px;margin-top:12px">{price}</div><div style="font-size:22px;font-weight:600;opacity:.75;line-height:1.25">{name}</div></div>'
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:620px;background:{bg};border-radius:44px;display:flex;gap:22px;padding:40px;align-items:center">{"".join(pk(*i) for i in items)}</div>
<div style="position:absolute;left:70px;right:70px;top:730px"><div class="kick">{kick}</div><div class="h" style="font-size:62px;margin-top:6px">{title}</div><div class="b" style="margin-top:14px;font-size:35px">{body}</div></div>
<div style="position:absolute;left:70px;right:70px;top:1188px;font-size:23px;font-weight:700;opacity:.7">Prices on BabySorted, {date}</div>'''
