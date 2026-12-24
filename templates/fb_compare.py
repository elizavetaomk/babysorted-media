# Facebook "comparison intro" image (owner's request, 24 Dec 2026: test FB posts that open a comparison of specific products for the
# post's topic and leave the rest of the task on the site, so people click through to finish it).
# 1080x1350: kicker + title on top, 3 product cards side by side (photo, name, aggregator price, 3 short facts from the catalog),
# the price date line, then a navy "your task" box: step 1 ticked (3 to compare), steps 2-3 open (every UK shop's price, the checks),
# and a "Finish on babysorted.com" button. No baby photo, no swipe pill, no slide dots.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from extras import *
from fb_hero import shot_fb
TK='<svg viewBox="0 0 24 24" width="30" height="30"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#051F45" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def fb_compare(kicker,title,cards,price_note,steps,cta,bg,fg,card_bg,accent,source="",title_fs=64):
    """cards: [(img, img_h, name, price, [(label, value), ...]), ...] x3; steps: [done_text, open_text, open_text]"""
    def card(img,h,name,price,facts):
        rows="".join(f'<div style="padding:9px 0;border-top:2px solid rgba(5,31,69,.12)"><div style="font-size:17px;font-weight:800;letter-spacing:.05em;opacity:.55">{l.upper()}</div><div style="font-size:23px;font-weight:700;line-height:1.2;margin-top:2px">{v}</div></div>' for l,v in facts)
        return f'''<div style="flex:1;background:{card_bg};border-radius:30px;padding:18px 18px 10px;color:{NAVY};display:flex;flex-direction:column">
<div style="height:300px;display:flex;align-items:center;justify-content:center"><img src="{img}" style="max-height:{h}px;max-width:100%;object-fit:contain;{SH}"></div>
<div class="h" style="font-size:25px;line-height:1.15;height:58px;margin-top:8px">{name}</div>
<div class="h" style="font-size:50px;margin:6px 0 8px">{price}</div>{rows}</div>'''
    st="".join(f'''<div style="display:flex;align-items:center;gap:14px;padding:7px 0"><div style="flex:none;width:40px;height:40px;border-radius:12px;background:{accent if i==0 else "transparent"};box-shadow:inset 0 0 0 3px {accent};display:flex;align-items:center;justify-content:center">{TK if i==0 else ""}</div>
<div style="font-size:26px;font-weight:{800 if i else 700};opacity:{.7 if i==0 else 1};{"text-decoration:line-through;" if i==0 else ""}">{t}</div></div>''' for i,t in enumerate(steps))
    return f'''<div style="position:absolute;left:56px;right:56px;top:46px;color:{fg}"><div style="font-weight:800;font-size:26px;letter-spacing:.06em;opacity:.7">{kicker}</div>
<div class="h" style="font-size:{title_fs}px;margin-top:8px">{title}</div></div>
<div style="position:absolute;left:40px;right:40px;top:250px;display:flex;gap:16px">{"".join(card(*c) for c in cards)}</div>
<div style="position:absolute;left:56px;right:56px;top:948px;color:{fg};font-size:20px;font-weight:700;opacity:.75">{price_note}</div>
<div style="position:absolute;left:40px;right:40px;top:990px;background:{NAVY};color:#fff;border-radius:30px;padding:22px 30px;display:flex;align-items:center;gap:20px;box-shadow:0 0 0 3px {accent}">
<div style="flex:1"><div style="font-weight:800;font-size:20px;letter-spacing:.08em;color:{accent}">YOUR SHORTLIST</div>{st}</div>
<div class="h" style="flex:none;width:290px;background:{accent};color:{NAVY};border-radius:24px;padding:22px 14px;text-align:center;font-size:28px;line-height:1.15">{cta}</div></div>
<div style="position:absolute;left:56px;right:56px;bottom:84px;color:{fg};font-size:19px;font-weight:600;opacity:.7">{source}</div>
<div style="position:absolute;left:56px;right:56px;bottom:30px;display:flex;justify-content:space-between;align-items:center;color:{fg}"><div class="brand" style="font-size:34px">BabySorted</div><div style="font-weight:800;font-size:26px">babysorted.com</div></div>'''
