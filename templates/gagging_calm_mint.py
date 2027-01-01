# Mint "calm card" layout (reused from 14 Dec 2026). Used for: Parenting Tips: Gagging or choking? (Parenting Tips · High Chairs), Sat 2 Jan 2027, 20:00.
# New topic. Product-led cover (previous post Sat 2 Jan 09:00 footmuff price check is baby-led). Photo 70 (mum and baby face to face) on last slide and FB.
# Facts, all NHS: Start for Life "Choking and gagging on food" (gagging is loud, a normal reflex as baby learns to chew and swallow; signs:
# eyes water, tongue pushed forward or out, retching, may vomit; they learn to cope with textures; choking is quiet); NHS "How to stop a child
# from choking" (silent cough or can't breathe in properly: shout for help; loud cough: encourage coughing, don't leave them; "Don't poke
# blindly or repeatedly with your fingers"; consider size, shape and texture of food); NHS Best Start in Life "From around 6 months"
# (cooked food cooled right down; stay with them so you can be sure they're swallowing safely; remove pips, stones and hard skin; cook
# harder fruit; nuts and seeds crushed or ground). First aid steps are not given on the slides: we point to the NHS guide.
# Price read 1 Jan 2027: Stokke Steps High Chair White/Natural £159 (Winstanleys Pramworld).
from jan01_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
PH=70
CSS=css(MINT,NAVY,NAVY,"#fff")
ST=b("k_steps.png",900)
cover=product_cover(ST,600,tags("Parenting Tips","High Chairs",NAVY,"#fff","#fff"),"Gagging is loud. Choking is quiet.",
  "How to tell them apart, plus NHS tips for first meals.",MINT,"#fff",title_fs=74)
s=[calm_slide(1,word("Loud","that’s gagging",170),"Gagging is normal","It’s a normal reflex while your baby learns to chew and swallow. They learn to cope with new textures.",NHS,kick="GAGGING"),
 calm_slide(2,word("Watery eyes","tongue out, retching",110),"Signs it’s gagging","Their eyes may water, they may push their tongue forward, retch, or even be sick.",NHS,kick="GAGGING"),
 calm_slide(3,word("Quiet","can be choking",170),"Choking is often silent","A silent cough, or they can’t breathe in properly? Shout for help straight away.",NHS,kick="CHOKING"),
 calm_slide(4,word("Cough","keep them coughing",160),"Loud cough? Let them cough","If they’re coughing loudly, encourage them to keep coughing, and stay with them.",NHS,kick="TIP 1"),
 calm_slide(5,word("No finger","sweeps",150),"Don’t poke blindly","Don’t poke blindly or again and again into their mouth with your fingers. It can push food further in.",NHS,kick="TIP 2"),
 calm_slide(6,pimg(ST,440,500),"Stay with them at meals","Stay close so you can see they’re swallowing safely. Let hot food cool right down first.",NHS,kick="TIP 3"),
 calm_slide(7,word("Ground","nuts and seeds",160),"Prepare food with care","Serve nuts and seeds crushed or ground. Remove pips, stones and hard skin. Cook harder fruit to soften it.",NHS,kick="TIP 4"),
 calm_slide(8,word("First aid","learn it before you need it",130),"Learn baby first aid","The NHS has a step-by-step guide to helping a choking child. Read it before weaning starts.",NHS,kick="FOR YOU")]
last=hero_last(baby(PH,1080,760,.45,.5,1.15),"First meals coming up?","Compare high chair prices from UK shops in one place.","#fff")
render(ROOT+"/out/k",[cover]+s+[last],"",CSS,NAVY)
pp=pin_product("GAGGING VS CHOKING IN BABIES","Gagging or choking? How to tell, from the NHS",ST,520,"£159",f"Price on BabySorted, {DATE}",
  ["Gagging is loud and normal","Choking is often silent","Don’t poke blindly with fingers"],"+5 more NHS tips for first meals","Compare high chair prices at babysorted.com",
  "Source: NHS.",MINT,NAVY,"#fff",NAVY,"#fff",title_fs=70)
shot_pin(ROOT+"/out/k_pp",css(MINT,NAVY,NAVY,"#fff"),pp)
ff=fb_hero(baby(PH,1080,560,.45,.5,1.15),pin_tags("Parenting Tips","High Chairs"),"Gagging or choking? 7 NHS tips",
 ["Gagging is loud and normal","Watery eyes, tongue out, retching","Choking is often silent: shout for help","Loud cough? Let them cough","Don’t poke blindly with fingers","Stay with them at every meal","Crush nuts, remove pips and stones"],
 ST,260,MINT,NAVY,NAVY,"#fff","Source: NHS.","Compare high chair prices at babysorted.com",line="#fff",title_fs=56,photo_h=560)
shot_fb(ROOT+"/out/k",css(MINT,NAVY,NAVY,"#fff"),ff)
