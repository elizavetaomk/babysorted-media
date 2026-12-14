# White "road trip" layout (14 Dec 2026): product on a pink panel, navy road strip with mint stop markers, navy text.
# Used for: Long drives with a newborn (new topic from the 7 Dec list, #6, reframed: The Lullaby Trust gives no fixed time limit; Tue 15 Dec 2026, 20:00). Photo 60.
# Facts: The Lullaby Trust "Car seats and reducing the risk of SIDS" (avoid long distances with pre-term and young babies; they may be at risk
# of breathing difficulties if they sleep upright too long; regular breaks, take baby out to stretch; second adult in the back or a mirror;
# slumped forward: stop, take out, sit upright; remove hats and outdoor clothing in the car; check tummy or back of neck, clammy = remove a
# layer; take baby out on arrival and put on a firm, flat surface to sleep; car seats for transport only). Slide 7 = ordinary advice, no label.
from dec14_lib import *
CSS=css("#fff",NAVY,NAVY,"#fff")
PX=b("cs_pixel.png",900)
PH=60
cover=hero_cover(baby(PH,1080,800,.5,.36,1.0),tags("Tips","Car Seats",NAVY,"#fff",PINK),"Long drives with a newborn","7 checks for Christmas trips.",
  f'<img src="{PX}" style="height:280px;max-width:290px;object-fit:contain;{SH}">',1,card="#fff",title_fs=74)
P=lambda h=440: pimg(PX,h,700)
s=[road_slide(0,6,"BEFORE YOU GO",P(),"Keep newborn trips short","Avoid long drives with young and premature babies where you can. Sleeping upright too long can affect their breathing.",LT),
 road_slide(1,6,"EVERY STOP",word("Break","baby out, stretch",150),"Plan regular breaks","Stop often on a long drive. Take your baby out of the seat so they can stretch and move.",LT),
 road_slide(2,6,"ON THE ROAD",word("Back seat","an adult or a mirror",130),"An adult in the back","If you can, have an adult sit next to your baby. Driving alone? Use a mirror to keep an eye on them.",LT),
 road_slide(3,6,"IF THEY SLUMP",P(),"Head slumped forward? Stop","Pull over as soon as it’s safe, take your baby out and sit them upright before you set off again.",LT),
 road_slide(4,6,"WARM CAR",word("Layers off","hats and coats",130),"Hats and coats off","Take off hats and outdoor layers in the car. Feel the tummy or back of the neck. Clammy? Remove a layer.",LT),
 road_slide(5,6,"ARRIVED",word("Lift out","firm, flat surface",140),"Out of the seat on arrival","Asleep when you get there? Lift your baby out and lay them on a firm, flat surface to sleep.",LT),
 road_slide(5,6,"CHECK",P(),"Read your seat’s manual","Some car seat makers give a limit on time in the seat. Check yours before a long trip.")]
last=hero_last(baby(PH,1080,760,.5,.36,1.0),"Long trip ahead? Compare prices","Compare baby car seat prices from UK shops in one place.",PINK)
pin=pin_hero(baby(PH,1000,660,.5,.36,1.05),pin_tags("Tips","Car Seats"),"Long drives with a newborn",
 ["Keep newborn trips short","Regular breaks, baby out","Adult in the back, or a mirror","Slumped? Stop, sit them up","Hats and coats off in the car","Out of the seat on arrival"],
 PX,250,PINK,NAVY,NAVY,"#fff","Source: The Lullaby Trust, the UK safer baby sleep charity.","Compare car seat prices at babysorted.com",line="#fff",photo_h=660,title_fs=58)
render(ROOT+"/out/c",[cover]+s+[last],pin,CSS,NAVY,css(PINK,NAVY,NAVY,"#fff"))
