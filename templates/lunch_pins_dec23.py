# Lunchtime pins for Thu 24 and Fri 25 Dec 2026 (13:00), photo-led (pin_hero, control group of the Pinterest test).
# L3 Fri 25 Dec (moved from Thu 24): Christmas dinner for a weaning baby (topic of Parenting Tips #65 First foods). Facts: NHS "Foods to avoid giving babies
#   and young children" (don't add salt to food or cooking water, don't use stock cubes or gravy as they're often high in salt; your baby
#   doesn't need sugar; no honey until over 1 year; whole nuts not under 5 years, choking; no mould-ripened soft cheeses like brie or
#   camembert; avoid raw eggs incl. homemade mayonnaise and uncooked cake mixture). Photo 81 (toddler on a rug; new photo 23 Dec).
#   Product: Bibado Silicone Bowl Blush (no price shown).
# L4 Sat 26 Dec (moved from Fri 25): Boxing Day walk with the pram, winter layers (topic of #51 Footmuff vs pram blanket). Facts: NHS Best Start in Life
#   "How to dress a newborn" (cold weather: one more layer than you; if you feel chilly, baby probably does too; take off hats and extra
#   clothing as soon as you're indoors or in a warm car, bus or train, even if it wakes them; sweating or hot tummy: remove a layer;
#   cool hands or feet are normal). Photo 89 (feet in hands, red outfit, no face; new photo 23 Dec). Product: iCandy Core Light Moss Footmuff (no price shown).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec23_lib import *
BOWL=b("l1_bowl.png",800); MUFF=b("l2_muff.png",700)
l3=pin_hero(baby(81,1000,680,.45,.35,1.0),pin_tags("Parenting Tips","Nursing &amp; Feeding"),"Christmas dinner for your baby: 6 NHS rules",
  ["No added salt","Skip the gravy and stock cubes","No honey under 1","No whole nuts under 5","No brie or camembert","No sugar needed"],
  BOWL,120,"#fff",NAVY,PINK,NAVY,"Source: NHS.","Compare weaning bowl prices at babysorted.com",line=PINK,photo_h=680,title_fs=56)
shot_pin(ROOT+"/out/l3",css("#fff",NAVY,NAVY,"#fff"),l3)
l4=pin_hero(baby(89,1000,680,.45,.5,1.0),pin_tags("Tips","Pushchairs"),"Boxing Day walk with the pram: 6 NHS layer tips",
  ["One more layer than you","Chilly? So is your baby","Hat off as soon as you’re in","Same in a warm car or bus","Cool hands are normal","Hot tummy? Take a layer off"],
  MUFF,330,MINT,NAVY,NAVY,"#fff","Source: NHS.","Compare footmuff prices at babysorted.com",line="#fff",photo_h=680,title_fs=56)
shot_pin(ROOT+"/out/l4",css(MINT,NAVY,NAVY,"#fff"),l4)
