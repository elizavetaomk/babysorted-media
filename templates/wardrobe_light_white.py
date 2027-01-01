# White "warning light" layout (reused from 23 Dec 2026). Used for: Nursery wardrobe: 7 checks before you buy (Buying guide · Kids Furniture),
# Sun 3 Jan 2027, 20:00. New topic. Product-led cover (previous post Sun 3 Jan 09:00 high chair price check is baby-led).
# Photo 02 (hand on fabric, no sleep setting) on last slide and FB.
# Labelled: GOV.UK "Consumer products: staying safe": "heavy furniture should be attached to the wall to avoid it tipping over".
# Other checks = ordinary buying advice, no label.
# Prices read 1 Jan 2027: Tutti Bambini Japandi Wardrobe Light Oak £500 (Natural Baby Shower); nursery wardrobes in stock £150
# (Tutti Bambini Fika) to £899 (CuddleCo Beaumont triple), 171 single wardrobes checked, sets left out.
from jan01_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
PH=2
CSS=css("#fff",NAVY,NAVY,"#fff")+".t2{background:"+PINK+";box-shadow:none}"
JA=b("m_japandi.png",900)
cover=product_cover(JA,620,tags("Buying guide","Kids Furniture",NAVY,"#fff",PINK),"Your nursery wardrobe needs fixing to the wall",
  "7 checks before you buy one.","#fff",PINK,title_fs=70)
s=[light_slide(1,"warn",word("Fix it","to the wall",170),"Fix it to the wall","Heavy furniture should be attached to the wall, so it can’t tip over.",GOVL),
 light_slide(2,"ok",pimg(JA,520,600),"Is the wall kit in the box?","Check an anti-tip kit comes with it, and that the fixings suit your wall. Plasterboard may need different ones."),
 light_slide(3,"info",word("Measure 3","space, door, ceiling",140),"Measure three things","The space, the door it must fit through, and any sloping ceiling. Check the height with the top fitted."),
 light_slide(4,"ok",word("2 rails","more hanging space",160),"Look for a movable rail","Baby clothes are short. A rail you can move, or a second one, fits far more."),
 light_slide(5,"ok",word("Stops","on the drawers",170),"Drawers that stay in","Drawer stops keep a drawer from sliding right out and landing on little feet."),
 light_slide(6,"info",word("Soft-close","doors",150),"Mind little fingers","Soft-close doors shut slowly, so fingers are less likely to get caught."),
 light_slide(7,"info",pimg(JA,480,560),"What a nursery wardrobe costs","From £150 for a simple double wardrobe to £899 for a triple.",small=f"Prices on BabySorted, {DATE}")]
last=hero_last(baby(PH,1080,760,.5,.62,1.0),"Wardrobe shopping? Compare prices","Compare nursery wardrobe prices from UK shops in one place.",PINK)
render(ROOT+"/out/m",[cover]+s+[last],"",CSS,NAVY)
pp=pin_product("NURSERY WARDROBE BUYING GUIDE UK","Nursery wardrobe: 7 checks before you buy",JA,540,"£500",f"Price on BabySorted, {DATE}",
  ["Fix it to the wall","Anti-tip kit in the box?","Measure door and ceiling too"],"+4 more checks and the price range","Compare nursery wardrobe prices at babysorted.com",
  "Wall tip: GOV.UK.","#fff",NAVY,PINK,NAVY,"#fff",title_fs=70)
shot_pin(ROOT+"/out/m_pp",css("#fff",NAVY,NAVY,"#fff"),pp)
ff=fb_hero(baby(PH,1080,560,.5,.62,1.0),pin_tags("Buying guide","Kids Furniture"),"Nursery wardrobe: 7 checks",
 ["Fix it to the wall","Anti-tip kit in the box?","Measure space, door, ceiling","Movable or second rail","Drawer stops","Soft-close doors","£150 to £899 on BabySorted"],
 JA,300,"#fff",NAVY,PINK,NAVY,"Wall tip: GOV.UK. Prices on BabySorted, "+DATE+".","Compare wardrobe prices at babysorted.com",line=PINK,title_fs=56,photo_h=560)
shot_fb(ROOT+"/out/m",css("#fff",NAVY,NAVY,"#fff"),ff)
