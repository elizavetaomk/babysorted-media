# Navy "coupon" style for Deals posts (owner's request, 11 Nov 2026), Boxing Day edition.
# Used for: #34 Boxing Day baby gear deals (Deals · All categories), Fri 25 Dec 2026, 20:00 (moved from 09:00, not approved in time). Baby-led cover, photo 83 (deals topic, not sleep; new photo 23 Dec).
# Same product and colour compared across UK shops in the BabySorted catalog (not shop "was" prices). Prices re-read 24 Dec 2026 (Axkid Minikid 4 Max dropped out: Pramworld matched £370):
#  CuddleCo Etta Nursing Chair Sea Salt Stripe: CuddleCo £349 vs Natural Baby Shower £499
#  Ickle Bubba Venus Max Double Stroller Black: Ickle Bubba £249 vs Kiddies Kingdom £349
#  Maxi-Cosi Titan Plus i-Size Authentic Black: Natural Baby Shower £167.97 vs Winstanleys Pramworld £239.95
#  Tutti Bambini Origin Wardrobe Cashmere: Tutti Bambini £360 vs Kiddies Kingdom £450
#  Joolz Hub2 Space Black: Natural Baby Shower £509.15 vs Winstanleys Pramworld £599
#  Ickle Bubba Drift Gliding Crib Ash Grey: Ickle Bubba £49 vs Kiddies Kingdom £119
# No safety claims, so no source labels (ordinary buying advice).
import sys, math; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec23_lib import *
DATE="24 Dec 2026"
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
EVENT="BOXING DAY"
CSS=css(NAVY,"#fff",ROSE,NAVY)+".t2{box-shadow:inset 0 0 0 3px #fff}"
D=[("d_etta","Kids Furniture","CuddleCo Etta Nursing Chair, Sea Salt Stripe",349.00,"CuddleCo",499.00,"Natural Baby Shower",420),
   ("d_venus","Pushchairs","Ickle Bubba Venus Max Double Stroller, Black",249.00,"Ickle Bubba",349.00,"Kiddies Kingdom",470),
   ("d_wardrobe","Kids Furniture","Tutti Bambini Origin Wardrobe, Cashmere",360.00,"Tutti Bambini",450.00,"Kiddies Kingdom",480),
   ("d_hub2","Pushchairs","Joolz Hub2 Pushchair, Space Black",509.15,"Natural Baby Shower",599.00,"Winstanleys Pramworld",470),
   ("d_titan","Car Seats","Maxi-Cosi Titan Plus i-Size, Authentic Black",167.97,"Natural Baby Shower",239.95,"Winstanleys Pramworld",440),
   ("d_drift","Kids Furniture","Ickle Bubba Drift Gliding Crib, Ash Grey",49.00,"Ickle Bubba",119.00,"Kiddies Kingdom",400)]
IM={k:b(k+".png",900) for k,*_ in D}
gbp=lambda v: f"£{v:,.2f}".replace(".00","")
MAX=max(d[5]-d[3] for d in D)
def burst(x,y,s,top,big,fs=48,rot=-10):
    pts=[]
    for i in range(32):
        r=50 if i%2==0 else 42; a=math.pi*2*i/32
        pts.append(f"{50+r*math.cos(a):.1f},{50+r*math.sin(a):.1f}")
    return f'''<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({rot}deg);z-index:3"><svg width="{s}" height="{s}" viewBox="0 0 100 100" style="position:absolute;inset:0;filter:drop-shadow(0 10px 14px rgba(0,0,0,.25))"><polygon points="{' '.join(pts)}" fill="{ROSE}"/></svg>
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:{NAVY}"><div style="font-weight:800;font-size:{int(fs*.5)}px;letter-spacing:.08em">{top}</div><div class="h" style="font-size:{fs}px">{big}</div></div></div>'''
def ribbon(text=EVENT,x=-60,y=58,w=420):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;background:{ROSE};color:{NAVY};text-align:center;font-weight:900;font-size:30px;letter-spacing:.12em;padding:12px 0;transform:rotate(-8deg);z-index:4;box-shadow:0 8px 14px rgba(0,0,0,.25)">{text}</div>'
def coupon(x,y,w,h,split,inner_top,inner_bottom,notch_bg=NAVY):
    return f'''<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:34px;color:{NAVY};overflow:hidden">
<div style="position:absolute;left:0;right:0;top:0;height:{split}px">{inner_top}</div>
<div style="position:absolute;left:44px;right:44px;top:{split}px;border-top:5px dashed {NAVY};opacity:.25"></div>
<div style="position:absolute;left:0;right:0;top:{split}px;bottom:0">{inner_bottom}</div>
<div style="position:absolute;left:-30px;top:{split-30}px;width:60px;height:60px;border-radius:50%;background:{notch_bg}"></div>
<div style="position:absolute;right:-30px;top:{split-30}px;width:60px;height:60px;border-radius:50%;background:{notch_bg}"></div></div>'''
foot_note=lambda t: f'<div style="position:absolute;left:70px;right:70px;top:1200px;font-size:23px;font-weight:600;color:{ROSE}">{t}</div>'
def deal(i,k,cat,name,lo,ls,hi,hs,h):
    top=f'''<div style="position:absolute;left:40px;top:34px;font-weight:800;font-size:24px;letter-spacing:.06em;opacity:.6">GAP {i} OF 6 · {cat.upper()}</div>
<div style="position:absolute;inset:60px 0 20px;display:flex;align-items:center;justify-content:center"><img src="{IM[k]}" style="height:{h}px;max-width:76%;object-fit:contain;{SH}"></div>'''
    bot=f'''<div style="position:absolute;left:44px;right:44px;top:34px"><div class="h" style="font-size:44px">{name}</div>
<div style="display:flex;align-items:flex-end;gap:28px;margin-top:20px"><div><div style="font-weight:800;font-size:21px;letter-spacing:.06em;opacity:.6">LOWEST PRICE</div><div class="h" style="font-size:82px;line-height:1">{gbp(lo)}</div><div style="font-size:24px;font-weight:700;margin-top:4px">at {ls}</div></div>
<div style="padding-bottom:4px"><div style="font-weight:800;font-size:21px;letter-spacing:.06em;opacity:.5">ANOTHER SHOP</div><div class="h" style="font-size:44px;opacity:.5;text-decoration:line-through;text-decoration-thickness:4px">{gbp(hi)}</div><div style="font-size:22px;font-weight:600;opacity:.6">at {hs}</div></div></div></div>'''
    return coupon(50,70,980,1110,660,top,bot)+burst(770,10,270,"GAP",gbp(hi-lo),48)+foot_note(f"Prices on BabySorted, {DATE}. Prices can change.")
PH=83
cover=hero_cover(baby(PH,1080,800,.45,.38,1.15),'<div class="tags"><span class="tag t1">Deals</span><span class="tag t2">All categories</span></div>',
  f"Same product, up to {gbp(MAX)} apart","Know the real price before the Boxing Day sales start.",None,0,card=NAVY,fg="#fff",pill_bg=ROSE,pill_fg=NAVY,pill="Swipe for the gaps",title_fs=74)+ribbon(x=-70,y=60,w=460)+burst(770,470,260,"UP TO",gbp(MAX),48,-8)
s2=f'''<div style="position:absolute;left:70px;right:70px;top:170px"><div class="kick" style="color:{ROSE};opacity:1">BEFORE BOXING DAY</div><div class="h" style="font-size:76px;margin-top:10px">A “was” price isn’t proof of a saving</div>
<div class="b" style="margin-top:30px;font-size:38px">The best check is simple: what does the same item, in the same colour, cost at other UK shops right now?</div></div>
<div style="position:absolute;left:50px;right:50px;top:600px;background:#fff;color:{NAVY};border-radius:34px;padding:36px 44px">
<div style="font-weight:800;font-size:24px;letter-spacing:.06em;opacity:.6">ON BABYSORTED, {DATE.upper()}</div>
<div class="h" style="font-size:52px;margin-top:10px">6 items with a gap of {gbp(min(d[5]-d[3] for d in D))} to {gbp(MAX)} between shops</div>
<div style="font-size:28px;font-weight:600;opacity:.75;margin-top:12px">Swipe to see them, then check again on Boxing Day.</div></div>'''+ribbon()
T=[("Note today’s lowest price","Then you’ll know if a Boxing Day price is really lower."),("Same version, same colour","“Plus”, “Pro” or “Max” can be a different product."),("Check what’s in the box","A carrycot, base or mattress can be extra."),("Check delivery and returns","A cheaper price can cost more to send back.")]
tt="".join(f'''<div style="display:flex;gap:22px;padding:22px 0;border-top:{"0" if i==0 else f"4px dashed {ROSE}"}"><div class="h" style="flex:none;width:58px;height:58px;border-radius:50%;background:{ROSE};color:{NAVY};font-size:30px;display:flex;align-items:center;justify-content:center">{i+1}</div><div><div class="h" style="font-size:40px">{a}</div><div style="font-size:30px;font-weight:500;line-height:1.3;margin-top:6px">{c}</div></div></div>''' for i,(a,c) in enumerate(T))
s9=f'''<div style="position:absolute;left:70px;right:70px;top:180px"><div class="kick" style="color:{ROSE};opacity:1">IN THE SALES</div><div class="h" style="font-size:76px;margin-top:8px">4 checks so a deal stays a deal</div></div>
<div style="position:absolute;left:50px;right:50px;top:440px;background:#fff;color:{NAVY};border-radius:34px;padding:14px 44px 18px">{tt}</div>'''+ribbon()
s10=hero_last(baby(PH,1080,760,.45,.38,1.15),"Compare prices before you buy","See every UK shop’s price for the same product in one place.",ROSE,fg="#fff")+ribbon(x=-70,y=60,w=460)
render(ROOT+"/out/h",[cover,s2]+[deal(i+1,*d) for i,d in enumerate(D)]+[s9,s10],"",CSS,"#fff")
pp=pin_product("BOXING DAY BABY DEALS UK",f"Same baby gear, up to {gbp(MAX)} apart",IM["d_etta"],470,"£349",f"Price on BabySorted, {DATE}",
  ["Etta nursing chair: £150 apart","Venus Max double: £100 apart","Origin wardrobe: £90 apart"],
  "+3 more price gaps and 4 sale checks","Compare baby gear prices at babysorted.com",
  f"Lowest vs highest price for the same item at UK shops. Prices on BabySorted, {DATE}. Prices can change.",NAVY,"#fff","#fff",ROSE,NAVY,title_fs=74)
shot_pin(ROOT+"/out/h_pp",css(NAVY,"#fff",ROSE,NAVY),pp)
ff=fb_hero(baby(PH,1080,630,.45,.38,1.15),pin_tags("Deals","All categories"),f"Same product, up to {gbp(MAX)} apart",
 ["Etta nursing chair: £150","Venus Max double: £100","Origin wardrobe: £90","Joolz Hub2: £89.85","Titan Plus i-Size: £71.98","Drift gliding crib: £70"],
 IM["d_etta"],200,NAVY,"#fff",ROSE,NAVY,f"Gap between the lowest and highest UK shop price for the same item. Prices on BabySorted, {DATE}.","Compare prices at babysorted.com",line="#1d3a63",title_fs=56)
shot_fb(ROOT+"/out/h",css(NAVY,"#fff",ROSE,NAVY),ff)
