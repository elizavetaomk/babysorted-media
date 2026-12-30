# Price check: changing bags (Deals · Bags & Storage), Fri 1 Jan 2027, 09:00 (after the 31 Dec 20:00 post "Nappy rash: 7 NHS tips").
# Same product and colour at 2+ UK shops in the BabySorted catalog (in stock). Prices read 30 Dec 2026 (re-check before scheduling):
#  iCandy Peach 7 Changing Bag Dark Grey: Kiddies Kingdom £79, Natural Baby Shower £125 (same group key)
#  Avery Row Baby Changing Backpack Oyster: Avery Row £120, Natural Baby Shower £136, Soren's House £160 (checked by name)
#  Bugaboo Changing Backpack Cocoa Brown: Natural Baby Shower £112.46, Mamas & Papas £149.95, Samuel Johnston £149.95, Kiddies Kingdom £149.95
#  UPPAbaby Changing Backpack Noa: Samuel Johnston £119.90, Kiddies Kingdom £149.99 (same group key)
# Buying advice only, no source labels. Photo 23 (cover, last slide, FB). Pin product-led.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from price_check import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
DATE="30 Dec 2026"; PH=23
CSS=css(NAVY,"#fff",ROSE,NAVY)+".t2{box-shadow:inset 0 0 0 3px #fff}"
D=[("h_icandy.png","Changing bags","iCandy Peach 7 Changing Bag, Dark Grey",79.00,"Kiddies Kingdom",125.00,"Natural Baby Shower",470,2),
   ("h_avery.png","Changing backpacks","Avery Row Changing Backpack, Oyster",120.00,"Avery Row",160.00,"Soren’s House",440,3),
   ("h_bugaboo.png","Changing backpacks","Bugaboo Changing Backpack, Cocoa Brown",112.46,"Natural Baby Shower",149.95,"Mamas &amp; Papas",470,4),
   ("h_uppa.png","Changing backpacks","UPPAbaby Changing Backpack, Noa",119.90,"Samuel Johnston",149.99,"Kiddies Kingdom",470,2)]
IM={k:b(k,1000) for k,*_ in D}
MAX=max(d[5]-d[3] for d in D); MIN=min(d[5]-d[3] for d in D)
cover=pc_cover(baby(PH,1080,800,.5,.3,1.0),"Bags &amp; Storage",f"Same changing bag, up to {gbp(MAX)} apart","4 changing bags priced differently at UK shops this week.",MAX)
s2=intro("BUYING A CHANGING BAG?","Check the same bag at every shop","The same changing bag, in the same colour, can cost a lot more at one UK shop than another.",
  f"ON BABYSORTED, {DATE.upper()}",f"4 changing bags with a gap of {gbp(MIN)} to {gbp(MAX)}","Swipe to see them, then check the latest prices before you buy.")
T=[("Same colour","Shops can price colours of the same bag differently."),("What’s in the box?","Changing mat, bottle pouch, buggy straps: check each listing."),
   ("Fits your pushchair?","Check the straps or clips work with your buggy."),("Delivery and returns","Add delivery to the price before you compare.")]
s7=tips("BEFORE YOU BUY","4 checks so a deal stays a deal",T)
last=hero_last(baby(PH,1080,760,.5,.3,1.0),"Compare prices before you buy","See every UK shop’s price for the same changing bag in one place.",ROSE,fg="#fff")
deals=[deal(i+1,len(D),IM[d[0]],d[1],d[2],d[3],d[4],d[5],d[6],d[7],DATE,d[8]) for i,d in enumerate(D)]
render(ROOT+"/out/h",[cover,s2]+deals+[s7,last],"",CSS,"#fff")
pp=pin_product("CHANGING BAG PRICES UK",f"Same changing bag, up to {gbp(MAX)} cheaper at another shop",IM["h_icandy.png"],440,"£79",f"Price on BabySorted, {DATE}",
  ["iCandy Peach 7 bag: £46 apart","Avery Row backpack: £40 apart","Bugaboo backpack: £37.49 apart"],"+1 more gap and 4 checks","Compare changing bag prices at babysorted.com",
  f"Lowest vs higher price for the same bag at UK shops. Prices on BabySorted, {DATE}. Prices can change.",NAVY,"#fff","#fff",ROSE,NAVY,title_fs=58)
shot_pin(ROOT+"/out/h_pp",css(NAVY,"#fff",ROSE,NAVY),pp)
ff=fb_hero(baby(PH,1080,630,.5,.28,1.0),pin_tags("Deals","Bags &amp; Storage"),f"Same changing bag, up to {gbp(MAX)} apart",
 ["iCandy Peach 7 bag, Dark Grey: £46","Avery Row backpack, Oyster: £40","Bugaboo backpack, Cocoa: £37.49","UPPAbaby backpack, Noa: £30.09"],
 IM["h_avery.png"],240,NAVY,"#fff",ROSE,NAVY,f"Gap between the lowest and a higher UK shop price for the same bag. Prices on BabySorted, {DATE}.","Compare prices at babysorted.com",line="#1d3a63",title_fs=54)
shot_fb(ROOT+"/out/h",css(NAVY,"#fff",ROSE,NAVY),ff)
