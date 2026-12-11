# Navy "shape card" layout reused for #9 (new topic, proposed 7 Dec) Highback or backless booster? The UK rules (Fri 11 Dec 2026, 20:00).
# Labelled facts: gov.uk "Child car seats: the law" (child car seat until 12 years old or 135cm, whichever first).
# RoSPA childcarseats.org.uk "Booster cushions" (since Feb 2017 new backless booster cushions only approved for children 125cm+ and 22kg+;
# existing models still legal; no side or head protection, RoSPA strongly recommends against removing the back of a high-backed booster;
# lap belt over the pelvic region not the stomach, diagonal over the shoulder not the neck) and "Booster seats" (side wings protect the
# head in an impact; adjustable head rest; belt through the red or green guides; Isofix boosters still use the adult belt to hold the child).
from dec12_lib import *
CSS=css(NAVY,"#fff",MINT,NAVY)
KF=b("bs_kidfix.png",900); PG=b("bs_puggle.png",900); CB=b("bs_cbx.png",900); GR=b("bs_graco.png",900)
PH=45
cover=hero_cover(baby(PH,1080,800,.62,.4,1.1),tags("Comparison","Car Seats",MINT,NAVY,PINK),"Highback or backless booster? The UK rules","Six checks before you switch.",
  f'<img src="{KF}" style="height:330px;max-width:290px;object-fit:contain;{SH}">',1,card=NAVY,fg="#fff",pill_bg=PINK,pill_fg=NAVY,title_fs=70)
s=[shape("12","or 135 cm",pimg(KF,470,560),"The legal line","Children must normally use a child car seat until they’re 12 years old or 135 cm tall, whichever comes first.",GOV),
 shape("125","cm and 22 kg",pimg(PG,300,560),"Backless? Only from 125 cm","Since 2017, new backless booster cushions are only approved for children over 125 cm and 22 kg. Older models are still legal.",RS),
 shape("Side","wings",pimg(CB,470,560),"Why the back matters","High backs have side wings that protect the head in a side impact. A backless cushion has none, so don’t take the back off.",RS),
 shape("Hips","not tummy",pimg(GR,470,560),"Check the belt every trip","The lap belt goes low over the hips, not the stomach. The diagonal strap sits on the shoulder, not the neck.",RS),
 shape("Up","as they grow",pimg(KF,470,560),"Raise the headrest","Many highbacks have a headrest you raise as your child grows. Thread the belt through the red or green guides.",RS),
 shape("Belt","holds your child",pimg(CB,470,560),"Isofix holds the seat, not the child","On a booster, Isofix keeps the seat in place. Your child is still held by the adult seat belt, so the belt fit matters most.",RS)]
last=hero_last(baby(PH,1080,760,.62,.4,1.1),"Booster sorted? Compare prices","Compare booster seat prices from UK shops in one place.",PINK,fg="#fff")
pin=pin_hero(baby(PH,1000,660,.62,.34,1.25),pin_tags("Comparison","Car Seats").replace("background:#fff;color:#051F45",f"background:{PINK};color:#051F45"),"Booster seats: 6 UK rules",
 ["Seat until 12 or 135 cm","New backless: 125 cm, 22 kg+","High back = side wings","Lap belt on hips, not tummy","Strap on shoulder, not neck","Raise the headrest as they grow"],
 KF,300,PINK,NAVY,NAVY,"#fff","Sources: gov.uk; RoSPA, the UK accident prevention charity.","Compare booster seat prices at babysorted.com",line="#fff",photo_h=660,title_fs=58)
render(ROOT+"/out/a",[cover]+s+[last],pin,CSS,"#fff",css(PINK,NAVY,NAVY,"#fff"))
