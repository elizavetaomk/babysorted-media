# Lunchtime Pinterest extras for 15-16 Dec 2026 (reuse published topics; photo-led pins, one photo each, no IG, no Stories).
# L1 Tue 15 Dec: cold nights, dress baby for sleep (topic of #58 Tog ratings). Facts: The Lullaby Trust "Cold weather" (16-20C; cot away from
#    radiators and heat sources; sleeping bag: no extra blankets on top; remove hats indoors; no hot water bottles in a baby sleep space;
#    check chest or back of neck, sweaty or clammy = too hot; hands and feet usually feel cold). Photo 62.
# L2 Wed 16 Dec: first cups (topic of #59 First cups). Facts: NHS "Drinks and cups for babies and young children" (cup from around 6 months;
#    open or free-flow cup without a valve; water over 6 months needn't be boiled; cows' milk as a main drink from 1 year; under 12 months
#    don't need juice or smoothies; no rice drinks under 5). Photo 56.
from dec14_lib import *
SB=b("l_puggle.png",700); CU=b("l_cup.png",600)
l1=pin_hero(baby(62,1000,660,.45,.33,1.0),pin_tags("Tips","Kids Furniture").replace("background:#fff;color:#051F45",f"background:{PINK};color:#051F45"),"Cold nights: dress baby for sleep",
  ["Room at 16–20°C","Cot away from radiators","Sleeping bag? No blanket on top","Hats off indoors","No hot water bottles","Feel the chest or back of neck"],
  SB,300,NAVY,"#fff",PINK,NAVY,"Source: The Lullaby Trust, the UK safer baby sleep charity.","Compare baby sleeping bag prices at babysorted.com",line="rgba(255,255,255,.25)",photo_h=660,title_fs=56)
shot_pin(ROOT+"/out/l1",css(NAVY,"#fff",NAVY,"#fff"),l1)
l2=pin_hero(baby(56,1000,660,.5,.3,1.0),pin_tags("Tips","Nursing &amp; Feeding"),"First cups: 6 drink rules",
  ["A cup from around 6 months","Open or free-flow, no valve","Water over 6 months: no boiling","Cows’ milk as a drink from 1","No juice needed under 1","No rice drinks under 5"],
  CU,300,MINT,NAVY,NAVY,"#fff","Source: NHS.","Compare baby cup prices at babysorted.com",line="#fff",photo_h=660,title_fs=60)
shot_pin(ROOT+"/out/l2",css(MINT,NAVY,NAVY,"#fff"),l2)
