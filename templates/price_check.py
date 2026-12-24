# Price-check posts (owner's decision, 24 Dec 2026): alternate with informative posts. The SAME product, same colour, at 2+ UK shops in
# our catalog, each shop's price, the dearer one struck through, the gap on a starburst. Navy coupon style (as boxing_coupons_navy.py),
# no event ribbon unless there is a real sale event. Photo-led cover. Also: fb_shops(), the Facebook "one product, every shop" image
# (owner chose this format on 24 Dec 2026; send as a sample until she approves it).
import sys, math; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec23_lib import *
gbp=lambda v: f"£{v:,.2f}".replace(".00","")
def burst(x,y,s,top,big,fs=48,rot=-10):
    pts=[]
    for i in range(32):
        r=50 if i%2==0 else 42; a=math.pi*2*i/32
        pts.append(f"{50+r*math.cos(a):.1f},{50+r*math.sin(a):.1f}")
    return f'''<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({rot}deg);z-index:3"><svg width="{s}" height="{s}" viewBox="0 0 100 100" style="position:absolute;inset:0;filter:drop-shadow(0 10px 14px rgba(0,0,0,.25))"><polygon points="{' '.join(pts)}" fill="{ROSE}"/></svg>
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:{NAVY}"><div style="font-weight:800;font-size:{int(fs*.5)}px;letter-spacing:.08em">{top}</div><div class="h" style="font-size:{fs}px">{big}</div></div></div>'''
def coupon(x,y,w,h,split,inner_top,inner_bottom,notch_bg=NAVY):
    return f'''<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:34px;color:{NAVY};overflow:hidden">
<div style="position:absolute;left:0;right:0;top:0;height:{split}px">{inner_top}</div>
<div style="position:absolute;left:44px;right:44px;top:{split}px;border-top:5px dashed {NAVY};opacity:.25"></div>
<div style="position:absolute;left:0;right:0;top:{split}px;bottom:0">{inner_bottom}</div>
<div style="position:absolute;left:-30px;top:{split-30}px;width:60px;height:60px;border-radius:50%;background:{notch_bg}"></div>
<div style="position:absolute;right:-30px;top:{split-30}px;width:60px;height:60px;border-radius:50%;background:{notch_bg}"></div></div>'''
foot_note=lambda t: f'<div style="position:absolute;left:70px;right:70px;top:1200px;font-size:23px;font-weight:600;color:{ROSE}">{t}</div>'
def deal(i,n,img,label,name,lo,ls,hi,hs,h,date,shops=2):
    more=f'<div style="font-size:21px;font-weight:700;opacity:.6;margin-top:10px">Checked at {shops} UK shops on BabySorted</div>' if shops>2 else ""
    top=f'''<div style="position:absolute;left:40px;top:34px;font-weight:800;font-size:24px;letter-spacing:.06em;opacity:.6">GAP {i} OF {n} · {label.upper()}</div>
<div style="position:absolute;inset:60px 0 20px;display:flex;align-items:center;justify-content:center"><img src="{img}" style="height:{h}px;max-width:76%;object-fit:contain;{SH}"></div>'''
    bot=f'''<div style="position:absolute;left:44px;right:44px;top:30px"><div class="h" style="font-size:44px">{name}</div>
<div style="display:flex;align-items:flex-end;gap:28px;margin-top:18px"><div><div style="font-weight:800;font-size:21px;letter-spacing:.06em;opacity:.6">LOWEST PRICE</div><div class="h" style="font-size:82px;line-height:1">{gbp(lo)}</div><div style="font-size:24px;font-weight:700;margin-top:4px">at {ls}</div></div>
<div style="padding-bottom:4px"><div style="font-weight:800;font-size:21px;letter-spacing:.06em;opacity:.5">ANOTHER SHOP</div><div class="h" style="font-size:44px;opacity:.5;text-decoration:line-through;text-decoration-thickness:4px">{gbp(hi)}</div><div style="font-size:22px;font-weight:600;opacity:.6">at {hs}</div></div></div>{more}</div>'''
    return coupon(50,70,980,1110,660,top,bot)+burst(770,10,270,"GAP",gbp(hi-lo),48)+foot_note(f"Prices on BabySorted, {date}. Prices can change.")
def intro(kick,title,body,box_kick,box_title,box_sub):
    return f'''<div style="position:absolute;left:70px;right:70px;top:150px"><div class="kick" style="color:{ROSE};opacity:1">{kick}</div><div class="h" style="font-size:76px;margin-top:10px">{title}</div>
<div class="b" style="margin-top:30px;font-size:38px">{body}</div></div>
<div style="position:absolute;left:50px;right:50px;top:640px;background:#fff;color:{NAVY};border-radius:34px;padding:36px 44px">
<div style="font-weight:800;font-size:24px;letter-spacing:.06em;opacity:.6">{box_kick}</div>
<div class="h" style="font-size:52px;margin-top:10px">{box_title}</div>
<div style="font-size:28px;font-weight:600;opacity:.75;margin-top:12px">{box_sub}</div></div>'''
def tips(kick,title,T):
    tt="".join(f'''<div style="display:flex;gap:22px;padding:22px 0;border-top:{"0" if i==0 else f"4px dashed {ROSE}"}"><div class="h" style="flex:none;width:58px;height:58px;border-radius:50%;background:{ROSE};color:{NAVY};font-size:30px;display:flex;align-items:center;justify-content:center">{i+1}</div><div><div class="h" style="font-size:40px">{a}</div><div style="font-size:30px;font-weight:500;line-height:1.3;margin-top:6px">{c}</div></div></div>''' for i,(a,c) in enumerate(T))
    return f'''<div style="position:absolute;left:70px;right:70px;top:180px"><div class="kick" style="color:{ROSE};opacity:1">{kick}</div><div class="h" style="font-size:76px;margin-top:8px">{title}</div></div>
<div style="position:absolute;left:50px;right:50px;top:440px;background:#fff;color:{NAVY};border-radius:34px;padding:14px 44px 18px">{tt}</div>'''
def pc_cover(photo,cat,title,sub,maxgap):
    return hero_cover(photo,f'<div class="tags"><span class="tag t1">Deals</span><span class="tag t2">{cat}</span></div>',title,sub,None,0,
        card=NAVY,fg="#fff",pill_bg=ROSE,pill_fg=NAVY,pill="Swipe for the gaps",title_fs=72)+burst(770,470,260,"UP TO",gbp(maxgap),48,-8)

# Facebook "one product, every shop" (owner's choice 24 Dec 2026; sample until approved). 1080x1350.
def fb_shops(kicker,title,img,img_h,name,shops,date,cta="Compare every shop’s price at babysorted.com",bg=NAVY,fg="#fff"):
    """shops: [(shop, price), ...] any order; sorted low to high, lowest marked, gap shown."""
    shops=sorted(shops,key=lambda t:t[1]); lo=shops[0][1]; hi=shops[-1][1]
    rows="".join(f'''<div style="display:flex;align-items:center;justify-content:space-between;padding:16px 26px;border-radius:22px;margin-top:10px;background:{MINT if i==0 else "#fff"};box-shadow:{"0 0 0 4px "+NAVY if i==0 else "inset 0 0 0 2px rgba(5,31,69,.12)"}">
<div style="display:flex;align-items:center;gap:14px"><div style="width:40px;height:40px;border-radius:50%;background:{NAVY if i==0 else "transparent"};display:flex;align-items:center;justify-content:center">{TICK.format(s=28,c="#fff") if i==0 else ""}</div><div class="h" style="font-size:34px">{s}</div></div>
<div style="display:flex;align-items:center;gap:14px">{'<div style="background:'+NAVY+';color:#fff;font-weight:800;font-size:20px;padding:6px 12px;border-radius:12px;letter-spacing:.05em">LOWEST</div>' if i==0 else ''}<div class="h" style="font-size:42px;{"" if i==0 else "opacity:.55"}">{gbp(p)}</div></div></div>''' for i,(s,p) in enumerate(shops))
    return f'''<div style="position:absolute;left:56px;right:56px;top:46px;color:{fg}"><div style="font-weight:800;font-size:26px;letter-spacing:.06em;color:{ROSE}">{kicker}</div>
<div class="h" style="font-size:66px;margin-top:8px">{title}</div></div>
<div style="position:absolute;left:40px;right:40px;top:250px;bottom:150px;background:#fff;border-radius:40px;color:{NAVY};padding:26px 34px">
<div style="height:{img_h+20}px;display:flex;align-items:center;justify-content:center"><img src="{img}" style="max-height:{img_h}px;max-width:90%;object-fit:contain;{SH}"></div>
<div class="h" style="font-size:34px;text-align:center;margin:6px 0 8px">{name}</div>{rows}
<div style="font-size:20px;font-weight:700;opacity:.6;margin-top:14px">Same product and colour. Prices on BabySorted, {date}. Prices can change.</div></div>
{burst(800,150,230,"GAP",gbp(hi-lo),46,-8)}
<div style="position:absolute;left:40px;right:40px;bottom:64px;background:{ROSE};color:{NAVY};border-radius:26px;padding:20px 26px;text-align:center" class="h"><span style="font-size:32px">{cta}</span></div>
<div style="position:absolute;left:56px;right:56px;bottom:18px;display:flex;justify-content:space-between;color:{fg};font-size:22px;font-weight:800"><div>BabySorted</div><div>babysorted.com</div></div>'''
