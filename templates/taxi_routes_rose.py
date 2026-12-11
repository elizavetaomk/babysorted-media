# Deeper-pink "two routes" layout reused with Taxi / Plane / Hire car chips for #8 (new topic, proposed 7 Dec)
# Car seats in taxis, planes and hire cars (Mon 14 Dec 2026, 09:00).
# Labelled facts: gov.uk "Child car seats: the law" > "When a child can travel without a car seat" (licensed taxi or private hire
# vehicle without the correct child seat: children can travel without one only on a rear seat; 3 or older wear an adult belt, under 3
# travel without a belt) and main page (deactivate any front airbags before fitting a rear-facing baby seat in a front seat).
# Planes and hire cars: ordinary advice, no label.
from dec12_lib import *
CSS=css(ROSE,NAVY,NAVY,"#fff")
DN=b("t_doona.png",900)
PH=12
cover=hero_cover(baby(PH,1080,800,.5,.38,1.0),tags("Tips","Car Seats",NAVY,"#fff","#fff"),"Car seats in taxis, planes and hire cars","Christmas travel, sorted.",
  f'<img src="{DN}" style="height:250px;max-width:290px;object-fit:contain;{SH}">',1,card="#fff",title_fs=70)
s=[routes(0,word("Rear seat","only, if there’s no child seat",140),"Taxi with no car seat?","In a licensed taxi or minicab without the right child seat, children can travel without one, but only on a rear seat.",GOV),
 routes(0,pimg(DN,400,700),"Under 3? Bring your own","Children 3 or older use the adult belt. Under 3s travel with no belt at all, so a seat of your own is the safer plan.",GOV),
 routes(1,word("Ask first","each airline has its own rules",150),"Flying? Ask the airline","Each airline sets its own rules for car seats on board and in the hold. Check before you book, not at the gate."),
 routes(1,word("Landed?","you still need a car seat",150),"Lap baby? Plan the car","Even if your baby flies on your lap, you’ll need a car seat at the other end. Book one or take yours."),
 routes(2,word("Check it","label, size, instructions",140),"Hire car seat: check it","Look for the approval label, check it suits your child’s height or weight, and ask for the instructions. Damaged? Ask for another."),
 routes(-1,word("Airbag off","before a rear-facing seat",130),"Front seat? Airbag off","Never fit a rear-facing seat in front of an active airbag. Switch the front airbag off first.",GOV)]
last=hero_last(baby(PH,1080,760,.5,.38,1.0),"Trip planned? Compare prices","Compare travel car seat prices from UK shops in one place.","#fff")
pin=pin_hero(baby(PH,1000,660,.5,.36,1.0),pin_tags("Tips","Car Seats"),"Taxi, plane, hire car: 6 rules",
 ["Taxi: rear seat only","Under 3: bring your own seat","Ask the airline first","Lap baby? Still need a seat","Check a hired seat yourself","Airbag off for rear-facing"],
 DN,240,"#fff",NAVY,ROSE,NAVY,"Source for the taxi and airbag rules: gov.uk.","Compare car seat prices at babysorted.com",line=ROSE,photo_h=660,title_fs=56)
render(ROOT+"/out/f",[cover]+s+[last],pin,CSS,NAVY,css("#fff",NAVY,NAVY,"#fff"))
