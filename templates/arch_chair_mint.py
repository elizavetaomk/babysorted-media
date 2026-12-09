# Mint "arch" layout (9 Dec 2026): mint bg, pink arch panel behind the product, navy number disc, navy text.
# Used for: #74 Is a nursing chair worth it? Labelled facts: gov.uk "Furniture and Furnishings (Fire) (Safety) (Amendment) Regulations
# 2025" guidance (upholstered furniture must carry a permanent label; second-hand supply still requires the permanent label; display
# labels no longer needed from 30 Oct 2025). The Lullaby Trust "Co-sleeping" (never fall asleep on a sofa or armchair with your baby: it
# significantly increases the risk of SIDS; if you might fall asleep, put your baby down in a safer place first). Price range read from
# the BabySorted catalog on 9 Dec 2026 across all in-stock adult nursing chairs: Ickle Bubba Dursley Rocking Chair £99 to Tutti Bambini
# Chelsea Electric Recliner / Mamas & Papas sets £849. Sit test, chair types, footstool, fabric: ordinary buying advice, no label.
from dec10_lib import *
CSS=css(MINT,NAVY,NAVY,"#fff")
GA=b("ch_gaia.png",900); ET=b("ch_etta.png",900); GL=b("ch_glider.png",900); OS=b("ch_oscar.png",900); BR=b("ch_brompton.png",900)
PH=7; LUL="Source: The Lullaby Trust, the UK safer baby sleep charity"
cover=hero_cover(baby(PH,1080,800,.42,.45,1.05),tags("Buying guide","Nursing &amp; Feeding",NAVY,"#fff","#fff"),"Is a nursing chair worth it?","You’ll spend hours in it. Try before you buy.",
  f'<img src="{GA}" style="width:290px;object-fit:contain;{SH}">',1,card=PINK,title_fs=76)
s=[b_slide(1,pimg(GA,440,700),"You’ll use it more than you think","Night feeds, winding, stories, settling. If you’ll feed in the nursery, a chair that fits you makes a real difference.",kick="WHO IT’S FOR"),
 b_slide(2,pimg(ET,420,700),"Do the sit test in the shop","Feet flat on the floor, back fully supported, arms at the height where your elbow rests while you hold a baby. Take a cushion to stand in for one.",kick="FIT"),
 b_slide(3,pimg(GL,440,700),"Rocker, glider or recliner?","A rocker tips on curved legs. A glider moves smoothly and often swivels. A recliner lets you lean back, and costs the most.",small="Nursing chairs from £99 to £849. Prices on BabySorted, 9 Dec 2026",kick="TYPES"),
 b_slide(4,pimg(OS,400,720),"Footstool: worth adding?","A footstool raises your knees, so your baby sits higher and you lean over less. Sets often cost more, so compare with the chair alone.",kick="EXTRAS"),
 b_slide(5,pimg(BR,400,720),"Pick a fabric that forgives milk","Look for removable, washable covers or a fabric you can wipe. Pale bouclé looks lovely but shows every mark.",kick="FABRIC"),
 b_slide(6,word("Label","sewn in and permanent",170),"Second-hand? Find the fire label","UK rules say upholstered furniture, second-hand too, must carry a permanent fire safety label. No label? Walk away.","Source: gov.uk",kick="SAFETY"),
 b_slide(7,word("3am","baby in the cot first",200),"The 3am rule","Feeling sleepy? Put your baby down in their cot before you nod off. Falling asleep with a baby on a sofa or armchair greatly raises the risk of SIDS.",LUL,kick="SAFER SLEEP")]
last=hero_last(baby(PH,1080,760,.42,.45,1.05),"Worth it? Compare prices first","Compare nursing chair prices from UK shops in one place.","#fff")
pin=pin_hero(baby(PH,1000,660,.42,.45,1.05),pin_tags("Buying guide","Nursing &amp; Feeding"),"Nursing chair: 6 checks",
 ["Do the sit test in the shop","Rocker, glider or recliner?","Footstool lifts baby higher","Pick a wipeable fabric","Used? Check the fire label","Sleepy? Baby in the cot first"],
 GA,280,MINT,NAVY,NAVY,"#fff","Sources: gov.uk; The Lullaby Trust, the UK safer baby sleep charity.","Compare nursing chair prices at babysorted.com",line="#fff",photo_h=660,title_fs=58)
render(ROOT+"/out/b",[cover]+s+[last],pin,CSS,NAVY)
