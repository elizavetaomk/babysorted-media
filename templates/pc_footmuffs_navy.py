# Price check: footmuffs (Deals · Pushchairs), Sat 2 Jan 2027, 09:00 (after the Fri 1 Jan 20:00 post "Pushchair winter care: 7 checks").
# Same product and colour at 2+ UK shops in the BabySorted catalog (in stock). Prices read 1 Jan 2027 (re-check before scheduling):
#  iCandy Peach 7 Duo Pod Footmuff Dark Grey: Kiddies Kingdom £69.99, Natural Baby Shower £119 (same group key)
#  Silver Cross Nia Footmuff Onyx: Kiddies Kingdom £48.99, Natural Baby Shower £85 (same group key)
#  Cybex Gold Footmuff Black: Natural Baby Shower £75, Samuel Johnston £99.95 (same group key)
#  Bugaboo Footmuff Forest Green: Mamas & Papas £109.95, Kiddies Kingdom £124.95, Natural Baby Shower £129.95, Samuel Johnston £129.95
# Buying advice only, no source labels. Photo 56 (cover, last slide, FB). Pin product-led.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from price_check import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
DATE="1 Jan 2027"; PH=56
CSS=css(NAVY,"#fff",ROSE,NAVY)+".t2{box-shadow:inset 0 0 0 3px #fff}"
D=[('fm_icandy.png', 'Footmuffs', 'iCandy Peach 7 Duo Pod Footmuff, Dark Grey', 69.99, 'Kiddies Kingdom', 119.0, 'Natural Baby Shower', 560, 2), ('fm_nia.png', 'Footmuffs', 'Silver Cross Nia Footmuff, Onyx', 48.99, 'Kiddies Kingdom', 85.0, 'Natural Baby Shower', 560, 2), ('fm_cybex.png', 'Footmuffs', 'Cybex Gold Footmuff, Black', 75.0, 'Natural Baby Shower', 99.95, 'Samuel Johnston', 560, 2), ('fm_bugaboo.png', 'Footmuffs', 'Bugaboo Footmuff, Forest Green', 109.95, 'Mamas &amp; Papas', 129.95, 'Natural Baby Shower', 560, 4)]
IM={k:b(k,1000) for k,*_ in D}
MAX=max(d[5]-d[3] for d in D); MIN=min(d[5]-d[3] for d in D)
cover=pc_cover(baby(PH,1080,800,0.45,0.27,1.0),"Pushchairs",f"Same footmuff, up to {gbp(MAX)} apart","4 footmuffs priced differently at UK shops this week.",MAX)
s2=intro("BUYING A FOOTMUFF THIS WINTER?","Check the same footmuff at every shop","The same footmuff, in the same colour, can cost a lot more at one UK shop than another.",
  f"ON BABYSORTED, {DATE.upper()}",f"4 footmuffs with a gap of {gbp(MIN)} to {gbp(MAX)}","Swipe to see them, then check the latest prices before you buy.")
T=[('Fits your pushchair?', 'Some footmuffs fit one brand only. Check it lists your model.'), ('Harness slots', 'Check the slots work with a 5-point harness.'), ('Same colour', 'Shops can price colours of the same footmuff differently.'), ('Delivery and returns', 'Add delivery to the price before you compare.')]
s7=tips("BEFORE YOU BUY","4 checks so a deal stays a deal",T)
last=hero_last(baby(PH,1080,760,0.45,0.27,1.0),"Compare prices before you buy","See every UK shop’s price for the same footmuff in one place.",ROSE,fg="#fff")
deals=[deal(i+1,len(D),IM[d[0]],d[1],d[2],d[3],d[4],d[5],d[6],d[7],DATE,d[8]) for i,d in enumerate(D)]
render(ROOT+"/out/j",[cover,s2]+deals+[s7,last],"",CSS,"#fff")
pp=pin_product("FOOTMUFF PRICES UK",f"Same footmuff, up to {gbp(MAX)} cheaper at another shop",IM["fm_icandy.png"],440,"£69.99",f"Price on BabySorted, {DATE}",
  ['iCandy Peach 7 footmuff: £49.01 apart', 'Silver Cross Nia: £36.01 apart', 'Cybex Gold footmuff: £24.95 apart'],"+1 more gap and 4 checks","Compare footmuff prices at babysorted.com",
  f"Lowest vs higher price for the same product at UK shops. Prices on BabySorted, {DATE}. Prices can change.",NAVY,"#fff","#fff",ROSE,NAVY,title_fs=58)
shot_pin(ROOT+"/out/j_pp",css(NAVY,"#fff",ROSE,NAVY),pp)
ff=fb_hero(baby(PH,1080,630,0.45,0.27,1.0),pin_tags("Deals","Pushchairs"),f"Same footmuff, up to {gbp(MAX)} apart",
 ['iCandy Peach 7 Duo Pod, Dark Grey: £49.01', 'Silver Cross Nia, Onyx: £36.01', 'Cybex Gold, Black: £24.95', 'Bugaboo, Forest Green: £20'],
 IM["fm_bugaboo.png"],240,NAVY,"#fff",ROSE,NAVY,f"Gap between the lowest and a higher UK shop price for the same product. Prices on BabySorted, {DATE}.","Compare prices at babysorted.com",line="#1d3a63",title_fs=54)
shot_fb(ROOT+"/out/j",css(NAVY,"#fff",ROSE,NAVY),ff)
