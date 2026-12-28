# Pink "tape measure" layout (28 Dec 2026): pink bg, white panel with a mint tape-measure strip, navy round number, navy text.
# Used for: Nursery furniture sets: 7 checks before you buy (Buying guide · Kids Furniture), Tue 29 Dec 2026, 20:00. Product-led cover
# (previous post Tue 09:00 pushchair price check is baby-led). Photo 31 on the last slide and FB (baby standing at a cot rail).
# Our own catalog data, 28 Dec 2026: 324 in-stock UK "2/3/4/5/6 piece" nursery sets, 26 name a mattress (e.g. Silver Cross "... Set With
# Mattress", Mamas & Papas Wedmore "... with ... Mattress"); Mamas & Papas Vyne Mini Cot "(4 Piece)" = cot + mattress + sheets.
# Ickle Bubba Snowdon Classic listing: cot bed needs a 140 x 70cm mattress; changing unit takes a changing mat up to 76 x 46cm.
# Labelled facts: NHS "Baby and toddler safety" (change nappies on a mat on the floor; never leave a baby alone on a changing table, even
# for a second). RoSPA "Accidents to children" (unsecured drawers can be pulled over; secure furniture at risk of tipping to the wall).
# Price read 28 Dec 2026: Tutti Bambini Origin Alba Cot Bed Cashmere £209 (Tutti Bambini, Natural Baby Shower, Kiddies Kingdom).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec28_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
PH=31
CSS=css(PINK,NAVY,NAVY,"#fff")+".t2{background:#fff;box-shadow:none}"
AL=b("c_alba.png",1000); ALW=b("c_alba_w.jpg",1000)
big=lambda a,c,fs=150: word(a,c,fs)
cover=noshadow(product_cover(ALW,470,tags("Buying guide","Kids Furniture",NAVY,"#fff","#fff"),"Most nursery furniture sets don’t include a mattress",
  "7 checks before you buy a cot bed set.",PINK,"#fff",title_fs=68))
s=[tape_slide(1,big("3 pieces?","count them",150),"Count the pieces","A 3-piece set is usually a cot bed, a changer and a wardrobe. Some sets count a mattress or sheets as a piece.",""),
 tape_slide(2,big("26 of 324","sets name a mattress",130),"The mattress is usually extra","Only 26 of 324 nursery sets on BabySorted name a mattress. Budget for one unless the listing says it’s in.","",f"In-stock UK sets on BabySorted, {DATE}."),
 noshadow(tape_slide(3,pimg(ALW,400,860),"A cot bed takes a bigger mattress","Many cot beds need a 140 × 70 cm mattress, not the smaller cot size. Buy the exact size the listing gives.","",label="140 × 70 cm?")),
 tape_slide(4,big("76 × 46","cm, on one changer we checked",140),"Check the changing mat size","A changing top only takes a mat up to a set size. Check it before you buy the mat.",""),
 tape_slide(5,big("Floor","is the safest place",160),"Changing top? Stay right there","Never step away, even for a second. The NHS says a mat on the floor is the safest place for nappy changes.",NHS),
 tape_slide(6,big("Fix it","to the wall",160),"Fix wardrobes and drawers to the wall","Drawers left open can pull a unit over. Secure tall furniture to the wall with anti-tip fittings.",ROS),
 tape_slide(7,big("Doors?","measure the way in",150),"Measure the way in","Wardrobes come in big, heavy boxes. Measure doors, stairs and the space next to the cot first.","")]
last=hero_last(baby(PH,1080,760,.5,.35,1.0),"Nursery set sorted?","Compare cot bed and nursery set prices from UK shops in one place.","#fff")
render(ROOT+"/out/c",[cover]+s+[last],"",CSS,NAVY)
pp=pin_product("NURSERY FURNITURE UK","Nursery furniture set? 7 checks before you buy",ALW,400,"£209",f"Price on BabySorted, {DATE}",
  ["The mattress is usually extra","Cot beds take 140 × 70 cm","Fix wardrobes to the wall"],"+4 more, incl. changing tops","Compare nursery set prices at babysorted.com",
  "Sources: NHS; RoSPA, the UK accident prevention charity.",PINK,NAVY,"#fff",NAVY,"#fff",title_fs=68)
pp=noshadow(pp)
shot_pin(ROOT+"/out/c_pp",css(PINK,NAVY,NAVY,"#fff"),pp)
ff=fb_hero(baby(PH,1080,540,.5,.33,1.0),pin_tags("Buying guide","Kids Furniture"),"Nursery set? 7 checks",
 ["Count the pieces","The mattress is usually extra","Cot beds take a bigger mattress","Check the changing mat size","Changing top? Stay right there","Fix wardrobes to the wall","Measure the way in"],
 AL,210,PINK,NAVY,NAVY,"#fff","Sources: NHS; RoSPA, the UK accident prevention charity.","Compare nursery set prices at babysorted.com",line="#fff",title_fs=56,photo_h=540)
shot_fb(ROOT+"/out/c",css(PINK,NAVY,NAVY,"#fff"),ff)
