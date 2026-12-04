# Deeper-pink "two routes" layout (4 Dec 2026): rose bg, three chips on top (Spare base / Second seat / Their car) with the current one
# in navy, product on a white panel, navy text. Used for: #72 Grandparents' car: a second seat or a spare base?
# Labelled facts: RoSPA childcarseats.org.uk (only accept a second-hand seat if you know its history, e.g. family; replace a seat
# after a collision; Isofix seats won't fit every car; if used in more than one car follow the fitting advice for each car; try to
# find a retailer with trained fitters; read and follow the manufacturer's instructions), Highway Code rule 100 on gov.uk (driver
# must ensure children under 14 wear seat belts or sit in an approved child restraint). Compatibility examples are from the product
# details in our catalog. Prices from the BabySorted catalog on 4 Dec 2026: bases £50 (Noordi) to £249 (Thule Alfi, Winstanleys);
# Joie i-Base 2 £84.99; Britax Römer Primo £69; cheapest in-stock infant car seat £64.95 (Graco SnugEssentials i-Size).
from dec05_lib import *
CSS=css(ROSE,NAVY,NAVY,"#fff")
IB=b("ibase.png",800); FF=b("famfix.png",800); G3=b("g3.png",700); PR=b("primo.png",700); TH=b("thule.png",700)
PH=19; ROS="Source: RoSPA, the UK accident prevention charity"
cover=hero_cover(baby(PH,1080,800,.5,.5,1.0),tags("Tips","Car Seats",NAVY,"#fff","#fff"),"Grandparents’ car: a second seat or a spare base?","One baby, two cars. Which costs less?",
  f'<img src="{IB}" style="height:290px;max-width:290px;object-fit:contain;{SH}">',1,card=ROSE,title_fs=64,pill="Swipe to work it out")
s=[f_slide(0,pimg(IB,400,700),"A base fits only its own seats","This Joie i-Base 2 is made for the i-Gemm 3, i-Snug 2 and i-Juva. Check your seat’s exact model before buying a spare.",price=f"Joie i-Base 2 £84.99 · Price on BabySorted, {DATE}"),
 f_slide(0,pimg(FF,400,360)+pimg(G3,400,360),"Spare bases aren’t cheap","Bases on BabySorted run from £50 to £249. The one that fits your seat may sit at the top end.",price=f"Prices on BabySorted, {DATE}"),
 f_slide(1,pimg(PR,410,700),"A second seat can cost less","Infant car seats start at £64.95, less than many bases. Check it fits their car and suits your baby’s height.",price=f"Britax Römer Primo £69 · Infant seats from £64.95 · Prices on BabySorted, {DATE}"),
 f_slide(1,word("History?","only if you know it",170),"The old seat in the loft","Only use a second-hand seat if you know its full history, for example from family. Replace any seat that’s been in a crash.",ROS),
 f_slide(2,pimg(TH,400,700),"Check the fit in their car","ISOFIX seats won’t fit every car. If a seat goes in two cars, check the fit in each. A trained fitter can try it in theirs.",ROS),
 f_slide(2,word("Under 14","the driver’s job",190),"The driver is responsible","Whoever drives must make sure every child under 14 is in the right car seat or seat belt. That includes grandparents.","Source: gov.uk (The Highway Code)"),
 f_slide(-1,word("Practise","before the first trip",180),"Fit it together once","Read the maker’s instructions together and fit the seat once before the first solo trip. Follow them in every car.",ROS)]
last=hero_last(baby(PH,1080,760,.5,.5,1.0),"Two cars sorted? Compare","Compare car seat and base prices from UK shops in one place.","#fff")
pin=pin_hero(baby(PH,1000,660,.5,.5,1.0),pin_tags("Tips","Car Seats"),"Second car: base or seat?",
 ["Check which seats a base fits","Price a spare base vs a 2nd seat","Second-hand? Only known history","Check the fit in their car","Driver’s job for under 14s","Practise fitting together"],
 IB,250,ROSE,NAVY,NAVY,"#fff","Sources: RoSPA, the UK accident prevention charity; gov.uk.","Compare car seat prices at babysorted.com",line="#fff",photo_h=660,title_fs=58)
render(ROOT+"/out/f",[cover]+s+[last],pin,CSS,NAVY)
