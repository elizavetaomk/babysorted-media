# Shared helpers for the 21-23 Dec 2026 batch: four new inner-slide layouts. Baby photos come from BABY_DIR (private library), never from this repo.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from extras import *
import dec10_lib as L10
DATE="21 Dec 2026"
pimg=L10.pimg; word=L10.word; src_line=L10.src_line; tags=L10.tags; shot_pin=L10.shot_pin; note=L10.note
LT="Source: The Lullaby Trust, the UK safer baby sleep charity"
ROS="Source: RoSPA, the UK accident prevention charity"
NHS="Source: NHS"
TICK='<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="{c}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def _text(top,title,body,col=NAVY,small="",fs=62):
    return f'''<div style="position:absolute;left:70px;right:70px;top:{top}px;color:{col}"><div class="h" style="font-size:{fs}px">{title}</div><div class="b" style="margin-top:14px;font-size:35px">{body}</div>{note(small,col)}</div>'''

# A: navy "packing list" - white card with the item, a row of tick boxes (packed so far, mint = packed), pink ITEM n OF tot pill, white text
def pack_slide(n,tot,vis,title,body,src="",small=""):
    boxes="".join(f'<div style="width:58px;height:58px;border-radius:16px;background:{MINT if i<n else "transparent"};box-shadow:inset 0 0 0 4px {MINT};display:flex;align-items:center;justify-content:center">{TICK.format(s=44,c=NAVY) if i<n else ""}</div>' for i in range(tot))
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:560px;background:#fff;border-radius:44px;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div>
<div class="h" style="position:absolute;left:96px;top:92px;background:{PINK};color:{NAVY};font-size:26px;padding:10px 22px;border-radius:24px;letter-spacing:.05em">ITEM {n} OF {tot}</div>
<div style="position:absolute;left:60px;right:60px;top:648px;display:flex;justify-content:space-between">{boxes}</div>
{_text(740,title,body,"#fff",small)}{src_line(src,1188,"#fff")}'''

# B: pink "advent window" - white panel with a deeper-pink door frame, navy day number tile with a small star, navy text
def door_slide(n,vis,title,body,src="",small=""):
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:640px;background:#fff;border-radius:44px"></div>
<div style="position:absolute;left:90px;right:90px;top:90px;height:580px;border:8px solid {ROSE};border-radius:30px;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div>
<div class="h" style="position:absolute;right:96px;top:40px;width:130px;height:130px;border-radius:30px;background:{NAVY};color:#fff;font-size:70px;display:flex;align-items:center;justify-content:center;transform:rotate(6deg)">{n}</div>
{star(1000,170,34,NAVY)}{_text(740,title,body,NAVY,small)}{src_line(src)}'''

# C: white "do / don't" - product or word on a pink panel, a navy RULE n tab, a mint DO or deeper-pink DON'T badge, navy text
def dodont_slide(n,kind,vis,title,body,src="",small=""):
    bg,lab={"do":(MINT,"DO"),"dont":(ROSE,"DON’T"),"stop":(NAVY,"STOP")}[kind]
    fg="#fff" if kind=="stop" else NAVY
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:620px;background:{PINK};border-radius:44px;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div>
<div class="h" style="position:absolute;left:96px;top:96px;background:{NAVY};color:#fff;font-size:26px;padding:10px 22px;border-radius:24px;letter-spacing:.05em">RULE {n}</div>
<div class="h" style="position:absolute;right:96px;top:90px;background:{bg};color:{fg};font-size:34px;padding:14px 28px;border-radius:40px;box-shadow:0 0 0 6px #fff">{lab}</div>
{_text(730,title,body,NAVY,small)}{src_line(src)}'''

# D: mint "test drive" - white panel with a dashed road line, navy TEST n badge and a pink "in the shop" sticker, navy text
def test_slide(n,vis,title,body,src="",small="",sticker="IN THE SHOP"):
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:620px;background:#fff;border-radius:44px;overflow:hidden">
<div style="position:absolute;left:40px;right:40px;bottom:70px;border-top:8px dashed {MINT}"></div>
<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:30px;padding-bottom:40px">{vis}</div></div>
<div style="position:absolute;left:96px;top:92px;display:flex;align-items:center;gap:12px"><div class="h" style="background:{NAVY};color:#fff;font-size:30px;padding:12px 24px;border-radius:26px">TEST {n}</div>
<div style="background:{PINK};color:{NAVY};font-weight:800;font-size:22px;padding:10px 18px;border-radius:20px;letter-spacing:.05em;transform:rotate(-4deg)">{sticker}</div></div>
{_text(730,title,body,NAVY,small)}{src_line(src)}'''

# Product-led cover (owner's decision, 21 Dec 2026): Instagram covers alternate between baby-led (hero_cover, photo on top) and
# product-led (this one: the product big on a rounded panel, no baby photo on the cover). The last slide of a product-led post keeps the
# post's baby photo. In a Reel re-render (reel_slides.py patches hero_cover) the swipe pill is left out here too.
import extras as _ex
def product_cover(prod,prod_h,tags_html,title,sub,bg,panel,fg=NAVY,pill_bg=NAVY,pill_fg="#fff",title_fs=76,extra="",pill="Swipe before you buy"):
    show_pill = _ex.hero_cover.__name__!="hero_cover_nopill"
    p=f'<div style="position:absolute;left:96px;top:676px;background:{pill_bg};color:{pill_fg};font-weight:700;font-size:28px;padding:12px 24px;border-radius:40px">{pill}</div>' if show_pill else ""
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:680px;background:{panel};border-radius:48px;display:flex;align-items:center;justify-content:center;gap:20px">
<img src="{prod}" style="height:{prod_h}px;max-width:900px;object-fit:contain;{SH}">{extra}</div>
{star(110,110,34,bg)}{star(930,120,26,bg)}{star(960,600,20,bg)}{p}
<div style="position:absolute;left:70px;right:70px;top:790px;color:{fg}">{tags_html}<div class="h" style="font-size:{title_fs}px;margin-top:18px">{title}</div><div style="font-size:32px;font-weight:600;opacity:.75;margin-top:14px">{sub}</div></div>'''
