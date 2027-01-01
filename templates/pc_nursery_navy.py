# Price check: nursery furniture (Deals · Kids Furniture), Mon 4 Jan 2027, 09:00 (after the Sun 3 Jan 20:00 post "Nursery wardrobe: 7 checks").
# Same product and colour at 2+ UK shops in the BabySorted catalog (in stock). None of these were in the 30 Dec nursery price check or Boxing Day post.
# Prices read 1 Jan 2027 (re-check before scheduling):
#  Tutti Bambini Fuori Chest Changer White Sand & Warm Walnut: Tutti Bambini £180, Kiddies Kingdom £342 (checked by name)
#  Obaby Maya Cot Bed Slate/Natural: Kiddies Kingdom £259, Natural Baby Shower £340 (checked by name)
#  Tutti Bambini Hallee Wardrobe Pickled Oak / Sage Weave: Tutti Bambini £290, Natural Baby Shower £350 (same group key)
#  Tutti Bambini Oscar Luxe Rocking Chair & Footstool Teddy Sage: Kiddies Kingdom £189, Natural Baby Shower £229, Tutti Bambini £229
# Buying advice only, no source labels. Photo 41 (cover, last slide, FB; adult bed: fine here, no sleep or falls advice). Pin product-led.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from price_check import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
DATE="1 Jan 2027"; PH=41
CSS=css(NAVY,"#fff",ROSE,NAVY)+".t2{box-shadow:inset 0 0 0 3px #fff}"
D=[('n_fuori.png', 'Chest changers', 'Tutti Bambini Fuori Chest Changer, White Sand &amp; Warm Walnut', 180.0, 'Tutti Bambini', 342.0, 'Kiddies Kingdom', 520, 2), ('n_maya.png', 'Cot beds', 'Obaby Maya Cot Bed, Slate &amp; Natural', 259.0, 'Kiddies Kingdom', 340.0, 'Natural Baby Shower', 440, 2), ('n_hallee.png', 'Wardrobes', 'Tutti Bambini Hallee Wardrobe, Pickled Oak &amp; Sage', 290.0, 'Tutti Bambini', 350.0, 'Natural Baby Shower', 560, 2), ('n_oscar.png', 'Nursing chairs', 'Tutti Bambini Oscar Luxe Rocking Chair &amp; Footstool, Teddy Sage', 189.0, 'Kiddies Kingdom', 229.0, 'Natural Baby Shower', 500, 3)]
IM={k:b(k,1000) for k,*_ in D}
MAX=max(d[5]-d[3] for d in D); MIN=min(d[5]-d[3] for d in D)
cover=pc_cover(baby(PH,1080,800,0.53,0.5,1.25),"Kids Furniture",f"Same nursery piece, up to {gbp(MAX)} apart","4 nursery pieces priced differently at UK shops this week.",MAX)
s2=intro("FURNISHING A NURSERY?","Check the same piece at every shop","The same cot bed, chest or chair, in the same finish, can cost a lot more at one UK shop than another.",
  f"ON BABYSORTED, {DATE.upper()}",f"4 nursery pieces with a gap of {gbp(MIN)} to {gbp(MAX)}","Swipe to see them, then check the latest prices before you buy.")
T=[('Same finish', 'Shops can price finishes of the same range differently.'), ('Mattress included?', 'Cot beds rarely include one: check the listing.'), ('Delivery and assembly', 'Big pieces can add delivery or building costs.'), ('Returns on big items', 'Check who pays to send furniture back.')]
s7=tips("BEFORE YOU BUY","4 checks so a deal stays a deal",T)
last=hero_last(baby(PH,1080,760,0.53,0.5,1.25),"Compare prices before you buy","See every UK shop’s price for the same nursery furniture in one place.",ROSE,fg="#fff")
deals=[deal(i+1,len(D),IM[d[0]],d[1],d[2],d[3],d[4],d[5],d[6],d[7],DATE,d[8]) for i,d in enumerate(D)]
render(ROOT+"/out/n",[cover,s2]+deals+[s7,last],"",CSS,"#fff")
pp=pin_product("NURSERY FURNITURE PRICES UK",f"Same nursery furniture, up to {gbp(MAX)} cheaper at another shop",IM["n_oscar.png"],440,"£189",f"Price on BabySorted, {DATE}",
  ['Fuori chest changer: £162 apart', 'Obaby Maya cot bed: £81 apart', 'Hallee wardrobe: £60 apart'],"+1 more gap and 4 checks","Compare nursery furniture prices at babysorted.com",
  f"Lowest vs higher price for the same product at UK shops. Prices on BabySorted, {DATE}. Prices can change.",NAVY,"#fff","#fff",ROSE,NAVY,title_fs=58)
shot_pin(ROOT+"/out/n_pp",css(NAVY,"#fff",ROSE,NAVY),pp)
ff=fb_hero(baby(PH,1080,630,0.53,0.5,1.25),pin_tags("Deals","Kids Furniture"),f"Same nursery furniture, up to {gbp(MAX)} apart",
 ['Fuori chest changer: £162', 'Obaby Maya cot bed: £81', 'Hallee wardrobe: £60', 'Oscar Luxe rocking chair: £40'],
 IM["n_oscar.png"],240,NAVY,"#fff",ROSE,NAVY,f"Gap between the lowest and a higher UK shop price for the same product. Prices on BabySorted, {DATE}.","Compare prices at babysorted.com",line="#1d3a63",title_fs=54)
shot_fb(ROOT+"/out/n",css(NAVY,"#fff",ROSE,NAVY),ff)
