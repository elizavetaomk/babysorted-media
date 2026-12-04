# Shared helpers for the 4-7 Dec 2026 batch (six new inner-slide layouts). Baby photos come from BABY_DIR (private library), never from this repo.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from extras import *
DATE="4 Dec 2026"
def pimg(s,h,mw=880): return f'<img src="{s}" style="height:{h}px;max-width:{mw}px;object-fit:contain;{SH}">'
def word(a,c,fs=150,col=NAVY): return f'<div style="text-align:center;color:{col}"><div class="h" style="font-size:{fs}px">{a}</div><div style="font-weight:700;font-size:34px;opacity:.75;margin-top:8px">{c}</div></div>'
def src_line(t,top=1188,col=NAVY): return f'<div style="position:absolute;left:70px;right:70px;top:{top}px;font-size:23px;font-weight:700;opacity:.75;color:{col}">{t}</div>' if t else ""
def tags(a,b,bg1=NAVY,fg1="#fff",bg2="#fff"): return f'<div class="tags"><span class="tag t1" style="background:{bg1};color:{fg1}">{a}</span><span class="tag t2" style="background:{bg2};box-shadow:none;color:{NAVY}">{b}</span></div>'

# A: pink "label check" - white panel with a navy approval stamp in the corner, navy kicker pill
def a_slide(n,tot,vis,title,body,stamp="R129",src=""):
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:580px;background:#fff;border-radius:44px;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div>
<div style="position:absolute;right:92px;top:92px;width:150px;height:150px;border-radius:50%;border:7px solid {NAVY};display:flex;align-items:center;justify-content:center;transform:rotate(-12deg);background:{PINK}"><div class="h" style="font-size:{44 if len(stamp)<5 else 32}px;color:{NAVY}">{stamp}</div></div>
<div style="position:absolute;left:70px;right:70px;top:680px"><span class="h" style="background:{NAVY};color:#fff;font-size:28px;padding:10px 22px;border-radius:30px">CHECK {n} OF {tot}</span>
<div class="h" style="font-size:66px;margin-top:26px">{title}</div><div class="b" style="margin-top:16px;font-size:37px">{body}</div></div>{src_line(src)}'''

# B: mint "trip card" - product stands on mint, white text card below with a luggage-tag kicker
def b_slide(kick,vis,title,body,src="",price=""):
    pr=f'<div style="margin-top:14px;font-size:24px;font-weight:700;opacity:.7">{price}</div>' if price else ""
    return f'''<div style="position:absolute;left:0;right:0;top:40px;height:600px;display:flex;align-items:center;justify-content:center;gap:40px">{vis}</div>
<div style="position:absolute;left:50px;right:50px;top:650px;height:560px;background:#fff;border-radius:44px"></div>
<div style="position:absolute;left:96px;top:622px;display:flex;align-items:center;background:{NAVY};color:#fff;border-radius:14px 30px 30px 14px;padding:10px 26px 10px 18px;font-weight:800;font-size:27px;letter-spacing:.04em"><span style="width:16px;height:16px;border-radius:50%;background:{MINT};margin-right:14px"></span>{kick}</div>
<div style="position:absolute;left:96px;right:96px;top:700px"><div class="h" style="font-size:64px">{title}</div><div class="b" style="margin-top:14px;font-size:36px">{body}</div>{pr}</div>{src_line(src,1160)}'''

# C: navy "shape card" - white product panel on the left, big mint shape number on the right, white text
def c_slide(num,lab,vis,title,body,src="",price=""):
    pr=f'<div style="margin-top:14px;font-size:24px;font-weight:700;opacity:.75">{price}</div>' if price else ""
    return f'''<div style="position:absolute;left:60px;top:60px;width:640px;height:580px;background:{PINK};border-radius:44px;display:flex;align-items:center;justify-content:center">{vis}</div>
<div style="position:absolute;left:730px;right:60px;top:60px;height:580px;background:{ROSE};border-radius:44px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:{NAVY}"><div class="h" style="font-size:170px">{num}</div><div class="h" style="font-size:32px;text-align:center;margin-top:6px;padding:0 16px">{lab}</div></div>
<div style="position:absolute;left:70px;right:70px;top:690px;color:#fff"><div class="h" style="font-size:64px">{title}</div><div class="b" style="margin-top:16px;font-size:36px">{body}</div>{pr}</div>{src_line(src,1188,"#fff")}'''

# D: white "soft circle" - big pink circle behind the product, deeper-pink rule pill
def d_slide(n,vis,title,body,src="",kick=None):
    k=kick or f"RULE {n}"
    return f'''<div style="position:absolute;left:190px;top:40px;width:700px;height:700px;border-radius:50%;background:{PINK}"></div>
<div style="position:absolute;left:0;right:0;top:80px;height:600px;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div>
<div style="position:absolute;left:70px;right:70px;top:760px"><span class="h" style="background:{ROSE};color:{NAVY};font-size:28px;padding:10px 22px;border-radius:30px">{k}</span>
<div class="h" style="font-size:62px;margin-top:24px">{title}</div><div class="b" style="margin-top:14px;font-size:35px">{body}</div></div>{src_line(src,1192)}'''

# E: pink "height ruler" - navy cm ruler on the left, product on a white panel, height range badge
def ruler(hi):
    t="".join(f'<div style="position:absolute;right:0;top:{k*25}px;width:{44 if k%4==0 else 22}px;height:4px;background:#fff;opacity:.9"></div>' for k in range(23))
    mark=f'<div style="position:absolute;left:-4px;right:-4px;top:{hi}px;height:8px;background:{MINT};border-radius:4px"></div>' if hi is not None else ""
    return f'<div style="position:absolute;left:60px;top:60px;width:110px;height:580px;background:{NAVY};border-radius:30px;overflow:hidden"><div style="position:absolute;left:0;right:20px;top:10px;bottom:10px">{t}{mark}</div></div>'
def e_slide(kick,vis,title,body,badge="",hi=None,src=""):
    bd=f'<div class="h" style="position:absolute;right:84px;top:84px;background:{NAVY};color:#fff;font-size:32px;padding:12px 22px;border-radius:24px">{badge}</div>' if badge else ""
    return f'''{ruler(hi)}<div style="position:absolute;left:190px;right:60px;top:60px;height:580px;background:#fff;border-radius:44px;display:flex;align-items:center;justify-content:center;gap:24px">{vis}</div>{bd}
<div style="position:absolute;left:70px;right:70px;top:686px"><div class="kick">{kick}</div><div class="h" style="font-size:64px;margin-top:12px">{title}</div><div class="b" style="margin-top:14px;font-size:36px">{body}</div></div>{src_line(src)}'''

# F: deeper-pink "two routes" - chips for Spare base / Second seat / Their car, product on white panel
ROUTES=["Spare base","Second seat","Their car"]
def f_slide(k,vis,title,body,src="",price=""):
    chips="".join(f'<div style="flex:1;text-align:center;padding:14px 6px;border-radius:30px;font-weight:800;font-size:28px;background:{NAVY if i==k else "#fff"};color:{"#fff" if i==k else NAVY};opacity:{1 if i==k or k<0 else .6}">{s}</div>' for i,s in enumerate(ROUTES))
    pr=f'<div style="margin-top:14px;font-size:24px;font-weight:700;opacity:.75">{price}</div>' if price else ""
    return f'''<div style="position:absolute;left:60px;right:60px;top:56px;display:flex;gap:12px">{chips}</div>
<div style="position:absolute;left:60px;right:60px;top:146px;height:500px;background:#fff;border-radius:44px;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div>
<div style="position:absolute;left:70px;right:70px;top:690px"><div class="h" style="font-size:64px">{title}</div><div class="b" style="margin-top:14px;font-size:36px">{body}</div>{pr}</div>{src_line(src)}'''
