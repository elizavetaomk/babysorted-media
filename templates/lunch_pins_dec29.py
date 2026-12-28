# Lunchtime pins for Tue 29 and Wed 30 Dec 2026 (13:00), photo-led (pin_hero, control group of the Pinterest test).
# L7 Tue 29 Dec: storing breast milk (topic of #78 Pumping at work). Facts: NHS Best Start in Life "Storing breast milk" (fridge up to 8 days
#   at 4C or colder, at the back not the door; fridge ice compartment up to 2 weeks; freezer up to 6 months at -18C or colder; never thaw
#   in a microwave, hot spots can burn; once defrosted use it straight away and throw away leftovers; never re-freeze defrosted milk).
#   Photo 08 (newborn with knitted bunny; not a sleep post). Product: Elvie Breast Milk Storage Bags (no price).
# L8 Wed 30 Dec: brushing baby teeth (topic of Parenting Tips #75 Teething). Facts: NHS "Taking care of children's teeth" (start brushing
#   as soon as the first milk tooth breaks through; up to 3: a smear of toothpaste with no less than 1,000ppm fluoride, check the box;
#   twice a day for about 2 minutes, last thing at night and 1 other time; NHS dental care for children is free; take them when the first
#   teeth appear or before 12 months). Photo 74 (crop to face, finger in mouth). Product: Matchstick Monkey sonic toothbrush (no price).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec28_lib import *
BAG=b("l1_bag.png",600); BR=b("l2_brush.png",500)
l7=pin_hero(baby(8,1000,680,.5,.38,1.0),pin_tags("Nursing &amp; Feeding","Breast Pumps"),"Storing breast milk: 6 NHS rules",
  ["Fridge: up to 8 days, 4°C or colder","At the back, not in the door","Ice box: up to 2 weeks","Freezer: up to 6 months","Never thaw it in a microwave","Thawed? Use it, never refreeze"],
  BAG,360,MINT,NAVY,NAVY,"#fff","Source: NHS.","Compare breast pump prices at babysorted.com",line="#fff",photo_h=680,title_fs=56)
shot_pin(ROOT+"/out/l7",css(MINT,NAVY,NAVY,"#fff"),l7)
l8=pin_hero(baby(74,1000,680,.47,.5,1.15),pin_tags("Parenting Tips","Teething"),"Baby teeth: 6 NHS brushing rules",
  ["Brush from the first tooth","Under 3: just a smear","At least 1,000ppm fluoride","Twice a day, about 2 minutes","Last brush before bed","Dentist before age 1, free"],
  BR,380,NAVY,"#fff",ROSE,NAVY,"Source: NHS. NHS dental care for children is free in England.","Compare teether prices at babysorted.com",line="#1d3a63",photo_h=680,title_fs=56)
shot_pin(ROOT+"/out/l8",css(NAVY,"#fff",ROSE,NAVY),l8)
