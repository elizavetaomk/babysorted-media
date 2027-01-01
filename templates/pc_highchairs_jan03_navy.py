# Price check: high chairs (Deals · High Chairs), Sun 3 Jan 2027, 09:00 (after the Sat 2 Jan 20:00 post "Gagging or choking?", which shows a high chair).
# Same product and colour at 2+ UK shops in the BabySorted catalog (in stock). None of these were in the 28 Dec high chair price check.
# Prices read 1 Jan 2027 (re-check before scheduling):
#  Cosatto Noodle 0+ Highchair Midnight Jungle: Cosatto £89.95, Kiddies Kingdom £139.95 (checked by name)
#  UPPAbaby Ciro Highchair Caleb: Natural Baby Shower £110, Winstanleys Pramworld £150 (checked by name)
#  Cosatto Pip 0+ Highchair Lollop: Winstanleys Pramworld £69.95, Kiddies Kingdom £99.95 (same group key)
#  Silver Cross Gourmet Highchair Black: Kiddies Kingdom £109, Winstanleys Pramworld £135 (same group key)
# Buying advice only, no source labels. Photo 06 (cover, last slide, FB). Pin product-led.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from price_check import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
DATE="1 Jan 2027"; PH=6
CSS=css(NAVY,"#fff",ROSE,NAVY)+".t2{box-shadow:inset 0 0 0 3px #fff}"
D=[('j_noodle.png', 'High chairs', 'Cosatto Noodle 0+ Highchair, Midnight Jungle', 89.95, 'Cosatto', 139.95, 'Kiddies Kingdom', 580, 2), ('j_ciro.png', 'High chairs', 'UPPAbaby Ciro Highchair, Caleb', 110.0, 'Natural Baby Shower', 150.0, 'Winstanleys Pramworld', 580, 2), ('j_pip.png', 'High chairs', 'Cosatto Pip 0+ Highchair, Lollop', 69.95, 'Winstanleys Pramworld', 99.95, 'Kiddies Kingdom', 580, 2), ('j_gourmet.png', 'High chairs', 'Silver Cross Gourmet Highchair, Black', 109.0, 'Kiddies Kingdom', 135.0, 'Winstanleys Pramworld', 580, 2)]
IM={k:b(k,1000) for k,*_ in D}
MAX=max(d[5]-d[3] for d in D); MIN=min(d[5]-d[3] for d in D)
cover=pc_cover(baby(PH,1080,800,0.62,0.56,1.9),"High Chairs",f"Same high chair, up to {gbp(MAX)} apart","4 high chairs priced differently at UK shops this week.",MAX)
s2=intro("BUYING A HIGH CHAIR?","Check the same high chair at every shop","The same high chair, in the same colour, can cost a lot more at one UK shop than another.",
  f"ON BABYSORTED, {DATE.upper()}",f"4 high chairs with a gap of {gbp(MIN)} to {gbp(MAX)}","Swipe to see them, then check the latest prices before you buy.")
T=[('Same colour and pattern', 'Shops can price the same chair in different colours differently.'), ('What’s in the box?', 'Tray, insert, cushion: check each listing.'), ('Fits your table and room', 'Check the size when open and folded.'), ('Delivery and returns', 'Add delivery to the price before you compare.')]
s7=tips("BEFORE YOU BUY","4 checks so a deal stays a deal",T)
last=hero_last(baby(PH,1080,760,0.62,0.56,1.9),"Compare prices before you buy","See every UK shop’s price for the same high chair in one place.",ROSE,fg="#fff")
deals=[deal(i+1,len(D),IM[d[0]],d[1],d[2],d[3],d[4],d[5],d[6],d[7],DATE,d[8]) for i,d in enumerate(D)]
render(ROOT+"/out/l",[cover,s2]+deals+[s7,last],"",CSS,"#fff")
pp=pin_product("HIGH CHAIR PRICES UK",f"Same high chair, up to {gbp(MAX)} cheaper at another shop",IM["j_noodle.png"],440,"£89.95",f"Price on BabySorted, {DATE}",
  ['Cosatto Noodle 0+: £50 apart', 'UPPAbaby Ciro: £40 apart', 'Cosatto Pip 0+: £30 apart'],"+1 more gap and 4 checks","Compare high chair prices at babysorted.com",
  f"Lowest vs higher price for the same product at UK shops. Prices on BabySorted, {DATE}. Prices can change.",NAVY,"#fff","#fff",ROSE,NAVY,title_fs=58)
shot_pin(ROOT+"/out/l_pp",css(NAVY,"#fff",ROSE,NAVY),pp)
ff=fb_hero(baby(PH,1080,630,0.62,0.56,1.9),pin_tags("Deals","High Chairs"),f"Same high chair, up to {gbp(MAX)} apart",
 ['Cosatto Noodle 0+, Midnight Jungle: £50', 'UPPAbaby Ciro, Caleb: £40', 'Cosatto Pip 0+, Lollop: £30', 'Silver Cross Gourmet, Black: £26'],
 IM["j_ciro.png"],240,NAVY,"#fff",ROSE,NAVY,f"Gap between the lowest and a higher UK shop price for the same product. Prices on BabySorted, {DATE}.","Compare prices at babysorted.com",line="#1d3a63",title_fs=54)
shot_fb(ROOT+"/out/l",css(NAVY,"#fff",ROSE,NAVY),ff)
