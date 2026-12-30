# Mint "night sky" layout (30 Dec 2026): mint bg, white panel with mint dots, navy moon disc + CHECK n, navy text.
# Used for: Bedside crib: 7 safety checks (Tips · Kids Furniture), Wed 30 Dec 2026, 20:00. Product-led cover (previous post Wed 30 Dec 09:00
# nursery furniture price check is baby-led). Photo 24 (feet in a parent's hands, no sleep setting) on the last slide and FB.
# Labelled facts, The Lullaby Trust "Bed sharing and co-sleeping" (2026): injuries from bedside cribs are rare, but most are linked to improper
# assembly; fit it correctly with no gap between the crib and the adult mattress; crib complies with BS EN 1130:2019; keep the crib side up when
# baby is inside; remove slatted or decorated headboards so baby can't get trapped in the bed frame.
# The Lullaby Trust product guide: mattress firm, entirely flat and waterproof; head should not sink in more than a few millimetres;
# second-hand: get a copy of the maker's instructions.
# Buying advice (no label): each crib fits a set range of bed heights.
# Price read 30 Dec 2026: SnuzPod 5 Bedside Crib Natural £199.95 (Mamas & Papas, Natural Baby Shower).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec30_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
PH=24
CSS=css(MINT,NAVY,NAVY,"#fff")+".t2{background:#fff;box-shadow:none}"
SN=b("e_snuz.png",900); SNW=b("e_snuz_w.jpg",900); JO=b("e_joie.png",800)
big=lambda a,c,fs=150: word(a,c,fs)
cover=noshadow(product_cover(SNW,560,tags("Tips","Kids Furniture",NAVY,"#fff","#fff"),"Most bedside crib injuries come from putting it together wrong",
  "7 checks for setting one up safely.",MINT,"#fff",title_fs=64))
s=[moon_slide(1,pimg(SN,420,820),"Measure your bed first","Each bedside crib fits a set range of bed heights. Check your mattress top sits inside that range before you buy."),
 moon_slide(2,big("0 cm","gap to your mattress",170),"No gap. Not even a small one","Fit the crib so there is no gap between it and your mattress.",LT),
 moon_slide(3,big("BS EN 1130","on the label or listing",120),"Check the safety standard","Look for BS EN 1130:2019, the British safety standard a bedside crib should meet.",LT),
 moon_slide(4,big("Most injuries","come from wrong assembly",116),"Build it exactly as the steps say","Injuries are rare, but most happen when a crib is put together wrongly. Second-hand? Get the maker’s instructions first.",LT),
 moon_slide(5,big("Headboard?","slats can trap a baby",130),"Take off a slatted headboard","Remove a slatted or decorated headboard from your bed, so your baby can’t get trapped in the frame.",LT),
 moon_slide(6,pimg(JO,420,800),"Side up when baby is in it","The Lullaby Trust advises keeping the crib side up while your baby is inside.",LT),
 moon_slide(7,big("A few mm","is all the head should sink",140),"Firm, flat mattress","It should be firm, flat and waterproof. Your baby’s head shouldn’t sink in more than a few millimetres.",LT)]
last=hero_last(baby(PH,1080,760,.5,.45,1.0),"Bedside crib sorted?","Compare bedside crib prices from UK shops in one place.","#fff")
render(ROOT+"/out/e",[cover]+s+[last],"",CSS,NAVY)
pp=noshadow(pin_product("BEDSIDE CRIB SAFETY UK","Bedside crib set-up: 7 safety checks",SNW,470,"£199.95",f"Price on BabySorted, {DATE}",
  ["No gap to your mattress","Look for BS EN 1130:2019","Side up when baby is inside"],"+4 more, incl. headboards","Compare bedside crib prices at babysorted.com",
  "Source: The Lullaby Trust, the UK safer baby sleep charity.",MINT,NAVY,"#fff",NAVY,"#fff",title_fs=72))
shot_pin(ROOT+"/out/e_pp",css(MINT,NAVY,NAVY,"#fff"),pp)
ff=fb_hero(baby(PH,1080,540,.5,.45,1.0),pin_tags("Tips","Kids Furniture"),"Bedside crib? 7 safety checks",
 ["Measure your bed height first","No gap to your mattress","Look for BS EN 1130:2019","Build it exactly by the steps","Take off a slatted headboard","Side up when baby is inside","Firm, flat mattress"],
 SN,230,MINT,NAVY,NAVY,"#fff","Source: The Lullaby Trust, the UK safer baby sleep charity.","Compare bedside crib prices at babysorted.com",line="#fff",title_fs=56,photo_h=540)
shot_fb(ROOT+"/out/e",css(MINT,NAVY,NAVY,"#fff"),ff)
