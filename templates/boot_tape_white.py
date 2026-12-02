# White "boot tape" layout (2 Dec 2026): white bg, a pink panel with a simple boot diagram (rear view, or side view for depth)
# and the measurement for that slide drawn as a navy tape arrow; numbered pink pill, navy text below.
# Used for: #66 How to measure your boot for a pram. Ordinary buying advice only: no Source labels, no prices.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from extras import *
CSS=css("#fff",NAVY,PINK,NAVY)+f".t2{{background:{PINK};box-shadow:none}}"
CL=b("clic.png",800); VE=b("venicci.png",900)
PH=63
def arrow(x1,y1,x2,y2,on,lab="",lx=0,ly=0):
    c=NAVY if on else "#9AA6BA"; w=9 if on else 4; o=1 if on else .55
    t=f'<text x="{lx}" y="{ly}" font-family="Inter" font-weight="800" font-size="30" fill="{NAVY}" text-anchor="middle">{lab}</text>' if on and lab else ""
    return f'<g opacity="{o}"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" marker-start="url(#a{1 if on else 0})" marker-end="url(#a{1 if on else 0})"/>{t}</g>'
MK=f'''<defs><marker id="a1" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{NAVY}"/></marker>
<marker id="a0" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9AA6BA"/></marker></defs>'''
def rear(hl):
    body=f'''<path d="M60 395 L60 150 Q70 50 170 42 L430 42 Q530 50 540 150 L540 395 Z" fill="#fff" stroke="{NAVY}" stroke-width="7" stroke-linejoin="round"/>
<rect x="72" y="140" width="44" height="110" rx="14" fill="{ROSE}" stroke="{NAVY}" stroke-width="4"/><rect x="484" y="140" width="44" height="110" rx="14" fill="{ROSE}" stroke="{NAVY}" stroke-width="4"/>
<path d="M140 78 L460 78 Q470 78 472 90 L492 330 L108 330 L128 90 Q130 78 140 78 Z" fill="{MINT}" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/>
<path d="M108 330 L108 262 Q108 236 136 236 L176 236 Q190 236 190 252 L190 330 Z" fill="#fff" stroke="{NAVY}" stroke-width="4"/>
<path d="M492 330 L492 262 Q492 236 464 236 L424 236 Q410 236 410 252 L410 330 Z" fill="#fff" stroke="{NAVY}" stroke-width="4"/>
<rect x="60" y="330" width="480" height="40" rx="8" fill="{NAVY}"/>'''
    a=arrow(134,112,466,112,hl=="w","",0,0)+arrow(300,322,300,88,hl=="h","",0,0)+arrow(198,300,402,300,hl=="a","",0,0)
    return f'<svg width="700" height="470" viewBox="40 20 520 390">{MK}{body}{a}</svg>'
def side():
    body=f'''<path d="M30 330 L30 170 Q34 120 90 110 L250 100 L330 40 L560 40 L590 120 L590 330 Z" fill="#fff" stroke="{NAVY}" stroke-width="7" stroke-linejoin="round"/>
<path d="M330 300 L330 120 Q332 96 352 92 L372 90 L392 300 Z" fill="{ROSE}" stroke="{NAVY}" stroke-width="4" stroke-linejoin="round"/>
<path d="M400 300 L400 100 L560 100 L580 200 L580 300 Z" fill="{MINT}" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/>
<rect x="30" y="300" width="560" height="30" fill="{NAVY}"/><circle cx="130" cy="335" r="42" fill="{NAVY}"/><circle cx="480" cy="335" r="42" fill="{NAVY}"/>
<text x="210" y="220" font-family="Inter" font-weight="700" font-size="26" fill="{NAVY}" opacity=".5" text-anchor="middle">rear seat</text>'''
    return f'<svg width="700" height="470" viewBox="10 20 600 380">{MK}{body}{arrow(408,282,572,282,True)}</svg>'
def slide(n,vis,title,body,kick=None):
    k=kick or f"MEASURE {n} OF 4"
    return f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:580px;background:{PINK};border-radius:44px;display:flex;align-items:center;justify-content:center;gap:24px">{vis}</div>
<div style="position:absolute;left:70px;right:70px;top:686px"><span class="h" style="background:{NAVY};color:#fff;font-size:28px;padding:10px 22px;border-radius:30px">{k}</span>
<div class="h" style="font-size:68px;margin-top:26px">{title}</div><div class="b" style="margin-top:16px;font-size:38px">{body}</div></div>'''
pimg=lambda s,h: f'<img src="{s}" style="height:{h}px;object-fit:contain;{SH}">'
word=lambda a,c,fs=150: f'<div style="text-align:center"><div class="h" style="font-size:{fs}px">{a}</div><div style="font-weight:700;font-size:34px;opacity:.7;margin-top:6px">{c}</div></div>'
cover=hero_cover(baby(PH,1080,800,.5,.45,1.15),f'<div class="tags"><span class="tag t1" style="background:{NAVY};color:#fff">Tips</span><span class="tag t2">Pushchairs</span></div>',
 "How to measure your boot for a pram","Five minutes with a tape saves a bad buy.",f'<img src="{CL}" style="height:340px;{SH}">',1,card="#fff",title_fs=70,pill="Swipe for the 4 numbers")
s2=slide(1,rear("w"),"Opening width","Measure across the opening at its narrowest point. That’s often between the light clusters or the trim, not in the middle.")
s3=slide(2,rear("h"),"Opening height","From the boot lip up to the top of the opening. Tall, upright folds often get stuck here, not on the floor.")
s4=slide(3,rear("a"),"Floor width at the wheel arches","The arches make the floor narrower than the opening. This is the number that most often decides it.")
s5=slide(4,side(),"Floor depth","From the boot lip to the back of the rear seats, at floor level. Measure with the parcel shelf in if you use it.")
s6=slide(0,pimg(CL,470),"Then read the folded size","Check it’s quoted with the wheels on. Some sizes leave out wheels, the hood or the bumper bar. Leave a few cm spare.",kick="NOW THE PRAM")
s7=slide(0,pimg(VE,480),"Count every piece","Many prams fold without the carrycot or seat unit. That piece needs boot space too, next to the folded chassis.",kick="TWO-PIECE PRAMS")
s8=slide(0,word("Long or tall?","folds differ in shape",120),"Match the shape, not just the size","Some prams fold long and low, others short and tall. A deep boot and a tall boot suit different folds.",kick="FOLD SHAPE")
s9=slide(0,word("Try it","before you buy",190),"Test it for real","Tape the folded size on the floor or build a cardboard box. Better still, try the pram in your car. Leave room for the shopping.",kick="LAST CHECK")
s10=hero_last(baby(PH,1080,760,.5,.45,1.15),"Measured? Now compare","Compare pram prices from UK shops in one place.",PINK)
pin=pin_hero(baby(PH,1000,660,.5,.45,1.15),pin_tags("Tips","Pushchairs").replace("background:#fff;color:#051F45",f"background:{PINK};color:#051F45"),"Measure your boot: 6 checks",
 ["Opening width at its narrowest","Opening height, lip to top","Floor width at the wheel arches","Depth, lip to the rear seats","Folded size with wheels on","Room for the carrycot too"],
 CL,300,"#fff",NAVY,PINK,NAVY,"Measure the boot empty, then compare with the folded size before you buy.","Compare pram prices at babysorted.com",line=PINK,photo_h=660,title_fs=58)
render(ROOT+"/out/h",[cover,s2,s3,s4,s5,s6,s7,s8,s9,s10],pin,CSS,NAVY)
