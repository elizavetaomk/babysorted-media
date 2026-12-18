# Navy "potty ripples" layout (18 Dec 2026), adapted from ripple_steps_navy: navy bg, white stage card with pink ripples behind the
# product or a big word, a pink step pill, white text. Used for: Potty training: when to start and what you need (Sun 20 Dec 2026, 20:00). Photo 35.
# Facts: NHS Best Start in Life "Potty training your child" (almost all children can be potty trained between 18 months and 2 and a half;
# you do not need to wait for signs or for them to ask; waiting for the perfect time can mean putting it off; potty on the floor, or a toilet
# with a training seat, step and rail, step high enough that knees are higher than hips; pants or reusable training pants, easy clothes such as
# joggers or leggings; stop nappies, even pull-ups, during the day; nappies at naps and at night for now, pants at naps once regularly dry;
# most children stay dry at night after they are dry in the day, it happens naturally; soft poos at least every other day, hard, dry or
# pebble-like poos or straining may mean constipation: talk to your health visitor or GP before stopping nappies; ask your health visitor at
# the 2 to 2-and-a-half year review).
# Prices read from the BabySorted catalog 18 Dec 2026: potties in stock £5.60 (simple potty) to £54.99 (step and potty), disposable travel
# potty £2.95; BabyBjörn Potty Chair Grey/White £35.90; Mamas & Papas Toilet Training Essentials Bundle (potty, seat, step) £16.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec16_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
CSS=css(NAVY,"#fff",PINK,NAVY)
PO=b("e_potty.png",900); SE=b("e_set.png",900)
PH=35
deco=star(36,30,26,PINK)+star(1000,40,30,"#fff",.6)
def ripple(cx,cy): return "".join(f'<div style="position:absolute;left:{cx-r}px;top:{cy-r*0.42}px;width:{2*r}px;height:{r*0.84}px;border-radius:50%;border:5px solid {PINK};opacity:{o}"></div>' for r,o in ((360,.35),(270,.6),(180,1)))
def step(k,title,body,vis,src="",small=""):
    lab=f'<span style="background:{PINK};color:{NAVY};font-weight:800;font-size:28px;padding:10px 22px;border-radius:20px;letter-spacing:.05em">{k}</span>'
    sm=f'<div style="margin-top:14px;font-size:24px;font-weight:700;opacity:.75">{small}</div>' if small else ""
    return deco+f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:600px;background:#fff;border-radius:44px;overflow:hidden">{ripple(480,470)}<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:30px">{vis}</div></div>
<div style="position:absolute;left:70px;right:70px;top:705px">{lab}<div class="h" style="font-size:66px;margin-top:22px">{title}</div><div class="b" style="margin-top:16px;font-size:38px">{body}</div>{sm}</div>
{src_line(src,1188,PINK)}'''
big=lambda a,c,fs=170: word(a,c,fs)
cover=hero_cover(baby(PH,1080,800,.5,.33,1.15),tags("Tips","Bathtime &amp; Changing",PINK,NAVY),"You don’t have to wait for signs to start potty training","Almost all children can be potty trained between 18 months and 2½.",
  f'<img src="{PO}" style="height:240px;max-width:280px;object-fit:contain;{SH}">',1,card=NAVY,fg="#fff",pill_bg=PINK,pill_fg=NAVY,title_fs=60)
s=[step("WHEN","18 months to 2½","Almost all children can be potty trained between 18 months and two and a half years old.",big("18m–2½","the usual window",150),NHS),
 step("NO SIGNS NEEDED","Don’t wait to be asked","You don’t need to wait for signs, or for your child to ask. Waiting for the perfect time can mean putting it off.",pimg(PO,430,700),NHS),
 step("CHECK FIRST","Look at their poos","Soft poos at least every other day? Good. Hard, pebble-like poos or straining can mean constipation: talk to your health visitor or GP before you stop nappies.",big("Soft","at least every other day",170),NHS),
 step("DAYTIME","Pants, not pull-ups","Swap nappies for pants in the day, pull-ups too. Dress them in clothes that pull down fast, like joggers or leggings.",big("Pants","by day",190),NHS),
 step("NAPS AND NIGHTS","Keep nappies for sleep","Use nappies at naps and at night for now. Dry at night usually comes after dry in the day, on its own.",big("Nights","come later",170),NHS),
 step("ON THE TOILET","Knees above hips","Using the toilet? Add a training seat and a step. The step should be high enough that their knees sit higher than their hips.",pimg(SE,470,700),NHS),
 step("ASK","Ask at the 2-year review","You can ask your health visitor about potty training at the 2 to 2½ year review, or any time you’re worried.",big("2–2½","year review",170),NHS),
 step("PRICES","What you’ll spend","A simple potty costs from £5.60. Potty chairs cost about £30 to £36, and a step-and-potty £54.99. Potty, seat and step sets from £16.",f'{pimg(PO,330,380)}{pimg(SE,380,330)}',small="Prices on BabySorted, 18 Dec 2026")]
last=hero_last(baby(PH,1080,760,.5,.33,1.15),"Potty shopping? Compare prices","Compare potty and toilet seat prices from UK shops in one place.",PINK,fg="#fff")
render(ROOT+"/out/e",[cover]+s+[last],"",CSS,"#fff")
# product-led pin (Pinterest format test)
pp=pin_product("POTTY TRAINING TIPS","Potty training: when to start (NHS tips)",PO,440,"£35.90","Price on BabySorted, 18 Dec 2026",
  ["No need to wait for signs","Pants by day, nappies at night","Step: knees above hips"],
  "+4 more NHS tips, incl. the poo check","Compare potty prices at babysorted.com","Source: NHS.",NAVY,"#fff","#fff",PINK,NAVY,title_fs=72)
shot_pin(ROOT+"/out/e_pp",css(NAVY,"#fff",NAVY,"#fff"),pp)
fe=fb_hero(baby(PH,1080,630,.5,.3,1.2),pin_tags("Tips","Bathtime &amp; Changing").replace("background:#051F45;color:#fff",f"background:{PINK};color:#051F45"),"Potty training: 6 NHS tips",
 ["Most start 18 months to 2½","No need to wait for signs","Check poos are soft first","Pants by day, no pull-ups","Nappies for naps and nights","Step: knees above hips"],
 PO,220,NAVY,"#fff",PINK,NAVY,"Source: NHS.","Compare potty prices at babysorted.com",line="rgba(255,255,255,.25)")
shot_fb(ROOT+"/out/e",css(NAVY,"#fff",NAVY,"#fff"),fe)
