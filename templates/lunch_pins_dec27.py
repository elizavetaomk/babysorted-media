# Lunchtime pins for Sun 27 and Mon 28 Dec 2026 (13:00), photo-led (pin_hero, control group of the Pinterest test).
# L5 Sun 27 Dec: bath time safety (topic of Parenting Tips #55 Bath time safety in the first year). Facts: NHS "Baby and toddler safety"
#   (babies can drown in as little as 5cm of water; stay with them the whole time; never leave them, even with an older brother or sister
#   in the bath; a bath seat is not a safety device; run cold water first, then hot, check with your elbow; empty the bath straight after).
#   RoSPA "Baby bath seats" (bath seats are not safety devices and do not prevent drowning; never rely on older children to supervise).
#   Photo 80 (new 23 Dec). Product: Mamas & Papas Baby Bath White/Grey (no price shown).
# L6 Mon 28 Dec: falls in babies (topic of Parenting Tips #60 Baby-proofing before they crawl). Facts: NHS "Baby and toddler safety"
#   (change nappies on a mat on the floor; don't leave baby unattended on a bed, sofa or changing table, even for a second; bouncing
#   cradles and car seats on the floor, not a table or worktop; hold the handrail on the stairs; keep stairs free of toys; 5-point harness
#   in a highchair or pram every time). Photo 40 (baby on a rug on the floor; 84 has a forehead mark that reads as an injury on a falls post). Product: Mamas & Papas Essentials changing mattress (no price).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec23_lib import *
BATH=b("l5_bath.png",800); MAT=b("l6_mat.png",600)
l5=pin_hero(baby(80,1000,680,.5,.42,1.0),pin_tags("Parenting Tips","Bathtime &amp; Changing"),"Bath time: 6 safety rules from the NHS",
  ["5cm of water is enough to drown","Stay with them the whole time","Not even with an older sibling","A bath seat isn’t a safety device","Cold water first, elbow check","Empty the bath straight after"],
  BATH,170,PINK,NAVY,NAVY,"#fff","Sources: NHS; RoSPA, the UK accident prevention charity.","Compare baby bath prices at babysorted.com",line="#fff",photo_h=680,title_fs=56)
shot_pin(ROOT+"/out/l5",css(PINK,NAVY,NAVY,"#fff"),l5)
l6=pin_hero(baby(40,1000,680,.4,.45,1.0),pin_tags("Parenting Tips","Home Safety"),"Falls: 6 NHS rules for babies at home",
  ["Change nappies on the floor","Never alone on a bed or sofa","Bouncers on the floor, not tables","Hand on the rail on the stairs","No toys left on the stairs","5-point harness, every time"],
  MAT,330,"#fff",NAVY,PINK,NAVY,"Source: NHS.","Compare changing mat prices at babysorted.com",line=PINK,photo_h=680,title_fs=56)
shot_pin(ROOT+"/out/l6",css("#fff",NAVY,NAVY,"#fff"),l6)
