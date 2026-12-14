# Shared helpers for the 14-16 Dec 2026 batch: four new inner-slide layouts. Baby photos come from BABY_DIR (private library), never from this repo.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from extras import *
import dec10_lib as L10
DATE="14 Dec 2026"
pimg=L10.pimg; word=L10.word; src_line=L10.src_line; tags=L10.tags; shot_pin=L10.shot_pin; note=L10.note
LT="Source: The Lullaby Trust, the UK safer baby sleep charity"
NHS="Source: NHS"

def _text(top,title,body,col=NAVY,small="",kick=""):
    k=f'<span class="h" style="background:{ROSE};color:{NAVY};font-size:26px;padding:9px 20px;border-radius:30px">{kick}</span>' if kick else ""
    return f'''<div style="position:absolute;left:70px;right:70px;top:{top}px;color:{col}">{k}<div class="h" style="font-size:62px;margin-top:{22 if kick else 0}px">{title}</div><div class="b" style="margin-top:14px;font-size:35px">{body}</div>{note(small,col)}</div>'''

# A: navy "stair steps" - pink product panel left, pink panel right with a navy 6-step staircase; the step for this tip is white
def stair_slide(step,lab,vis,title,body,src="",small=""):
    """step: 0 = bottom ... 5 = top; None = no highlight"""
    st=""
    for i in range(6):
        on = step is not None and i==step
        st+=f'<div style="position:absolute;left:{20+i*38}px;bottom:30px;width:40px;height:{60+i*58}px;background:{"#fff" if on else NAVY};border-radius:6px 6px 0 0"></div>'
    return f'''<div style="position:absolute;left:60px;top:60px;width:640px;height:580px;background:{PINK};border-radius:44px;display:flex;align-items:center;justify-content:center">{vis}</div>
<div style="position:absolute;left:730px;right:60px;top:60px;height:580px;background:{PINK};border-radius:44px;overflow:hidden">
<div class="h" style="position:absolute;left:0;right:0;top:34px;text-align:center;color:{NAVY};font-size:30px;padding:0 14px">{lab}</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:420px">{st}</div></div>
{_text(690,title,body,"#fff",small)}{src_line(src,1188,"#fff")}'''

# B: pink "timer dial" - white dial with a big value and a navy ring, product on a deeper-pink panel, navy kicker pill
def dial_slide(val,unit,vis,title,body,src="",kick="",small=""):
    fs=150 if len(val)<=2 else (112 if len(val)<=4 else 80)
    ticks="".join(f'<div style="position:absolute;left:207px;top:12px;width:6px;height:{26 if k%3==0 else 14}px;background:{NAVY};border-radius:3px;transform-origin:3px 198px;transform:rotate({k*30}deg)"></div>' for k in range(12))
    return f'''<div style="position:absolute;left:60px;top:70px;width:420px;height:420px;border-radius:50%;background:#fff;box-shadow:inset 0 0 0 14px {NAVY}">{ticks}
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:{NAVY}"><div class="h" style="font-size:{fs}px">{val}</div><div style="font-weight:800;font-size:30px;margin-top:4px">{unit}</div></div></div>
<div style="position:absolute;left:510px;right:60px;top:60px;height:580px;background:{ROSE};border-radius:44px;display:flex;align-items:center;justify-content:center;gap:20px">{vis}</div>
<div style="position:absolute;left:60px;top:530px;width:420px;text-align:center"><span class="h" style="background:{NAVY};color:#fff;font-size:26px;padding:11px 22px;border-radius:30px;white-space:nowrap">{kick}</span></div>
{_text(690,title,body,NAVY,small)}{src_line(src)}'''

# C: white "road trip" - product on a pink panel, navy road strip with a dashed line and mint stop markers; current stop filled
def road_slide(k,n,stop,vis,title,body,src="",small=""):
    marks="".join(f'<div style="position:absolute;top:13px;left:{40+i*(860/(n-1))-20}px;width:40px;height:40px;border-radius:50%;background:{MINT if i<=k else NAVY};box-shadow:0 0 0 5px {MINT}"></div>' for i in range(n))
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:500px;background:{PINK};border-radius:44px;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div>
<div style="position:absolute;left:60px;right:60px;top:590px;height:66px;background:{NAVY};border-radius:33px">
<div style="position:absolute;left:40px;right:40px;top:31px;border-top:4px dashed rgba(255,255,255,.55)"></div>{marks}</div>
<div class="h" style="position:absolute;right:84px;top:84px;background:{NAVY};color:#fff;font-size:26px;padding:10px 20px;border-radius:24px">{stop}</div>
{_text(696,title,body,NAVY,small)}{src_line(src)}'''

# D: mint "calm card" - white card with soft deeper-pink sound-wave arcs around the product, navy pill on the card edge
def calm_slide(n,vis,title,body,src="",kick="",small=""):
    arcs="".join(f'<div style="position:absolute;left:50%;top:50%;width:{r}px;height:{r}px;margin:-{r//2}px 0 0 -{r//2}px;border-radius:50%;border:8px solid {ROSE};opacity:{op}"></div>' for r,op in ((300,.55),(430,.35),(560,.2)))
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:580px;background:#fff;border-radius:44px;overflow:hidden">{arcs}
<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div></div>
<div style="position:absolute;left:0;right:0;top:612px;display:flex;justify-content:center"><span class="h" style="background:{NAVY};color:#fff;font-size:27px;padding:12px 26px;border-radius:30px;letter-spacing:.03em">{kick or f"CALM IDEA {n}"}</span></div>
{_text(700,title,body,NAVY,small)}{src_line(src)}'''
