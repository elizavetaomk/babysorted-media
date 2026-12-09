# Shared helpers for the 9-11 Dec 2026 batch (four new inner-slide layouts). Baby photos come from BABY_DIR (private library), never from this repo.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from extras import *
DATE="9 Dec 2026"
def pimg(s,h,mw=880): return f'<img src="{s}" style="height:{h}px;max-width:{mw}px;object-fit:contain;{SH}">'
def word(a,c,fs=150,col=NAVY): return f'<div style="text-align:center;color:{col}"><div class="h" style="font-size:{fs}px">{a}</div><div style="font-weight:700;font-size:34px;opacity:.75;margin-top:8px">{c}</div></div>'
def src_line(t,top=1188,col=NAVY): return f'<div style="position:absolute;left:70px;right:70px;top:{top}px;font-size:23px;font-weight:700;opacity:.75;color:{col}">{t}</div>' if t else ""
def tags(a,b,bg1=NAVY,fg1="#fff",bg2="#fff"): return f'<div class="tags"><span class="tag t1" style="background:{bg1};color:{fg1}">{a}</span><span class="tag t2" style="background:{bg2};box-shadow:none;color:{NAVY}">{b}</span></div>'
def note(t,col=NAVY): return f'<div style="margin-top:14px;font-size:24px;font-weight:700;opacity:.75;color:{col}">{t}</div>' if t else ""

# A: navy "screen check" - white monitor-style screen panel with a mint live dot and CHECK n/tot, white text below
def a_slide(n,tot,vis,title,body,src="",small=""):
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:590px;background:#fff;border-radius:44px;border:14px solid {ROSE};display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div>
<div style="position:absolute;left:100px;top:96px;display:flex;align-items:center;gap:12px;background:{NAVY};color:#fff;border-radius:26px;padding:10px 20px;font-weight:800;font-size:26px;letter-spacing:.04em"><span style="width:18px;height:18px;border-radius:50%;background:{MINT}"></span>CHECK {n} OF {tot}</div>
<div style="position:absolute;left:70px;right:70px;top:700px;color:#fff"><div class="h" style="font-size:64px">{title}</div><div class="b" style="margin-top:16px;font-size:36px">{body}</div>{note(small,"#fff")}</div>{src_line(src,1188,"#fff")}'''

# B: mint "arch" - pink arch panel behind the product, navy number disc, navy text below on mint
def b_slide(n,vis,title,body,src="",small="",kick=""):
    k=f'<div class="kick" style="margin-bottom:10px">{kick}</div>' if kick else ""
    return f'''<div style="position:absolute;left:150px;right:150px;top:50px;height:620px;background:{PINK};border-radius:390px 390px 40px 40px;display:flex;align-items:flex-end;justify-content:center;padding-bottom:40px">{vis}</div>
<div class="h" style="position:absolute;left:96px;top:70px;width:130px;height:130px;border-radius:50%;background:{NAVY};color:#fff;font-size:64px;display:flex;align-items:center;justify-content:center">{n}</div>
<div style="position:absolute;left:70px;right:70px;top:706px">{k}<div class="h" style="font-size:62px">{title}</div><div class="b" style="margin-top:14px;font-size:35px">{body}</div>{note(small)}</div>{src_line(src,1192)}'''

# C: pink "bag pocket" - white card with a dashed stitch line, navy zip-pull tab "POCKET n", navy text
def c_slide(n,vis,title,body,src="",small="",tab=None):
    t=tab or f"POCKET {n}"
    return f'''<div style="position:absolute;left:60px;right:60px;top:70px;height:580px;background:#fff;border-radius:44px"></div>
<div style="position:absolute;left:80px;right:80px;top:90px;height:540px;border:4px dashed {ROSE};border-radius:32px;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div>
<div style="position:absolute;left:0;right:0;top:40px;display:flex;justify-content:center"><div style="display:flex;align-items:center;gap:14px;background:{NAVY};color:#fff;border-radius:30px;padding:12px 28px;font-weight:800;font-size:28px;letter-spacing:.05em"><span style="width:14px;height:34px;border-radius:7px;background:{PINK}"></span>{t}</div></div>
<div style="position:absolute;left:70px;right:70px;top:692px"><div class="h" style="font-size:64px">{title}</div><div class="b" style="margin-top:14px;font-size:36px">{body}</div>{note(small)}</div>{src_line(src)}'''

# D: white "packing list" - navy strip of tick circles (packed so far), product on a pink panel, navy text
def d_slide(n,tot,vis,title,body,src="",small="",kick=""):
    ticks="".join(f'<div style="width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:30px;background:{MINT if i<n else "transparent"};color:{NAVY};box-shadow:inset 0 0 0 4px {MINT}">{"✓" if i<n else ""}</div>' for i in range(tot))
    k=f'<div class="kick" style="margin-bottom:10px">{kick}</div>' if kick else ""
    return f'''<div style="position:absolute;left:60px;top:60px;width:120px;height:590px;background:{NAVY};border-radius:40px;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly">{ticks}</div>
<div style="position:absolute;left:210px;right:60px;top:60px;height:590px;background:{PINK};border-radius:44px;display:flex;align-items:center;justify-content:center;gap:24px">{vis}</div>
<div style="position:absolute;left:70px;right:70px;top:696px">{k}<div class="h" style="font-size:64px">{title}</div><div class="b" style="margin-top:14px;font-size:36px">{body}</div>{note(small)}</div>{src_line(src)}'''

def shot_pin(out,CSS,body):
    os.makedirs(out,exist_ok=True)
    with sync_playwright() as p:
        br=p.chromium.launch(); pg=br.new_page(viewport=dict(width=1000,height=1500),device_scale_factor=2)
        pg.set_content(f"<html><head><style>{CSS.replace('width:1080px;height:1350px','width:1000px;height:1500px')}</style></head><body>{body}</body></html>"); pg.wait_for_timeout(350)
        pg.screenshot(path=f"{out}/pin.png"); br.close()
    Image.open(f"{out}/pin.png").resize((667,1000)).save(f"{out}/pinp.png")
