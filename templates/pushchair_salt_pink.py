# Pink "stamp card" layout (reused from 16 Dec 2026). Used for: Pushchair winter care: 7 checks (Tips · Pushchairs), Fri 1 Jan 2027, 20:00.
# New topic (plan had no Planned topics left). Product-led cover (previous post Fri 1 Jan 09:00 changing bag price check was baby-led).
# Photo 65 (knitted suit in a parent's arms, crop above the tattooed forearm) on the last slide and FB.
# Facts: pushchair makers' care guides (iCandy "How to prepare your iCandy pushchair for winter walks": road salt and grit can harm the frame
# and wheels, wipe the chassis after walks to prevent corrosion, air-dry the raincover fully before storing, test the brake before each walk;
# Bugaboo "Cleaning tips": dry unfolded so no moisture gets trapped in the joints, store dry and ventilated, "a damp garage or shed is where
# mould tends to start", check around the axles for tangled hair, thread or grass, dry wheels before refitting). Written as "Pushchair makers
# say", no brand named, no source label (ordinary care advice).
# Labelled: RoSPA "Pushchairs and buggies": handles are not for carrying shopping bags, they can make the buggy unstable / tip over.
# Price read 1 Jan 2027: Cybex Talos S Lux Moss Green (Taupe frame) £579.95 (Cybex UK).
from jan01_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
PH=65
CSS=css(PINK,NAVY,NAVY,"#fff")
TA=b("i_talos.png",900); TS=b("i_talos_side.png",900)
P=lambda h=520,s=TA: pimg(s,h,760)
cover=product_cover(TA,600,tags("Tips","Pushchairs",NAVY,"#fff","#fff"),"Winter road salt can damage your pushchair",
  "7 winter care checks to keep it rolling.",PINK,"#fff",title_fs=70)
s=[stamp_slide(1,"yes","WIPE",P(),"Wipe off road salt","Pushchair makers say road salt and grit can damage the frame and wheels. A quick wipe after wet walks helps stop rust."),
 stamp_slide(2,"yes","DRY",word("Unfolded","until it’s fully dry",150),"Dry it open, not folded","Leave it unfolded until it’s completely dry, so no water gets trapped in the joints."),
 stamp_slide(3,"no","DAMP",word("Shed?","garage?",160),"Skip the damp shed","Store it only once it’s dry, somewhere dry and airy. A damp garage or shed is where mould starts."),
 stamp_slide(4,"info","COVER",word("Raincover","dry before packing",130),"Dry the raincover too","Let the raincover air-dry fully before you fold it away."),
 stamp_slide(5,"yes","BRAKE",P(500,TS),"Test the brake first","Lock it, then push, before every walk. Wet paths and slopes are where a weak brake shows."),
 stamp_slide(6,"info","WHEELS",word("Axles","hair, thread, grit",160),"Clear the axles","Hair, thread and grit wrap around the axles. Clear them, and dry the wheels before you refit them."),
 stamp_slide(7,"no","HANDLES",word("Bags","off the handlebar",160),"No shopping on the handles","Bags on the handlebar can make a pushchair tip over. Use the basket.",ROS)]
last=hero_last(baby(PH,1080,760,.6,.28,1.0),"Pushchair shopping this winter?","Compare pushchair prices from UK shops in one place.","#fff")
render(ROOT+"/out/i",[cover]+s+[last],"",CSS,NAVY)
pp=pin_product("PUSHCHAIR CARE IN WINTER","Pushchair winter care: 7 checks to stop rust and mould",TA,500,"£579.95",f"Price on BabySorted, {DATE}",
  ["Wipe off road salt after walks","Dry it unfolded","Store it dry, not in a damp shed"],"+4 more, incl. brakes and axles","Compare pushchair prices at babysorted.com",
  "Handlebar tip: RoSPA, the UK accident prevention charity.",PINK,NAVY,"#fff",NAVY,"#fff",title_fs=66)
shot_pin(ROOT+"/out/i_pp",css(PINK,NAVY,NAVY,"#fff"),pp)
ff=fb_hero(baby(PH,1080,560,.6,.27,1.0),pin_tags("Tips","Pushchairs"),"Pushchair winter care: 7 checks",
 ["Wipe off road salt after walks","Dry it unfolded","No damp shed or garage","Dry the raincover too","Test the brake first","Clear hair and grit from axles","No bags on the handlebar"],
 TA,260,PINK,NAVY,NAVY,"#fff","Handlebar tip: RoSPA, the UK accident prevention charity.","Compare pushchair prices at babysorted.com",line="#fff",title_fs=56,photo_h=560)
shot_fb(ROOT+"/out/i",css(PINK,NAVY,NAVY,"#fff"),ff)
