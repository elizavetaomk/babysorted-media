# Lunchtime Pinterest extras for 12-14 Dec 2026 (reuse published topics; photo-led pins, one photo each, no IG, no Stories).
# L1 Sat 12 Dec: Christmas visits, travel cot checks (topic of #68 Best travel cots). Facts: The Lullaby Trust "Sleeping away from home
#    with a baby" (travel cot mattress firm, flat, good condition, meets British safety standards; no folded blankets or quilt under the
#    baby; replacement mattresses can leave a gap at the mesh sides, check the maker's guidance; never fall asleep on a sofa with your
#    baby; take baby out of the car seat as soon as you arrive and place on a firm flat surface).
# L2 Sun 13 Dec: first teeth (topic of Parenting Tips #75 Teething). Facts: NHS Best Start in Life "How to take care of your baby or
#    toddler's teeth" (brush as soon as the first tooth comes through; a smear the size of a grain of rice, at least 1,000ppm fluoride,
#    up to 3; last thing at night and 1 other time; spit, don't rinse; sugary food and drinks at mealtimes only; NHS dental care free
#    for children in England).
# L3 Mon 14 Dec: carrier safety (topic of #1 carriers, Sat 12 Dec). Facts: The Lullaby Trust slings and carriers (as in carry_arch_mint.py).
from dec12_lib import *
CT=b("l_cot.png",900); MI=b("c_mini.png",700)
l1=pin_hero(baby(34,1000,660,.55,.32,1.0),pin_tags("Tips","Kids Furniture").replace("background:#fff;color:#051F45",f"background:{PINK};color:#051F45"),"Christmas visits: travel cot checks",
  ["Firm, flat mattress, good condition","No folded quilts underneath","Extra mattress? Check for gaps","Dozing on the sofa? Move baby","Out of the car seat on arrival","Firm, flat surface every sleep"],
  CT,170,PINK,NAVY,NAVY,"#fff","Source: The Lullaby Trust, the UK safer baby sleep charity.","Compare travel cot prices at babysorted.com",line="#fff",photo_h=640,title_fs=54)
shot_pin(ROOT+"/out/l1",css(PINK,NAVY,NAVY,"#fff"),l1)
l2=pin_hero(baby(33,1000,660,.55,.5,1.0),pin_tags("Parenting Tips","Nursing &amp; Feeding").replace("background:#fff;color:#051F45",f"background:{MINT};color:#051F45"),"First teeth: 6 brushing basics",
  ["Start with the first tooth","A smear, like a grain of rice","Fluoride: at least 1,000ppm","Bedtime + one other time","Spit, don’t rinse","Sweet things at mealtimes only"],
  None,0,NAVY,"#fff",MINT,NAVY,"Source: NHS.","Compare teether prices at babysorted.com",line="rgba(255,255,255,.25)",photo_h=660,title_fs=58)
shot_pin(ROOT+"/out/l2",css(NAVY,"#fff",NAVY,"#fff"),l2)
l3=pin_hero(baby(23,1000,660,.5,.3,1.0),pin_tags("Parenting Tips","Baby Carriers"),"Babywearing: 5 safety checks",
  ["High on your chest","Close enough to kiss","Face in view, nose clear","Snug, held tight to you","Chin off chest, facing in"],
  MI,360,"#fff",NAVY,ROSE,NAVY,"Source: The Lullaby Trust, the UK safer baby sleep charity.","Compare baby carrier prices at babysorted.com",line=ROSE,photo_h=660,title_fs=60)
shot_pin(ROOT+"/out/l3",css("#fff",NAVY,NAVY,"#fff"),l3)
