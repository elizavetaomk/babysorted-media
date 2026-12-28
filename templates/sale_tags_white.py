# White "sale tag" layout (28 Dec 2026): white bg, item on a pink panel, hanging navy CHECK n price tag, optional mint sticker.
# Used for: Buying a pram in the January sales: 7 checks (Tips · Pushchairs), Mon 28 Dec 2026, 20:00. Product-led cover (previous post
# Mon 28 Dec 09:00 high chair price check was baby-led). Photo 34 on the last slide and FB.
# Labelled facts (Source: GOV.UK, "Accepting returns and giving refunds"): customers have exactly the same refund rights on sale items as at
# full price; it's illegal to restrict rights or mislead about them, including a sign saying no returns or refunds; online/distance: cancel
# within 14 days of receiving the item, then another 14 days to return it; in person: no refund for change of mind (unless bought without
# seeing it); faulty / not as described: full refund; repair or replace if returned within 6 months.
# Buying advice (no label): same model and colour at every shop; what's in the box; version names; delivery before the due date.
# Prices read from the BabySorted catalog 28 Dec 2026: Joie Signature Finiti Maple £297.50 Natural Baby Shower / £350 Winstanleys Pramworld;
# Thule 3 Bassinet Mid Blue £249.95 Winstanleys Pramworld.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec28_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
PH=34; GOV="Source: GOV.UK"
CSS=css("#fff",NAVY,NAVY,"#fff")+".t2{background:"+PINK+";box-shadow:none}"
FI=b("a_finiti.png",900); TH=b("a_thule.png",800)
big=lambda a,c,fs=150: word(a,c,fs)
cover=product_cover(FI,600,tags("Tips","Pushchairs",NAVY,"#fff",PINK),"A sale pram has the same refund rights as full price",
  "7 checks before you buy a pram in the January sales.","#fff",PINK,title_fs=68,pill_bg=NAVY)
cover=cover.replace(star(110,110,34,"#fff"),star(110,110,34,ROSE)).replace(star(930,120,26,"#fff"),star(930,120,26,ROSE))
s=[saletag_slide(1,big("Same","rights in a sale",170),"Same rights in a sale","Sale items have exactly the same refund rights as full price. A “no refunds” sign is against the law.",GOV),
 saletag_slide(2,big("14 days","from the day it arrives",140),"Online? 14 days to cancel","Bought online, you can cancel within 14 days of it arriving. Then you have 14 more days to send it back.",GOV),
 saletag_slide(3,big("Shop?","ask before you pay",160),"In a shop, ask first","There’s no legal right to return something from a shop just because you changed your mind. Check the returns policy.",GOV),
 saletag_slide(4,pimg(FI,520,500),"Same colour, every shop","This one is £297.50 at one UK shop and £350 at another, same model and colour.","",f"Joie Signature Finiti, Maple. Prices on BabySorted, {DATE}.",sticker="£52.50 APART"),
 saletag_slide(5,pimg(TH,400,560),"Check what’s in the box","On some pushchairs the carrycot, rain cover or car seat adapters cost extra. This carrycot alone is £249.95.","",f"Thule 3 Bassinet, Mid Blue. Price on BabySorted, {DATE}.",sticker="SOLD SEPARATELY"),
 saletag_slide(6,big("V2 or V3?","check the version",130),"Check the version name","“2”, “3” or “Plus” can mean a different model. An older version may be cheaper but miss a feature you want.",""),
 saletag_slide(7,big("Due date","check delivery",150),"Check delivery before you pay","Sale orders can take longer. Make sure it arrives well before your due date, so you can test it at home.","")]
last=hero_last(baby(PH,1080,760,.62,.38,1.0),"Sale pram sorted?","Compare pushchair prices from UK shops in one place.",PINK)
render(ROOT+"/out/a",[cover]+s+[last],"",CSS,NAVY)
pp=pin_product("PRAM SALES UK","Buying a pram in the January sales? 7 checks",FI,470,"£297.50",f"Price on BabySorted, {DATE}",
  ["Same refund rights in a sale","Online: 14 days to cancel","Same colour at every shop"],"+4 more, incl. what’s in the box","Compare pushchair prices at babysorted.com",
  "Source: GOV.UK (refund rights).","#fff",NAVY,PINK,NAVY,"#fff",title_fs=68)
shot_pin(ROOT+"/out/a_pp",css("#fff",NAVY,NAVY,"#fff"),pp)
ff=fb_hero(baby(PH,1080,540,.62,.34,1.0),pin_tags("Tips","Pushchairs"),"Pram in the sales? 7 checks",
 ["Same refund rights in a sale","Online: 14 days to cancel","In a shop: ask about returns","Same colour, every shop","Check what’s in the box","Check the version name","Delivery before your due date"],
 FI,300,"#fff",NAVY,NAVY,"#fff","Source: GOV.UK (refund rights).","Compare pushchair prices at babysorted.com",line=PINK,title_fs=56,photo_h=540)
shot_fb(ROOT+"/out/a",css("#fff",NAVY,NAVY,"#fff"),ff)
