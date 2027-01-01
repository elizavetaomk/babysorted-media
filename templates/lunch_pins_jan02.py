# Lunchtime pins for Sat 2, Sun 3 and Mon 4 Jan 2027 (13:00), photo-led (pin_hero, the control group of the Pinterest test).
# L11 Sat 2 Jan: daytime naps (topic of #7 safe sleep checks / #53 Moses basket or bedside crib). The Lullaby Trust "Room sharing": "Babies
#   should always be in the same room as you for the first six months for sleep, day and night"; sofas and armchairs are dangerous places to
#   fall asleep with your baby. Lullaby Trust early years safer sleep booklet: on their back for every sleep, day and night; car seats are for
#   transport, not an alternative to cots; asleep in a car seat while travelling -> take out on arrival, onto a firm, flat surface; advise against
#   sleeping babies in a seated or inclined position. Photo 53 (crawling outdoors, no sleep setting). Product: The Little Green Sheep Moses basket + stand.
# L12 Sun 3 Jan: reflux (topic of #22 baby bottles / #92 bottle teats). NHS "Reflux in babies": usually starts before 8 weeks, better by 1;
#   hold upright during feeds and as long as possible after; burp regularly during feeds; sleep flat on their back; don't raise the head of the
#   cot or Moses basket; urgent GP or 111 if vomit is green, yellow or has blood in it. Photo 16 (feet, no face). Product: Puggle muslin squares.
# L13 Mon 4 Jan: flat head (topic of Parenting Tips tummy time / #94 play). NHS "Flat head syndrome": common, doesn't affect the brain or
#   development; plenty of tummy time while awake, don't leave them alone on their tummy; move toys and mobiles; vary the side you feed and
#   carry; always sleep on their back; see a GP if worried about head shape. Photo 86 (awake, looking at the camera; no sleep advice on this pin).
#   Product: Etta Loves reversible sensory playmat.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from jan01_lib import *
MB=b("l11_moses.png",600); MU=b("l12_muslin.png",600); MT=b("l13_mat.png",600)
l11=pin_hero(baby(53,1000,680,.55,.38,1.3),pin_tags("Parenting Tips","Nursery"),"Daytime naps: same safe sleep rules",
  ["On their back for every sleep","Same room as you for 6 months, day and night","Car seats are for the car","Asleep in the car seat? Lie them flat on arrival","Not on a sofa or armchair with you"],
  MB,300,MINT,NAVY,NAVY,"#fff","Source: The Lullaby Trust, the UK safer baby sleep charity.","Compare Moses basket prices at babysorted.com",line="#fff",photo_h=680,title_fs=56)
shot_pin(ROOT+"/out/l11",css(MINT,NAVY,NAVY,"#fff"),l11)
l12=pin_hero(baby(16,1000,680,.5,.62,1.0),pin_tags("Nursing &amp; Feeding","Bottles"),"Baby reflux: 6 NHS tips",
  ["Hold them upright during feeds","Keep them upright after, if you can","Burp them often during feeds","Sleep flat on their back","Don’t raise the head of the cot","Green, yellow or bloody sick? Call GP or 111"],
  MU,300,PINK,NAVY,NAVY,"#fff","Source: NHS. Usually starts before 8 weeks and gets better by age 1.","Compare muslin prices at babysorted.com",line="#fff",photo_h=680,title_fs=56)
shot_pin(ROOT+"/out/l12",css(PINK,NAVY,NAVY,"#fff"),l12)
l13=pin_hero(baby(86,1000,680,.55,.5,1.15),pin_tags("Parenting Tips","Play &amp; Development"),"Flat spot on baby’s head? 5 NHS tips",
  ["It’s common and doesn’t affect the brain","Lots of tummy time while awake","Move toys to the other side","Switch the side you feed and carry","Sleep on their back, always"],
  MT,300,NAVY,"#fff",MINT,NAVY,"Source: NHS. Worried about head shape? Ask your GP.","Compare playmat prices at babysorted.com",line="#1d3a63",photo_h=680,title_fs=56)
shot_pin(ROOT+"/out/l13",css(NAVY,"#fff",MINT,NAVY),l13)
