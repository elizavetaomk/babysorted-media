# Pink "advent window" layout (21 Dec 2026): pink bg, white panel with a deeper-pink door frame, navy day-number tile, navy text.
# Used for: Parenting Tips: Christmas with a new baby, 8 calm checks (Parenting Tips · Kids Furniture), Tue 22 Dec 2026, 09:00. Photo 26
# (Christmas only, per the library page).
# Facts: NHS "Neonatal herpes" (everyone should wash their hands before handling your baby; people with a current cold sore or a recent
# history of cold sores should not kiss your baby; the safest place to kiss your baby is the top of their head, avoid near the mouth,
# nose or eyes; most at risk in the first 6 weeks; call a GP or NHS 111 straight away if irritable and won't settle, not feeding as well
# as usual, fever of 38C or more, rash or sores).
# The Lullaby Trust "Smoking" (keep your home, car and other places your baby spends time smoke free; don't let people smoke near your
# baby; illegal to smoke in a car with anyone under 18). The Lullaby Trust "Safer sleep on holiday" (own separate sleep space with a firm
# flat mattress; travel cot mattresses can be used if firm, flat, in good condition and meet British Safety Standards; no folded blankets
# or quilt under the baby; no quilts, duvets, pillows; 16-20C; never fall asleep on a sofa or armchair with your baby).
# The Lullaby Trust "Swaddling" page (babies don't need hats indoors as they can overheat).
# Price read from the BabySorted catalog 21 Dec 2026: Maxi-Cosi Merlin Travel Cot Elegance Beige £99.95.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec21_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
CSS=css(PINK,NAVY,NAVY,"#fff")+".t2{background:#fff;box-shadow:none}"
COT=b("b_cot.png",1000)
PH=26
deco=star(36,26,26,"#fff")+star(60,1250,22,"#fff",.7)
big=lambda a,c,fs=150: word(a,c,fs)
cover=hero_cover(baby(PH,1080,800,.55,.42,1.05),tags("Parenting Tips","Kids Furniture"),"Visitors with a cold sore shouldn’t kiss your baby",
  "8 calm checks for Christmas with a new baby, from the NHS and The Lullaby Trust.",
  f'<img src="{COT}" style="height:200px;max-width:290px;object-fit:contain;{SH}">',1,card=PINK,fg=NAVY,pill_bg=NAVY,pill_fg="#fff",title_fs=64)
s=[door_slide(1,big("Hands","washed first"),"Hands first, then cuddles","Ask everyone to wash their hands before they hold your baby. Easy to say at the door.",NHS),
 door_slide(2,big("No kiss","with a cold sore",140),"Cold sore? No kisses","Anyone with a cold sore now, or who has had one recently, should not kiss your baby.",NHS),
 door_slide(3,big("Top","of the head"),"Kiss the top of the head","That’s the safest place. Not near the mouth, nose or eyes, and only close family.",NHS),
 door_slide(4,big("6 weeks","the riskiest time",140),"The first 6 weeks matter most","Not feeding as well, won’t settle, or 38C or more? Call your GP or NHS 111 (England, free) straight away.",NHS),
 door_slide(5,big("Smoke","free, home and car",150),"Keep it smoke-free","Don’t let anyone smoke near your baby. Smoking in a car with anyone under 18 is against the law.",LT),
 door_slide(6,pimg(COT,420,820),"Staying over? Bring their bed","Your baby needs their own space with a firm, flat mattress. A travel cot is fine if the mattress is firm, flat and in good condition.",LT,f"Travel cot shown: £99.95. Price on BabySorted, {DATE}."),
 door_slide(7,big("16–20°C","for sleep",140),"Warm house, no hats","16–20°C suits a sleeping baby. Babies don’t need hats indoors, and no duvets or quilts in their bed.",LT),
 door_slide(8,big("Sofa","not for naps together",150),"Tired? Not on the sofa","Never fall asleep on a sofa or armchair with your baby. Hand them over, or put them down in their own bed first.",LT)]
s=[deco+x for x in s]
last=hero_last(baby(PH,1080,760,.55,.42,1.05),"Away for Christmas?","Compare travel cot prices from UK shops in one place, before you pack.","#fff")
render(ROOT+"/out/b",[cover]+s+[last],"",CSS,NAVY)
pp=pin_product("CHRISTMAS WITH A NEWBORN","A newborn at Christmas: 8 safety checks",COT,400,"£99.95",f"Price on BabySorted, {DATE}",
  ["Hands washed before cuddles","Cold sore? No kisses","Staying over? Bring their bed"],
  "+5 more checks, incl. the first 6 weeks","Compare travel cot prices at babysorted.com",
  "Sources: NHS; The Lullaby Trust, the UK safer baby sleep charity.",PINK,NAVY,"#fff",NAVY,"#fff",title_fs=66)
shot_pin(ROOT+"/out/b_pp",css(PINK,NAVY,NAVY,"#fff"),pp)
ff=fb_hero(baby(PH,1080,630,.55,.42,1.05),pin_tags("Parenting Tips","Kids Furniture"),"Christmas with a new baby",
 ["Hands washed before cuddles","Cold sore? No kisses","Kiss the top of the head","Keep it smoke-free","Staying over? Bring their bed","No sofa naps together"],
 COT,200,PINK,NAVY,NAVY,"#fff","Sources: NHS; The Lullaby Trust, the UK safer baby sleep charity.","Compare travel cot prices at babysorted.com",line="#fff",title_fs=58)
shot_fb(ROOT+"/out/b",css(PINK,NAVY,NAVY,"#fff"),ff)
