# Price check: nursery furniture (Deals · Kids Furniture), Wed 30 Dec 2026, 09:00 (after the 29 Dec 20:00 post "Nursery furniture sets: 7 checks").
# Same product and colour at 2+ UK shops in the BabySorted catalog (same product_group_key, in stock). Prices read 28 Dec 2026 (re-check before scheduling):
#  Ickle Bubba Snowdon Classic 3 Piece Furniture Set White: Ickle Bubba £783, Kiddies Kingdom £999.99
#  Obaby Madison Swivel Glider Recliner Chair Chenille Mushroom: Kiddies Kingdom £392, Natural Baby Shower £490
#  Tutti Bambini Origin Wardrobe Cashmere: Tutti Bambini £360, Kiddies Kingdom £450
#  Obaby Nika Cot Bed Oak: Kiddies Kingdom £199, Natural Baby Shower £250
#  CuddleCo Burford Cot Bed Oak: CuddleCo £359.10, Natural Baby Shower £399, Kiddies Kingdom £399
# Buying advice only, no source labels. Photo 30 (cover, last slide, FB). Pin product-led (Pinterest test). White products shown on the
# white coupon from the shop's own white-background photo (no cut-out, no shadow) so white parts don't vanish.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from price_check import *
from dec28_lib import noshadow
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
DATE="28 Dec 2026"; PH=30
CSS=css(NAVY,"#fff",ROSE,NAVY)+".t2{box-shadow:inset 0 0 0 3px #fff}"
D=[("d_snowdon_w.jpg","Nursery sets","Ickle Bubba Snowdon Classic 3 Piece Set, White",783.00,"Ickle Bubba",999.99,"Kiddies Kingdom",470,2),
   ("d_madison.png","Nursing chairs","Obaby Madison Swivel Glider, Chenille Mushroom",392.00,"Kiddies Kingdom",490.00,"Natural Baby Shower",470,2),
   ("d_wardrobe_w.jpg","Wardrobes","Tutti Bambini Origin Wardrobe, Cashmere",360.00,"Tutti Bambini",450.00,"Kiddies Kingdom",500,2),
   ("d_nika.png","Cot beds","Obaby Nika Cot Bed, Oak",199.00,"Kiddies Kingdom",250.00,"Natural Baby Shower",400,2),
   ("d_burford.png","Cot beds","CuddleCo Burford Cot Bed, Oak",359.10,"CuddleCo",399.00,"Natural Baby Shower",400,3)]
IM={k:b(k,1000) for k,*_ in D}
MAX=max(d[5]-d[3] for d in D); MIN=min(d[5]-d[3] for d in D)
cover=pc_cover(baby(PH,1080,800,.53,.42,1.25),"Kids Furniture",f"Same nursery set, up to {gbp(MAX)} apart","5 nursery buys priced differently at UK shops this week.",MAX)
s2=intro("SETTING UP THE NURSERY?","Check the same piece at every shop","The same cot bed, chair or set, in the same colour, can cost a lot more at one UK shop than another.",
  f"ON BABYSORTED, {DATE.upper()}",f"5 nursery buys with a gap of {gbp(MIN)} to {gbp(MAX)}","Swipe to see them, then check the latest prices before you buy.")
T=[("Same pieces in the set","Check each shop’s set has the same cot bed, changer and wardrobe."),("Same finish","“White”, “Cashmere” and “Oak” can be priced differently."),
   ("Check delivery","Big furniture can cost more to deliver, or come weeks later."),("Mattress not included?","Add it to the price if the set doesn’t have one.")]
s8=tips("BEFORE YOU BUY","4 checks so a deal stays a deal",T)
last=hero_last(baby(PH,1080,760,.53,.4,1.1),"Compare prices before you buy","See every UK shop’s price for the same nursery furniture in one place.",ROSE,fg="#fff")
deals=[]
for i,d in enumerate(D):
    h=deal(i+1,len(D),IM[d[0]],d[1],d[2],d[3],d[4],d[5],d[6],d[7],DATE,d[8])
    deals.append(noshadow(h) if d[0].endswith(".jpg") else h)
render(ROOT+"/out/d",[cover,s2]+deals+[s8,last],"",CSS,"#fff")
pp=noshadow(pin_product("NURSERY FURNITURE PRICES UK",f"Same nursery set, up to {gbp(MAX)} cheaper at another shop",IM["d_snowdon_w.jpg"],440,"£783",f"Price on BabySorted, {DATE}",
  ["Snowdon 3 piece set: £216.99 apart","Madison glider chair: £98 apart","Origin wardrobe: £90 apart"],"+2 more gaps and 4 checks","Compare nursery furniture prices at babysorted.com",
  f"Lowest vs higher price for the same item at UK shops. Prices on BabySorted, {DATE}. Prices can change.",NAVY,"#fff","#fff",ROSE,NAVY,title_fs=58))
shot_pin(ROOT+"/out/d_pp",css(NAVY,"#fff",ROSE,NAVY),pp)
ff=fb_hero(baby(PH,1080,630,.53,.42,1.25),pin_tags("Deals","Kids Furniture"),f"Same nursery set, up to {gbp(MAX)} apart",
 ["Snowdon 3 piece set: £216.99","Madison glider chair: £98","Origin wardrobe: £90","Nika cot bed: £51","Burford cot bed: £39.90"],
 IM["d_madison.png"],250,NAVY,"#fff",ROSE,NAVY,f"Gap between the lowest and a higher UK shop price for the same item. Prices on BabySorted, {DATE}.","Compare prices at babysorted.com",line="#1d3a63",title_fs=54)
shot_fb(ROOT+"/out/d",css(NAVY,"#fff",ROSE,NAVY),ff)
