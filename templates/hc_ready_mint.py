# Mint "do / don't" layout (27 Dec 2026): mint bg, product or keyword on a pink panel, navy RULE n tab, DO / DON'T / STOP badge.
# Used for: High chair at 6 months: 7 NHS checks for first meals (Tips · High Chairs), Sun 27 Dec 2026, 20:00. Product-led cover.
# Photo 88 on the last slide and FB (same girl as 44/47, not used near this post).
# Facts: NHS "Your baby's first solid foods" (from around 6 months; ready when all 3 signs together: sits up and holds head steady,
# coordinates eyes, hands and mouth, swallows food rather than spitting it out; chewing fists, waking at night, wanting extra milk are
# normal and not signs; solids won't make them sleep through; sit upright and safely in a high chair, securely fitted harness; never
# leave babies unattended on raised surfaces; always stay with them while they eat in case they choke; gagging is different from choking:
# watery eyes, tongue pushed forward, retching or vomiting). NHS "Baby and toddler safety" (use a 5-point harness in a highchair every time).
# Prices read from the BabySorted catalog 24 Dec 2026: Mamas & Papas Juice Highchair Croissant £79; Cybex IRIS Highchair Natural £158.95.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec23_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
DATE="24 Dec 2026"; PH=88
CSS=css(MINT,NAVY,NAVY,"#fff")+f".t2{{background:#fff;box-shadow:none}}"
JU=b("h_juice.png",900); IR=b("i_iris.png",700)
big=lambda a,c,fs=150: word(a,c,fs)
deco=star(36,26,26,"#fff")+star(1010,1250,24,"#fff")
cover=product_cover(JU,600,tags("Tips","High Chairs",NAVY,"#fff","#fff"),"Chewing fists isn’t a sign your baby is ready for solids",
  "7 NHS checks before the high chair comes out.",MINT,PINK,title_fs=66)
s=[dodont_slide(1,"do",big("6 months","around, not before",130),"Around 6 months","The NHS says solids start from around 6 months, when 3 signs show up together.",NHS),
 dodont_slide(2,"do",big("Sits","head steady",170),"Sits up, holds head steady","Sign 1: your baby can stay sitting up and hold their head steady.",NHS),
 dodont_slide(3,"do",big("Grabs","and swallows",160),"Grabs food and swallows it","Signs 2 and 3: eyes, hands and mouth work together to pick food up, and it’s swallowed, not spat out.",NHS),
 dodont_slide(4,"dont",big("Fists?","not a sign",160),"These aren’t signs","Chewing fists, waking more at night and wanting extra milk are normal. Solids won’t make them sleep through.",NHS),
 dodont_slide(5,"do",pimg(JU,520,600),"Upright, harness on","Sit them upright in the high chair so they can swallow properly. Use the 5-point harness every time.",NHS),
 dodont_slide(6,"stop",big("Stay","for every bite",170),"Stay for every mouthful","Always stay with your baby while they eat, in case they choke. Never leave them alone on a raised seat.",NHS),
 dodont_slide(7,"do",big("Gagging","is normal",150),"Gagging isn’t choking","Watery eyes, tongue pushed forward and retching are gagging, common while they learn. Choking is different.",NHS)]
s=[deco+x for x in s]
s.append(two_prices(PINK,[(JU,340,"£79","Mamas &amp; Papas Juice Highchair, Croissant"),(IR,340,"£158.95","Cybex IRIS Highchair, Natural")],
  "TWO HIGH CHAIRS","A harness on both","Check for a 5-point harness, a seat your baby sits upright in, and a tray you can wipe in one go.",date=DATE))
last=hero_last(baby(PH,1080,760,.5,.56,1.0),"High chair sorted?","Compare high chair prices from UK shops in one place.","#fff")
render(ROOT+"/out/j",[cover]+s+[last],"",CSS,NAVY)
pp=pin_product("BABY WEANING UK","Ready for the high chair? 7 NHS signs and rules",JU,520,"£79",f"Price on BabySorted, {DATE}",
  ["Around 6 months, not before","Upright, harness on","Stay for every mouthful"],"+4 more, incl. gagging vs choking","Compare high chair prices at babysorted.com",
  "Source: NHS.",MINT,NAVY,"#fff",NAVY,"#fff",title_fs=70)
shot_pin(ROOT+"/out/j_pp",css(MINT,NAVY,NAVY,"#fff"),pp)
ff=fb_hero(baby(PH,1080,630,.5,.56,1.0),pin_tags("Tips","High Chairs"),"High chair at 6 months: 6 checks",
 ["Around 6 months, not before","Sits up, head steady","Fist-chewing isn’t a sign","Upright, harness on","Stay for every mouthful","Gagging isn’t choking"],
 JU,260,MINT,NAVY,NAVY,"#fff","Source: NHS.","Compare high chair prices at babysorted.com",line="#fff",title_fs=56)
shot_fb(ROOT+"/out/j",css(MINT,NAVY,NAVY,"#fff"),ff)
