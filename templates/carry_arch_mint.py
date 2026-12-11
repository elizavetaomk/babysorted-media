# Mint "arch" layout reused (white arch) for #1 (new topic, proposed 7 Dec) Baby carrier or sling: which suits you? (Sat 12 Dec 2026, 20:00).
# Labelled facts: The Lullaby Trust "How to use baby slings and carriers safely" (high on your chest, close enough to kiss their head;
# upright with mouth and nose in sight; held tight against you; chin off chest keeps the airway clear; keep newborns facing in;
# many carriers have a minimum weight, often 7-8 lb / 3.2-3.6 kg, check the instructions). Carrier types: ordinary buying advice.
from dec12_lib import *
CSS=css(MINT,NAVY,NAVY,"#fff")
WR=b("c_wrap.png",800); UP=b("c_upsie.png",800); OM=b("c_omni.png",900); TR=b("c_trek.png",900)
PH=1
cover=hero_cover(baby(PH,1080,800,.56,.33,1.0),tags("Comparison","Baby Carriers",NAVY,"#fff","#fff"),"Baby carrier or sling: which suits you?","Four types, two safety checks.",
  f'<img src="{OM}" style="height:330px;max-width:290px;object-fit:contain;{SH}">',1,card="#fff",title_fs=70)
s=[arch(1,pimg(WR,420,560),"Stretchy wrap: snug and soft","One long piece of fabric you tie on. Lovely and snug in the early weeks, but tying it takes practice.",kick="WRAP"),
 arch(2,pimg(UP,480,560),"Sling: quick ups and downs","Goes over one shoulder and pops on in seconds. Your baby’s weight sits on one side, so it suits shorter carries.",kick="SLING"),
 arch(3,pimg(OM,480,560),"Buckle carrier: easy to share","Padded straps and buckles that two parents can adjust quickly. Check the minimum weight: often 3.2 to 3.6 kg.",LT,kick="BUCKLE CARRIER"),
 arch(4,pimg(TR,480,560),"Hiking backpack: long walks","A framed carrier for older babies and toddlers on long walks. Check the age it starts from in the instructions.",kick="BACKPACK"),
 arch(5,word("Kiss","their head easily",180),"High, in sight, held tight","Baby high on your chest, close enough to kiss. Face in view, nose and mouth clear, held snugly against you.",LT,kick="SAFETY CHECK"),
 arch(6,word("Chin up","airway clear",170),"Chin off chest","A chin pressed on the chest can narrow the airway. Keep newborns facing in, towards you.",LT,kick="SAFETY CHECK")]
last=hero_last(baby(PH,1080,760,.56,.33,1.0),"Found your carry? Compare prices","Compare baby carrier and sling prices from UK shops in one place.","#fff")
pin=pin_hero(baby(PH,1000,660,.58,.3,1.0),pin_tags("Comparison","Baby Carriers"),"Carrier or sling? Quick guide",
 ["Wrap: snug for newborns","Sling: quick, short carries","Buckles: easy to share","Backpack: long walks","High, close enough to kiss","Chin off chest, face in view"],
 OM,330,"#fff",NAVY,MINT,NAVY,"Safety: The Lullaby Trust, the UK safer baby sleep charity.","Compare carrier prices at babysorted.com",line=MINT,photo_h=660,title_fs=58)
render(ROOT+"/out/c",[cover]+s+[last],pin,CSS,NAVY,css("#fff",NAVY,NAVY,"#fff"))
