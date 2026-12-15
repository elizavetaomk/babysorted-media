# Product-led Pinterest pin (owner's decision, 15 Dec 2026: 2-week test 16-30 Dec on MAIN post pins; lunchtime pins stay photo-led).
# Why: pins became photo-led on 9 Nov and average impressions fell from ~60 to ~10 per pin, with 0 outbound clicks ever.
# Layout 1000x1500: search-style headline on top, the product big on a rounded panel with a price tag (aggregator price + date),
# only 3 key points, then a "teaser" strip that sends people to the site for the rest and for prices. No baby photo.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from extras import *
import dec10_lib as L10
def pin_product(kicker,title,prod,prod_h,price,price_note,items,more,cta,source,bg,fg,panel,accent,acc_fg,title_fs=78):
    rows="".join(f'<div style="display:flex;align-items:center;gap:20px;padding:12px 0"><div class="h" style="flex:none;width:58px;height:58px;border-radius:50%;background:{accent};color:{acc_fg};font-size:30px;display:flex;align-items:center;justify-content:center">{i+1}</div><div class="h" style="font-size:38px;line-height:1.12">{t}</div></div>' for i,t in enumerate(items))
    tag=(f'<div style="position:absolute;right:30px;top:30px;background:{NAVY};color:#fff;border-radius:26px;padding:16px 24px;text-align:center">'
         f'<div class="h" style="font-size:46px">{price}</div><div style="font-size:19px;font-weight:700;opacity:.85;margin-top:4px">{price_note}</div></div>') if price else ""
    return f'''<div style="position:absolute;left:56px;right:56px;top:50px;color:{fg}">
<div style="font-weight:800;font-size:26px;letter-spacing:.06em;opacity:.7">{kicker}</div>
<div class="h" style="font-size:{title_fs}px;margin-top:10px">{title}</div></div>
<div style="position:absolute;left:56px;right:56px;top:300px;height:590px;background:{panel};border-radius:44px;display:flex;align-items:center;justify-content:center">
<img src="{prod}" style="height:{prod_h}px;max-width:820px;object-fit:contain;{SH}">{tag}</div>
<div style="position:absolute;left:56px;right:56px;top:905px;color:{fg}">{rows}</div>
<div style="position:absolute;left:56px;right:56px;top:1185px;background:{accent};color:{acc_fg};border-radius:30px;padding:22px 30px">
<div class="h" style="font-size:36px">{more}</div><div style="font-weight:700;font-size:26px;margin-top:6px;opacity:.9">{cta}</div></div>
<div style="position:absolute;left:56px;right:56px;bottom:96px;color:{fg};font-size:21px;font-weight:600;opacity:.75">{source}</div>
<div style="position:absolute;left:56px;right:56px;bottom:36px;display:flex;justify-content:space-between;align-items:center;color:{fg}"><div class="brand" style="font-size:34px">BabySorted</div><div style="font-weight:800;font-size:26px">babysorted.com</div></div>'''
