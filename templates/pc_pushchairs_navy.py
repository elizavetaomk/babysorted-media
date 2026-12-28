# Price check: pushchairs (Deals · Pushchairs), Tue 29 Dec 2026, 09:00 (after the 28 Dec 20:00 post "Buying a pram in the January sales").
# Same product and colour at 2+ UK shops in the BabySorted catalog (same product_group_key, in stock). Prices read 28 Dec 2026 (re-check before scheduling):
#  Cosatto Wow 3 Rotating Everything Bundle Whisper: Winstanleys Pramworld £799.95, Kiddies Kingdom £1,199.95
#  Cybex Balios + Fold Cot Ultimate Travel System Bundle Almond Beige: Winstanleys Pramworld £1,099.95, Kiddies Kingdom £1,299.70
#  egg 3 Stroller Mink: Winstanleys Pramworld £703, Kiddies Kingdom £879
#  Ergobaby Metro 3 Compact Stroller Natural Beige: Winstanleys Pramworld £219.90, Natural Baby Shower £369.90
#  iCandy Pip Compact Pushchair Sage: Samuel Johnston £327, Natural Baby Shower £327.60, Winstanleys Pramworld £364
# Buying advice only, no source labels. Photo 78 (cover, last slide, FB). Pin product-led (Pinterest test). FB "one product, every shop" sample: iCandy Pip.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from price_check import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
DATE="28 Dec 2026"; PH=78
CSS=css(NAVY,"#fff",ROSE,NAVY)+".t2{box-shadow:inset 0 0 0 3px #fff}"
D=[("b_wow","Pushchair bundles","Cosatto Wow 3 Everything Bundle, Whisper",799.95,"Winstanleys Pramworld",1199.95,"Kiddies Kingdom",470,2),
   ("a_balios","Travel systems","Cybex Balios + Fold Cot Ultimate Bundle, Almond Beige",1099.95,"Winstanleys Pramworld",1299.70,"Kiddies Kingdom",470,2),
   ("b_egg","Pushchairs","egg 3 Stroller, Mink",703.00,"Winstanleys Pramworld",879.00,"Kiddies Kingdom",470,2),
   ("b_metro","Compact strollers","Ergobaby Metro 3, Natural Beige",219.90,"Winstanleys Pramworld",369.90,"Natural Baby Shower",470,2),
   ("b_pip","Compact strollers","iCandy Pip, Sage",327.00,"Samuel Johnston",364.00,"Winstanleys Pramworld",400,3)]
IM={k:b(k+".png",900) for k,*_ in D}
MAX=max(d[5]-d[3] for d in D); MIN=min(d[5]-d[3] for d in D)
cover=pc_cover(baby(PH,1080,800,.55,.42,1.15),"Pushchairs",f"Same pushchair, up to {gbp(MAX)} apart","5 pushchairs priced differently at UK shops this week.",MAX)
s2=intro("JANUARY SALES?","Check the same pushchair at every shop","The same pushchair, in the same colour, can cost a lot more at one UK shop than another, even in the sales.",
  f"ON BABYSORTED, {DATE.upper()}",f"5 pushchairs with a gap of {gbp(MIN)} to {gbp(MAX)}","Swipe to see them, then check the latest prices before you buy.")
T=[("Same bundle, same parts","Count what’s in an “Everything” or “Ultimate” bundle at each shop."),("Same version","“3”, “S” or “Plus” can be a different model and price."),
   ("Check delivery and returns","A cheaper price can cost more to send back."),("Check the date on the price","Sale prices change fast. Check again on the day you buy.")]
s8=tips("BEFORE YOU BUY","4 checks so a deal stays a deal",T)
last=hero_last(baby(PH,1080,760,.55,.42,1.05),"Compare prices before you buy","See every UK shop’s price for the same pushchair in one place.",ROSE,fg="#fff")
render(ROOT+"/out/b",[cover,s2]+[deal(i+1,len(D),IM[d[0]],d[1],d[2],d[3],d[4],d[5],d[6],d[7],DATE,d[8]) for i,d in enumerate(D)]+[s8,last],"",CSS,"#fff")
pp=pin_product("PUSHCHAIR PRICES UK",f"Same pushchair, up to {gbp(MAX)} cheaper at another shop",IM["b_egg"],470,"£703",f"Price on BabySorted, {DATE}",
  ["Cosatto Wow 3 bundle: £400 apart","Cybex Balios bundle: £199.75 apart","egg 3 Stroller: £176 apart"],"+2 more gaps and 4 checks","Compare pushchair prices at babysorted.com",
  f"Lowest vs higher price for the same pushchair at UK shops. Prices on BabySorted, {DATE}. Prices can change.",NAVY,"#fff","#fff",ROSE,NAVY,title_fs=58)
shot_pin(ROOT+"/out/b_pp",css(NAVY,"#fff",ROSE,NAVY),pp)
ff=fb_hero(baby(PH,1080,630,.55,.42,1.15),pin_tags("Deals","Pushchairs"),f"Same pushchair, up to {gbp(MAX)} apart",
 ["Cosatto Wow 3 bundle: £400","Cybex Balios bundle: £199.75","egg 3 Stroller: £176","Ergobaby Metro 3: £150","iCandy Pip: £37"],
 IM["b_metro"],280,NAVY,"#fff",ROSE,NAVY,f"Gap between the lowest and a higher UK shop price for the same pushchair. Prices on BabySorted, {DATE}.","Compare prices at babysorted.com",line="#1d3a63",title_fs=54)
shot_fb(ROOT+"/out/b",css(NAVY,"#fff",ROSE,NAVY),ff)
fs=fb_shops("SAME PUSHCHAIR, 3 SHOPS","1 pushchair, 3 shops",IM["b_pip"],380,"iCandy Pip Compact Pushchair, Sage",
  [("Samuel Johnston",327.00),("Natural Baby Shower",327.60),("Winstanleys Pramworld",364.00)],DATE)
shot_fb(ROOT+"/out/b_fbs",css(NAVY,"#fff",ROSE,NAVY),fs)
