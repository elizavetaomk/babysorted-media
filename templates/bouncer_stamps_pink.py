# Pink "stamp card" layout (16 Dec 2026). Used for: #16 Bouncers and rockers: safe use (moved to Fri 18 Dec 2026, 20:00; first drafted 16 Dec). Photo 54.
# Facts: The Lullaby Trust "Two-thirds of parents unknowingly sleep their baby somewhere not suitable for sleep" (11 Mar 2024, survey of
# 1,000 parents: 70% let their baby sleep in a bouncer, 67% in a swing; bouncers and swings fine awake and supervised, not for sleep; move to
# a firm, flat surface such as a cot or Moses basket; sitting position can let the head flop forward and restrict the airway).
# The Lullaby Trust "Baby sleeping products" (avoid bouncy chairs and swings for sleep; anything seated or inclined can restrict breathing;
# take baby out and place on their back in a cot or Moses basket; second-hand: meets British standards, check recalls).
# RoSPA falls hub ("Not place baby bouncers on raised surfaces"). Slide 7 = ordinary advice, no label.
# Prices read from the BabySorted catalog 16 Dec 2026: Haven Bouncer Almond £99, Maxi-Cosi Kori Classic Beige £109.95 (BabyBjörn Balance left the catalog); bouncers in stock £17 to £599 (re-read 18 Dec 2026).
from dec16_lib import *
CSS=css(PINK,NAVY,NAVY,"#fff")
HV=b("a_haven.png",900); BA=b("a_kori.png",900)
PH=54
cover=hero_cover(baby(PH,1080,800,.52,.5,1.35),tags("Tips","Play &amp; Development",NAVY,"#fff","#fff"),"Baby asleep in the bouncer? Move them","7 in 10 parents in a Lullaby Trust survey let babies sleep in one.",
  f'<img src="{HV}" style="height:290px;max-width:290px;object-fit:contain;{SH}">',1,card=PINK,title_fs=68)
H=lambda h=540: pimg(HV,h,800); Bl=lambda h=540: pimg(BA,h,800)
s=[stamp_slide(1,"yes","AWAKE",H(),"For awake time, with you","Bouncers and swings are fine for play when your baby is awake and you’re watching. They’re not made for sleep.",LT),
 stamp_slide(2,"no","ASLEEP",Bl(),"Fell asleep? Move them","Lift your baby out and lay them on their back in a cot or Moses basket.",LT),
 stamp_slide(3,"info","WHY",word("Head flop","sitting or tilted",140),"Why it matters","Sitting up or tilted back, a sleeping baby’s head can flop forward and narrow their airway.",LT),
 stamp_slide(4,"no","HIGH UP",H(500),"Floor only","Never put a bouncer on a raised surface like a table, worktop or bed. Keep it on the floor.",ROS),
 stamp_slide(5,"no","SLEEP",word("Swings too","and rockers",140),"Same rule for swings","Anything that keeps your baby sitting up or tilted isn’t a safe place to sleep: swings and rockers too.",LT),
 stamp_slide(6,"info","USED",Bl(500),"Second-hand? Check it","Make sure it meets British safety standards and hasn’t been recalled before you use it.",LT),
 stamp_slide(7,"info","LIMITS",H(500),"Know its limits","Every bouncer has a weight limit and an age to stop. Check the manual for yours."),
 stamp_slide("PRICES","info","£",f'<div style="display:flex;gap:30px;align-items:flex-end">{pimg(HV,420,420)}{pimg(BA,420,380)}</div>',"What a bouncer costs","From £17. Premium bouncers cost about £200 to £250, and a smart bouncer-bassinet reaches £599.",small="Prices on BabySorted, 18 Dec 2026")]
last=hero_last(baby(PH,1080,760,.52,.5,1.35),"Bouncer shopping? Compare prices","Compare baby bouncer prices from UK shops in one place.","#fff")
pin=""
render(ROOT+"/out/a",[cover]+s+[last],pin,CSS,NAVY)
