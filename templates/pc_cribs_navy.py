# Price check: bedside cribs (Deals · Kids Furniture), Thu 31 Dec 2026, 09:00 (after the 30 Dec 20:00 post "Bedside crib: 7 safety checks").
# Same product and colour at 2+ UK shops in the BabySorted catalog (in stock). Prices read 30 Dec 2026 (re-check before scheduling):
#  Tutti Bambini CoZee Air 2 Bedside Crib Soft Walnut / Cocoa: Kiddies Kingdom £159.43, Natural Baby Shower £189, Tutti Bambini £189
#    (the catalog does not group the KK listing, "Soft Waltnut/Cocoa"; same crib and colour, checked by name)
#  Obaby Cloud Bedside Crib Sage: Kiddies Kingdom £116, Natural Baby Shower £145 (same group key)
#  Tutti Bambini CoZee Zen Bedside Crib Sand: Kiddies Kingdom £105.83, Natural Baby Shower £129, Tutti Bambini £129 (same group key)
#  Chicco Next2Me Essential Starter Bundle Dune Re_Lux: Chicco UK £159, Kiddies Kingdom £169 (checked by name)
# Buying advice only, no source labels. Photo 62 (cover, last slide, FB): girl sitting on grass, no sleep setting. Pin product-led.
# Product photos from the shops' white-background shots (mesh sides go see-through in a cut-out), shown without shadow on white coupons.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from price_check import *
from dec28_lib import noshadow
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
DATE="30 Dec 2026"; PH=62
CSS=css(NAVY,"#fff",ROSE,NAVY)+".t2{box-shadow:inset 0 0 0 3px #fff}"
D=[("f_air2_w.jpg","Bedside cribs","Tutti Bambini CoZee Air 2, Soft Walnut / Cocoa",159.43,"Kiddies Kingdom",189.00,"Natural Baby Shower",470,3),
   ("f_cloud_w.jpg","Bedside cribs","Obaby Cloud Bedside Crib, Sage",116.00,"Kiddies Kingdom",145.00,"Natural Baby Shower",470,2),
   ("f_zen_w.jpg","Bedside cribs","Tutti Bambini CoZee Zen, Sand",105.83,"Kiddies Kingdom",129.00,"Natural Baby Shower",470,3),
   ("f_next_w.jpg","Crib bundles","Chicco Next2Me Essential Starter Bundle, Dune",159.00,"Chicco",169.00,"Kiddies Kingdom",470,2)]
IM={k:b(k,1000) for k,*_ in D}
MAX=max(d[5]-d[3] for d in D); MIN=min(d[5]-d[3] for d in D)
cover=pc_cover(baby(PH,1080,800,.5,.32,1.1),"Kids Furniture",f"Same bedside crib, up to {gbp(MAX)} apart","4 bedside cribs priced differently at UK shops this week.",MAX)
s2=intro("BUYING A BEDSIDE CRIB?","Check the same crib at every shop","The same bedside crib, in the same colour, can cost more at one UK shop than another.",
  f"ON BABYSORTED, {DATE.upper()}",f"4 bedside cribs with a gap of {gbp(MIN)} to {gbp(MAX)}","Swipe to see them, then check the latest prices before you buy.")
T=[("Same colour, same version","“Air 2” and “Air”, or “Sand” and “Sage”, are priced differently."),("Crib or bundle?","Check if the mattress, sheets or protector are in the box."),
   ("Fits your bed?","Check the bed height range on the listing before you pay."),("Delivery and returns","A big box can cost more to send back. Read the terms.")]
s7=tips("BEFORE YOU BUY","4 checks so a deal stays a deal",T)
last=hero_last(baby(PH,1080,760,.5,.32,1.0),"Compare prices before you buy","See every UK shop’s price for the same bedside crib in one place.",ROSE,fg="#fff")
deals=[noshadow(deal(i+1,len(D),IM[d[0]],d[1],d[2],d[3],d[4],d[5],d[6],d[7],DATE,d[8])) for i,d in enumerate(D)]
render(ROOT+"/out/f",[cover,s2]+deals+[s7,last],"",CSS,"#fff")
pp=noshadow(pin_product("BEDSIDE CRIB PRICES UK",f"Same bedside crib, up to {gbp(MAX)} cheaper at another shop",IM["f_air2_w.jpg"],440,"£159.43",f"Price on BabySorted, {DATE}",
  ["CoZee Air 2: £29.57 apart","Obaby Cloud: £29 apart","CoZee Zen: £23.17 apart"],"+1 more gap and 4 checks","Compare bedside crib prices at babysorted.com",
  f"Lowest vs higher price for the same crib at UK shops. Prices on BabySorted, {DATE}. Prices can change.",NAVY,"#fff","#fff",ROSE,NAVY,title_fs=58))
shot_pin(ROOT+"/out/f_pp",css(NAVY,"#fff",ROSE,NAVY),pp)
ff=fb_hero(baby(PH,1080,630,.5,.33,1.0),pin_tags("Deals","Kids Furniture"),f"Same bedside crib, up to {gbp(MAX)} apart",
 ["CoZee Air 2, Walnut: £29.57","Obaby Cloud, Sage: £29","CoZee Zen, Sand: £23.17","Next2Me Essential bundle: £10"],
 b("f_air2.png",700),250,NAVY,"#fff",ROSE,NAVY,f"Gap between the lowest and a higher UK shop price for the same crib. Prices on BabySorted, {DATE}.","Compare prices at babysorted.com",line="#1d3a63",title_fs=54)
shot_fb(ROOT+"/out/f",css(NAVY,"#fff",ROSE,NAVY),ff)
