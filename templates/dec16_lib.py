# Shared helpers for the 16-18 Dec 2026 batch: four new inner-slide layouts. Baby photos come from BABY_DIR (private library), never from this repo.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from extras import *
import dec10_lib as L10
DATE="16 Dec 2026"
pimg=L10.pimg; word=L10.word; src_line=L10.src_line; tags=L10.tags; shot_pin=L10.shot_pin; note=L10.note
LT="Source: The Lullaby Trust, the UK safer baby sleep charity"
ROS="Source: RoSPA, the UK accident prevention charity"
NHS="Source: NHS"

def _text(top,title,body,col=NAVY,small=""):
    return f'''<div style="position:absolute;left:70px;right:70px;top:{top}px;color:{col}"><div class="h" style="font-size:62px">{title}</div><div class="b" style="margin-top:14px;font-size:35px">{body}</div>{note(small,col)}</div>'''

# A: pink "stamp card" - white product panel, navy RULE pill, round stamp top right (mint tick = yes, deeper-pink cross = no, navy = info)
def stamp_slide(n,mark,lab,vis,title,body,src="",small=""):
    bg,fg,sym={"yes":(NAVY,"#fff","✓"),"no":(ROSE,NAVY,"✕"),"info":(ROSE,NAVY,"!")}[mark]
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:680px;background:#fff;border-radius:44px;display:flex;align-items:center;justify-content:center;gap:30px;padding-top:60px">{vis}</div>
<div class="h" style="position:absolute;left:100px;top:100px;background:{NAVY};color:#fff;font-size:26px;padding:10px 22px;border-radius:26px;letter-spacing:.05em">{f"RULE {n}" if isinstance(n,int) else n}</div>
<div style="position:absolute;right:96px;top:92px;width:150px;height:150px;border-radius:50%;background:{bg};color:{fg};display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-8deg);box-shadow:0 0 0 6px #fff,0 0 0 9px {bg}">
<div class="h" style="font-size:62px;line-height:1">{sym}</div><div style="font-weight:800;font-size:20px;letter-spacing:.06em;margin-top:2px">{lab}</div></div>
{_text(790,title,body,NAVY,small)}{src_line(src)}'''

# B: navy "flow drops" - white product panel left, deeper-pink panel right with SLOW / MEDIUM / FAST drops; the active one is white
def drop_svg(fill,stroke,s=74): return f'<svg width="{s}" height="{int(s*1.3)}" viewBox="0 0 40 52"><path d="M20 2C20 2 4 22 4 33a16 16 0 0 0 32 0C36 22 20 2 20 2z" fill="{fill}" stroke="{stroke}" stroke-width="3"/></svg>'
def drops_slide(active,lab,vis,title,body,src="",small=""):
    names=["SLOW","MEDIUM","FAST"]; rows=""
    for i,nm in enumerate(names):
        on = active=="all" or i==active or (isinstance(active,tuple) and i in active)
        rows+=f'<div style="display:flex;align-items:center;gap:18px;opacity:{1 if on else .45}">{"".join(drop_svg("#fff" if on else "none",NAVY,46) for _ in range(i+1))}<div class="h" style="font-size:26px;color:{NAVY}">{nm}</div></div>'
    if active is None: rows=f'<div style="display:flex;justify-content:center">{drop_svg("#fff",NAVY,150)}</div><div></div>'
    return f'''<div style="position:absolute;left:60px;top:60px;width:560px;height:680px;background:#fff;border-radius:44px;display:flex;align-items:center;justify-content:center">{vis}</div>
<div style="position:absolute;left:650px;right:60px;top:60px;height:680px;background:{ROSE};border-radius:44px;padding:40px 30px;display:flex;flex-direction:column;justify-content:space-between">
<div class="h" style="font-size:28px;color:{NAVY};text-align:center">{lab}</div>{rows}</div>
{_text(790,title,body,"#fff",small)}{src_line(src,1188,"#fff")}'''

# C: white "age track" - product on a pink panel, navy track with 0 / 18m / 3y labels and a mint marker, navy text
def track_slide(pos,kick,vis,title,body,src="",small=""):
    ph=470 if pos is not None else 640
    labs="".join(f'<div style="position:absolute;top:70px;left:{x}%;transform:translateX(-50%);font-weight:800;font-size:24px;color:{NAVY};white-space:nowrap">{t}</div>' for x,t in ((3,"Birth"),(48,"18 months"),(95,"3 years")))
    mk=f'<div style="position:absolute;top:0;left:calc({pos}% - 24px);width:48px;height:48px;border-radius:50%;background:#fff;box-shadow:0 0 0 7px {NAVY}"></div>' if pos is not None else ""
    band='<div style="position:absolute;top:12px;left:48%;width:47%;height:24px;background:#E6B6C9;border-radius:12px"></div>'
    track=f'''<div style="position:absolute;left:90px;right:90px;top:560px;height:110px">
<div style="position:absolute;top:16px;left:0;right:0;height:16px;background:{NAVY};border-radius:8px"></div>{band}{mk}{labs}</div>''' if pos is not None else ""
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:{ph}px;background:{ROSE};border-radius:44px;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div>
<div class="h" style="position:absolute;right:90px;top:90px;background:{NAVY};color:#fff;font-size:25px;padding:10px 20px;border-radius:24px">{kick}</div>
{track}{_text(716 if pos is not None else 750,title,body,NAVY,small)}{src_line(src)}'''

# D: mint "play blocks" - white product panel, a stack of three toy blocks on the left; the top block carries the idea number
def blocks_slide(n,vis,title,body,src="",small=""):
    bl=[(ROSE,str(n),150,-5),(NAVY,"",170,4),(PINK,"",190,-2)]
    stack="".join(f'<div class="h" style="width:{w}px;height:{w}px;background:{c};border-radius:24px;margin:0 auto 12px;display:flex;align-items:center;justify-content:center;color:{NAVY};font-size:80px;transform:rotate({r}deg)">{t}</div>' for c,t,w,r in bl)
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:680px;background:#fff;border-radius:44px"></div>
<div style="position:absolute;left:90px;top:100px;width:220px">{stack}</div>
<div style="position:absolute;left:330px;right:80px;top:80px;height:640px;display:flex;align-items:center;justify-content:center;gap:24px">{vis}</div>
{_text(790,title,body,NAVY,small)}{src_line(src)}'''
