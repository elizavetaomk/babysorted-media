# "Don't buy it yet! Compare first." clickable ad format (owner's idea, 28 Dec 2026). SAMPLE, not approved yet.
# Owner's answers 28 Dec: Instagram post + Reel, Facebook, Pinterest; ONE product with every shop's price (same product_group_key,
# same colour, in stock); click goes to that product on the site; an extra post, 1 a day.
# Outputs: ad_post.jpg (1080x1350, IG post + FB), ad_pin.jpg (1000x1500), 3 Reel frames (1080x1350) for make_reel.
# Pick super popular, instantly recognisable products only (owner, 28 Dec 2026: "not a backpack nobody needs"): Doona, Cybex Cloud T,
# iCandy Peach, Bugaboo Fox, Joie i-Spin, Stokke, Tommee Tippee and the like, at 2+ shops with a real gap.
# Sample product: Cybex Cloud T i-Size, Sepia Black (seat only, not Plus). Prices read 28 Dec 2026: Kiddies Kingdom £149,
# Natural Baby Shower £165, Mamas & Papas £199.95, Winstanleys Pramworld £199.95. The catalog splits it into two product_group_keys
# ("cybex cloud t isize - sepia black" and "cybex cloud t isize rotating baby - sepia black"): same seat, checked by name. Buying advice only, no source label. Click target: babysorted.com/catalog?q=<product name> (the
# product-details page currently redirects to /catalog, so the search link is the working way to land on this product).
import sys,os; sys.path.insert(0,__file__.rsplit('/',1)[0])
from price_check import *
from dec10_lib import shot_pin
DATE="28 Dec 2026"
ADS={
 "cloudt":dict(cut="x_cloudt.png",name="Cybex Cloud T i-Size, Sepia Black",what="car seat",hook="Don’t buy a Cybex Cloud T until you’ve seen this.",
   shops=[("Kiddies Kingdom",149.00),("Natural Baby Shower",165.00),("Mamas &amp; Papas",199.95),("Winstanleys Pramworld",199.95)]),
 # Stokke Snoozi Bassinet Graphite Grey, read 28 Dec 2026: Winstanleys Pramworld £144.95, Natural Baby Shower £290 (same group key).
 "snoozi":dict(cut="x_snoozi.png",name="Stokke Snoozi Bassinet, Graphite Grey",what="bassinet",hook="Don’t buy a Stokke Snoozi until you’ve seen this.",
   shops=[("Winstanleys Pramworld",144.95),("Natural Baby Shower",290.00)]),
 # Doona i Car Seat & Stroller Desert Green, read 28 Dec 2026: Mamas & Papas £319 (not grouped in the catalog, same name), Doona £359,
 # CuddleCo £399. Winstanleys' listing adds a free seat protector, so it is left out.
 "doonai":dict(cut="x_doonai.png",name="Doona i Car Seat &amp; Stroller, Desert Green",what="Doona",hook="Don’t buy a Doona i until you’ve seen this.",
   shops=[("Mamas &amp; Papas",319.00),("Doona",359.00),("CuddleCo",399.00)]),
 # Bugaboo Stardust Travel Cot Desert Taupe, read 30 Dec 2026: Samuel Johnston £172 ("1-Second Pop-Up Travel Cot 0-2 Years, Desert Taupe"),
 # Kiddies Kingdom £191, Natural Baby Shower £225, Winstanleys Pramworld £225. Checked by name (catalog groups only KK and NBS).
 "stardust":dict(cut="x_stardust.png",name="Bugaboo Stardust Travel Cot, Desert Taupe",what="travel cot",hook="Don’t buy a Bugaboo Stardust until you’ve seen this.",
   shops=[("Samuel Johnston",172.00),("Kiddies Kingdom",191.00),("Natural Baby Shower",225.00),("Winstanleys Pramworld",225.00)]),
 # Tommee Tippee Single Electric Breast Pump, read 30 Dec 2026: Samuel Johnston £64.99, Mamas & Papas £99.99 (same group key).
 # M&P's bundle with extra bottles (£119.98) is a different product and is left out.
 "ttpump":dict(cut="x_pump.png",name="Tommee Tippee Single Electric Breast Pump",what="breast pump",hook="Don’t buy a Tommee Tippee breast pump until you’ve seen this.",
   shops=[("Samuel Johnston",64.99),("Mamas &amp; Papas",99.99)]),
 # Owlet Dream Sock Mint, read 1 Jan 2027: Samuel Johnston £206.52, Natural Baby Shower £299, Kiddies Kingdom £299 (checked by name; the
 # Dream Duo bundle with a camera is a different product and is left out). Price ad only, no health claims.
 "owlet":dict(cut="x_owlet.png",name="Owlet Dream Sock, Mint",what="Owlet Dream Sock",hook="Don’t buy an Owlet Dream Sock until you’ve seen this.",
   shops=[("Samuel Johnston",206.52),("Natural Baby Shower",299.00),("Kiddies Kingdom",299.00)]),
 # UPPAbaby Cruz V3 Pushchair Jake, read 1 Jan 2027: Natural Baby Shower £500, Winstanleys Pramworld £559.95, Kiddies Kingdom £749.99
 # (checked by name; Pramworld's bundles with a car seat or infant cover are left out).
 "cruz":dict(cut="x_cruz.png",name="UPPAbaby Cruz V3 Pushchair, Jake",what="pushchair",hook="Don’t buy an UPPAbaby Cruz V3 until you’ve seen this.",
   shops=[("Natural Baby Shower",500.00),("Winstanleys Pramworld",559.95),("Kiddies Kingdom",749.99)]),
 # Stokke YOYO 5 Stroller Black (stroller only), read 1 Jan 2027: Natural Baby Shower £384, Winstanleys Pramworld £429 (checked by name;
 # packs with a bassinet or newborn pack are left out).
 "yoyo":dict(cut="x_yoyo.png",name="Stokke YOYO 5 Stroller, Black",what="pushchair",hook="Don’t buy a Stokke YOYO 5 until you’ve seen this.",
   shops=[("Natural Baby Shower",384.00),("Winstanleys Pramworld",429.00)]),
}
KEY=os.environ.get("AD","cloudt"); DATE=os.environ.get("AD_DATE",DATE)
P=dict(ADS[KEY]); P["img"]=b(P["cut"],900); EX=(4-len(P["shops"]))*58
def rows(shops,fs=34,show=True):
    shops=sorted(shops,key=lambda t:t[1])
    out=""
    for i,(s,p) in enumerate(shops):
        best=i==0
        price=(f'<div class="h" style="font-size:{fs+10}px">{gbp(p)}</div>' if best else
               f'<div class="h" style="font-size:{fs+4}px;opacity:.5;text-decoration:line-through;text-decoration-thickness:4px">{gbp(p)}</div>')
        if not show: price=f'<div class="h" style="font-size:{fs+4}px;letter-spacing:.1em;opacity:.35">£???</div>'
        out+=f'''<div style="display:flex;align-items:center;justify-content:space-between;padding:14px 24px;border-radius:22px;margin-top:10px;background:{MINT if (best and show) else "#fff"};box-shadow:{"0 0 0 4px "+NAVY if (best and show) else "inset 0 0 0 2px rgba(5,31,69,.12)"}">
<div style="display:flex;align-items:center;gap:12px">{('<div style="width:38px;height:38px;border-radius:50%;background:'+NAVY+';display:flex;align-items:center;justify-content:center">'+TICK.format(s=26,c="#fff")+'</div>') if (best and show) else '<div style="width:38px"></div>'}<div class="h" style="font-size:{fs}px">{s}</div></div>
<div style="display:flex;align-items:center;gap:12px">{('<div style="background:'+NAVY+';color:#fff;font-weight:800;font-size:19px;padding:6px 12px;border-radius:12px;letter-spacing:.05em">LOWEST</div>') if (best and show) else ''}{price}</div></div>'''
    return out
def headline(top=50,fs=104):
    return f'''<div style="position:absolute;left:56px;right:56px;top:{top}px;color:{NAVY}">
<div class="h" style="font-size:{fs}px;letter-spacing:-.045em">Don’t buy it yet!</div>
<div style="display:inline-block;margin-top:10px;background:{NAVY};color:#fff;font-weight:800;font-size:40px;padding:8px 22px;border-radius:16px;transform:rotate(-2deg)">Compare first.</div></div>'''
def cta(bottom=70,txt="Compare every UK shop’s price at babysorted.com"):
    return f'''<div style="position:absolute;left:40px;right:40px;bottom:{bottom}px;background:{NAVY};color:#fff;border-radius:26px;padding:22px 26px;display:flex;align-items:center;justify-content:center;gap:16px" class="h"><span style="font-size:32px">{txt}</span><span style="font-size:40px">→</span></div>
<div style="position:absolute;left:56px;right:56px;bottom:22px;display:flex;justify-content:space-between;color:{NAVY};font-size:22px;font-weight:800"><div>BabySorted</div><div>babysorted.com</div></div>'''
def card(top,h,img_h,show=True,gap=True,bx=790):
    lo=min(p for _,p in P["shops"]); hi=max(p for _,p in P["shops"])
    return f'''<div style="position:absolute;left:40px;right:40px;top:{top}px;height:{h}px;background:#fff;border-radius:40px;color:{NAVY};padding:24px 30px">
<div style="height:{img_h+10}px;display:flex;align-items:center;justify-content:center"><img src="{P["img"]}" style="max-height:{img_h}px;max-width:80%;object-fit:contain;{SH}"></div>
<div class="h" style="font-size:32px;text-align:center;margin:4px 0 6px">{P["name"]}</div>{rows(P["shops"],show=show)}
<div style="font-size:19px;font-weight:700;opacity:.6;margin-top:12px">Same product and colour at {len(P["shops"])} UK shops. Prices on BabySorted, {DATE}. Prices can change.</div></div>
{burst(bx,top-60,240,"SAVE",gbp(hi-lo),46,-8) if gap and show else ""}'''
POST=headline()+card(300,830,330+EX)+cta()
FR1=headline(70,130)+card(340,820,330+EX,show=False,gap=False)+cta(70,f"Same {P['what']}. {len(P['shops'])} UK shops. Guess the gap?")
FR3=f'''<div style="position:absolute;left:56px;right:56px;top:200px;color:{NAVY};text-align:center"><div class="h" style="font-size:96px">Same {P["what"]}.<br>{gbp(max(p for _,p in P["shops"])-min(p for _,p in P["shops"]))} less.</div>
<div style="font-size:38px;font-weight:600;margin-top:24px;opacity:.8">We check every UK shop’s price for the same product, so you don’t have to.</div></div>
<div style="position:absolute;left:0;right:0;top:640px;display:flex;justify-content:center"><img src="{P["img"]}" style="height:400px;{SH}"></div>'''+cta(70,"Compare UK prices first at babysorted.com")
CSS=css(PINK,NAVY,NAVY,"#fff")
out=ROOT+"/out/ad_"+KEY; os.makedirs(out,exist_ok=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport=dict(width=1080,height=1350))
    for n,body in [("ad_post",POST),("frame_1",FR1),("frame_2",POST),("frame_3",FR3)]:
        pg.set_content(f"<html><head><style>{CSS}</style></head><body>{body}</body></html>"); pg.wait_for_timeout(300); pg.screenshot(path=f"{out}/{n}.png")
    br.close()
PIN=headline(60,110).replace("Don’t buy it yet!","Don’t buy it yet!")+card(330,960,420+EX,bx=720)+cta(80)
shot_pin(out+"/pin",css(PINK,NAVY,NAVY,"#fff",1000,1500),PIN)

from reel_from_slides import make_reel
fr=make_reel(out+"/reel.mp4",[out+"/frame_1.png",out+"/frame_2.png",out+"/frame_3.png"],P["hook"],"#F1D3DF","#051F45",[2.4,3.4,2.6])
Image.open(fr[0]).convert("RGB").save(out+"/reel_cover.jpg",quality=90)
