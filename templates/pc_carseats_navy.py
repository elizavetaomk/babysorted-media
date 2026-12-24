# Price check: car seats (Deals · Car Seats), Sun 27 Dec 2026, 09:00 (after the 26 Dec 20:00 post "Car seat after a crash").
# Same product and colour at 2 UK shops in the BabySorted catalog. Prices read 24 Dec 2026 (re-check before scheduling):
#  Doona X Car Seat & Stroller Ocean Blue: Doona £449 vs CuddleCo £549
#  Axkid Movekid Tar: Natural Baby Shower £295 vs Winstanleys Pramworld £355.50
#  Ickle Bubba Cirrus i-Size car seat & ISOFIX base Black: Kiddies Kingdom £139 vs Ickle Bubba £199
#  Cybex Sirona G3 Almond Beige: Natural Baby Shower £184 vs Cybex UK £239.95
#  Avionaut Stardust 360 Grey: Natural Baby Shower £297 vs Winstanleys Pramworld £349.95
# Buying advice only, no source labels. Photo 76 (cover, last slide, FB). Pin product-led (Pinterest test).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from price_check import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
DATE="24 Dec 2026"; PH=76
CSS=css(NAVY,"#fff",ROSE,NAVY)+".t2{box-shadow:inset 0 0 0 3px #fff}"
D=[("s_doona","Car seat &amp; stroller","Doona X, Ocean Blue",449.00,"Doona",549.00,"CuddleCo",430),
   ("s_movekid","Car seats","Axkid Movekid, Tar",295.00,"Natural Baby Shower",355.50,"Winstanleys Pramworld",470),
   ("s_cirrus","Infant seat + base","Ickle Bubba Cirrus i-Size with ISOFIX base, Black",139.00,"Kiddies Kingdom",199.00,"Ickle Bubba",420),
   ("s_sirona","Car seats","Cybex Sirona G3, Almond Beige",184.00,"Natural Baby Shower",239.95,"Cybex UK",420),
   ("s_stardust","Car seats","Avionaut Stardust 360, Grey",297.00,"Natural Baby Shower",349.95,"Winstanleys Pramworld",470)]
IM={k:b(k+".png",900) for k,*_ in D}
MAX=max(d[5]-d[3] for d in D); MIN=min(d[5]-d[3] for d in D)
cover=pc_cover(baby(PH,1080,800,.45,.42,1.15),"Car Seats",f"Same car seat, up to {gbp(MAX)} apart","5 car seats priced differently at UK shops this week.",MAX)
s2=intro("REPLACING A CAR SEAT?","Check the same seat at every shop","A new car seat is a big spend. The same seat, in the same colour, can cost a lot more at one UK shop than another.",
  f"ON BABYSORTED, {DATE.upper()}",f"5 car seats with a gap of {gbp(MIN)} to {gbp(MAX)}","Swipe to see them, then check the latest prices before you buy.")
T=[("Same seat, same version","“Plus”, “Pro” or “360” can be a different seat."),("Base or no base?","Some prices include the ISOFIX base, some don’t."),
   ("Check it fits your car","Look up the seat’s vehicle fit list before you buy."),("Check delivery and returns","A cheaper price can cost more to send back.")]
s8=tips("BEFORE YOU BUY","4 checks so a deal stays a deal",T)
last=hero_last(baby(PH,1080,760,.45,.4,1.15),"Compare prices before you buy","See every UK shop’s price for the same car seat in one place.",ROSE,fg="#fff")
render(ROOT+"/out/i",[cover,s2]+[deal(i+1,len(D),IM[d[0]],*d[1:],DATE) for i,d in enumerate(D)]+[s8,last],"",CSS,"#fff")
pp=pin_product("CAR SEAT PRICES UK",f"Same car seat, up to {gbp(MAX)} cheaper at another shop",IM["s_doona"],430,"£449",f"Price on BabySorted, {DATE}",
  ["Doona X: £100 apart","Axkid Movekid: £60.50 apart","Ickle Bubba Cirrus: £60 apart"],"+2 more gaps and 4 checks","Compare car seat prices at babysorted.com",
  f"Lowest vs higher price for the same seat at UK shops. Prices on BabySorted, {DATE}. Prices can change.",NAVY,"#fff","#fff",ROSE,NAVY,title_fs=68)
shot_pin(ROOT+"/out/i_pp",css(NAVY,"#fff",ROSE,NAVY),pp)
ff=fb_hero(baby(PH,1080,630,.45,.4,1.15),pin_tags("Deals","Car Seats"),f"Same car seat, up to {gbp(MAX)} apart",
 ["Doona X: £100","Axkid Movekid: £60.50","Ickle Bubba Cirrus: £60","Cybex Sirona G3: £55.95","Avionaut Stardust 360: £52.95"],
 IM["s_sirona"],220,NAVY,"#fff",ROSE,NAVY,f"Gap between two UK shops for the same seat. Prices on BabySorted, {DATE}.","Compare prices at babysorted.com",line="#1d3a63",title_fs=56)
shot_fb(ROOT+"/out/i",css(NAVY,"#fff",ROSE,NAVY),ff)
fs=fb_shops("SAME CAR SEAT, 2 PRICES","Doona X: £449 or £549?",IM["s_doona"],520,"Doona X Car Seat &amp; Stroller, Ocean Blue",[("Doona",449.00),("CuddleCo",549.00)],DATE)
shot_fb(ROOT+"/out/i_fbs",css(NAVY,"#fff",ROSE,NAVY),fs)
