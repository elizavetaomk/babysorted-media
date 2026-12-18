# White "age track" layout (16 Dec 2026). Used for: #13 Toddler bed or cot bed: when to switch (moved to Sat 19 Dec 2026, 20:00). Photo 32.
# Facts: NHS Bedfordshire and Luton Children's Health "Keeping your sleeping baby safe" (most toddlers move from cot to bed between about
# 18 months and 3 years; many parents change when the toddler can climb out or is too big to sleep comfortably; well-fitted stair gates to
# stop wandering or falling; bed near a window: secure locks or safety catches). NHS Wirral Community Health "Your toddler's sleep" (move
# when outgrown or climbing out). RoSPA falls hub ("Never: use bunk beds for children under 6 years of age").
# Slides 3 and 4 = ordinary buying advice, no label.
# Prices read from the BabySorted catalog 16 Dec 2026: toddler beds in stock £69.95 to £745; Puggle Dino with mattress £89.95,
# Puggle Gawsworth with mattress £99.95.
from dec16_lib import *
CSS=css("#fff",NAVY,NAVY,"#fff")
GW=b("c_gaws.png",900); DI=b("c_dino.png",900)
PH=32
cover=hero_cover(baby(PH,1080,800,.5,.17,1.0),tags("Tips","Kids Furniture",NAVY,"#fff",PINK),"Climbing out of the cot? That’s your sign","Not a birthday. 7 checks for the move to a big bed.",
  f'<img src="{DI}" style="height:220px;max-width:290px;object-fit:contain;{SH}">',1,card="#fff",title_fs=68)
G=lambda h=420: pimg(GW,h,800); D=lambda h=400: pimg(DI,h,800)
s=[track_slide(70,"WHEN",D(),"Most move at 18 months to 3","Most toddlers move from a cot to a bed somewhere between about 18 months and 3 years. There’s no set date.",NHS),
 track_slide(55,"THE SIGN",word("Climbing out?","time for a bed",120),"Climbing out? Move now","Once your toddler can climb out of the cot, or is too big to sleep comfortably, it’s time to switch.",NHS),
 track_slide(None,"WHICH ONE",G(),"Cot bed or toddler bed?","A cot bed turns into a small bed, so you buy once. A toddler bed costs extra but frees the cot for a new baby."),
 track_slide(None,"LOW SIDES",D(),"Low, with side guards","Choose a bed that sits low, with raised sides near the head end, so a roll in the night is a short drop."),
 track_slide(None,"WINDOWS",word("Lock it","safety catches",140),"Bed by a window?","Fit secure locks or safety catches to that window before the first night.",NHS),
 track_slide(None,"NIGHT WALKS",word("Gate it","top and bottom",140),"Gate the stairs","A toddler in a bed can get up at night. Well-fitted stair gates help stop falls.",NHS),
 track_slide(None,"BUNK BEDS",word("6+","years old",190),"Bunk beds can wait","No bunk beds for children under 6.",ROS),
 track_slide(None,"PRICES",f'<div style="display:flex;gap:30px;align-items:center">{pimg(DI,330,450)}{pimg(GW,330,450)}</div>',"What a toddler bed costs","£69.95 to £745. These two cost £89.95 and £99.95 with a mattress.",small="Prices on BabySorted, 18 Dec 2026")]
last=hero_last(baby(PH,1080,760,.5,.17,1.0),"Big bed time? Compare prices","Compare toddler bed prices from UK shops in one place.",PINK)
render(ROOT+"/out/c",[cover]+s+[last],"",CSS,NAVY)
