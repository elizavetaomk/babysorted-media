# Price check: high chairs (Deals · High Chairs), Mon 28 Dec 2026, 09:00 (after the 27 Dec 20:00 post "High chair at 6 months").
# Same product and colour at 2+ UK shops in the BabySorted catalog. Prices read 24 Dec 2026 (re-check before scheduling):
#  Tutti Bambini Nova Maison 7 in 1 Truffle: Tutti Bambini £84.50, Kiddies Kingdom £109.99, Winstanleys Pramworld £124.95 (re-read 25 Dec: KK fell from £129)
#  Ickle Bubba Switch Pearl Grey: Ickle Bubba £59, Winstanleys Pramworld £79, Kiddies Kingdom £99
#  Maxi-Cosi Ava Plus Elegance Beige: Mamas & Papas £109.95, Kiddies Kingdom £139.99
#  Mamas & Papas Juice Croissant: Mamas & Papas £79, Winstanleys Pramworld £99
#  Joie Mimzy Snacker Cosmo Tan: Kiddies Kingdom £39.99, Samuel Johnston £42.50, Mamas & Papas £50, Winstanleys Pramworld £50, The Nursery Store £59.95
# Buying advice only, no source labels. Photo 73 (cover, last slide, FB). Pin product-led (Pinterest test).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from price_check import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
DATE="25 Dec 2026"; PH=73
CSS=css(NAVY,"#fff",ROSE,NAVY)+".t2{box-shadow:inset 0 0 0 3px #fff}"
D=[("h_nova","High chairs","Tutti Bambini Nova Maison 7 in 1, Truffle",84.50,"Tutti Bambini",124.95,"Winstanleys Pramworld",470,3),
   ("h_switch","High chairs","Ickle Bubba Switch, Pearl Grey",59.00,"Ickle Bubba",99.00,"Kiddies Kingdom",470,3),
   ("h_ava","High chairs","Maxi-Cosi Ava Plus, Elegance Beige",109.95,"Mamas &amp; Papas",139.99,"Kiddies Kingdom",470,2),
   ("h_juice","High chairs","Mamas &amp; Papas Juice, Croissant",79.00,"Mamas &amp; Papas",99.00,"Winstanleys Pramworld",470,2),
   ("h_mimzy","High chairs","Joie Mimzy Snacker, Cosmo Tan",39.99,"Kiddies Kingdom",59.95,"The Nursery Store",470,5)]
IM={k:b(k+".png",900) for k,*_ in D}
MAX=max(d[5]-d[3] for d in D); MIN=min(d[5]-d[3] for d in D)
cover=pc_cover(baby(PH,1080,800,.62,.42,1.1),"High Chairs",f"Same high chair, up to {gbp(MAX)} apart","5 high chairs priced differently at UK shops this week.",MAX)
s2=intro("STARTING SOLIDS?","Check the same high chair at every shop","The same high chair, in the same colour, can cost a lot more at one UK shop than another. One is on sale at 5 shops.",
  f"ON BABYSORTED, {DATE.upper()}",f"5 high chairs with a gap of {gbp(MIN)} to {gbp(MAX)}","Swipe to see them, then check the latest prices before you buy.")
T=[("Same model, same colour","“Plus”, “7 in 1” or a new colour can be a different price."),("Check what’s included","A tray, cushion or baby insert can be extra."),
   ("Check it folds for your space","Measure where it will live and where it will be stored."),("Check delivery and returns","A cheaper price can cost more to send back.")]
s8=tips("BEFORE YOU BUY","4 checks so a deal stays a deal",T)
last=hero_last(baby(PH,1080,760,.62,.42,1.1),"Compare prices before you buy","See every UK shop’s price for the same high chair in one place.",ROSE,fg="#fff")
render(ROOT+"/out/k",[cover,s2]+[deal(i+1,len(D),IM[d[0]],d[1],d[2],d[3],d[4],d[5],d[6],d[7],DATE,d[8]) for i,d in enumerate(D)]+[s8,last],"",CSS,"#fff")
pp=pin_product("HIGH CHAIR PRICES UK",f"Same high chair, up to {gbp(MAX)} cheaper at another shop",IM["h_nova"],470,"£84.50",f"Price on BabySorted, {DATE}",
  ["Nova Maison 7 in 1: £40.45 apart","Ickle Bubba Switch: £40 apart","Maxi-Cosi Ava Plus: £30.04 apart"],"+2 more gaps and 4 checks","Compare high chair prices at babysorted.com",
  f"Lowest vs higher price for the same high chair at UK shops. Prices on BabySorted, {DATE}. Prices can change.",NAVY,"#fff","#fff",ROSE,NAVY,title_fs=58)
shot_pin(ROOT+"/out/k_pp",css(NAVY,"#fff",ROSE,NAVY),pp)
ff=fb_hero(baby(PH,1080,630,.62,.42,1.1),pin_tags("Deals","High Chairs"),f"Same high chair, up to {gbp(MAX)} apart",
 ["Nova Maison 7 in 1: £40.45","Ickle Bubba Switch: £40","Maxi-Cosi Ava Plus: £30.04","M&amp;P Juice: £20","Joie Mimzy Snacker: £19.96"],
 IM["h_ava"],260,NAVY,"#fff",ROSE,NAVY,f"Gap between the lowest and a higher UK shop price for the same high chair. Prices on BabySorted, {DATE}.","Compare prices at babysorted.com",line="#1d3a63",title_fs=54)
shot_fb(ROOT+"/out/k",css(NAVY,"#fff",ROSE,NAVY),ff)
fs=fb_shops("SAME HIGH CHAIR, 5 SHOPS","1 high chair, 5 shops",IM["h_mimzy"],330,"Joie Mimzy Snacker Highchair, Cosmo Tan",
  [("Kiddies Kingdom",39.99),("Samuel Johnston",42.50),("Mamas &amp; Papas",50.00),("Winstanleys Pramworld",50.00),("The Nursery Store",59.95)],DATE)
shot_fb(ROOT+"/out/k_fbs",css(NAVY,"#fff",ROSE,NAVY),fs)
