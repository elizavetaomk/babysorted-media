# White "soft circle" layout reused for #80 Getting out of the house with a newborn (Parenting Tips, Sun 13 Dec 2026, 09:00).
# Labelled facts: NHS Best Start in Life "How to dress a newborn" (1 extra layer than you're wearing; if you feel chilly your baby
# probably does too; remove hats and extra clothing as soon as you're indoors, or in a warm car, bus or train; sweating or a hot tummy
# means take off clothing; cool hands and feet are normal; never cover the pram with a muslin or blanket, your baby can overheat).
# NHS Best Start in Life "Breastfeeding in public" (legally allowed to breastfeed in public, e.g. café, shop, library, public transport;
# Equality Act: treating a woman unfavourably because she is breastfeeding is sex discrimination). Packing and planning: ordinary advice.
from dec12_lib import *
CSS=css("#fff",NAVY,NAVY,"#fff")
BG=b("d_bag.png",800); BP=b("d_back.png",800)
PH=64
cover=hero_cover(baby(PH,1080,800,.55,.47,1.45),tags("Parenting Tips","Bags &amp; Storage",NAVY,"#fff",PINK),"Getting out of the house with a newborn","Your first trips out, made simple.",
  f'<img src="{BG}" style="height:320px;max-width:290px;object-fit:contain;{SH}">',1,card=MINT,title_fs=68)
s=[circle(1,pimg(BG,500,560),"Pack the bag the night before","Nappies, wipes, a change of clothes, muslins and a spare top for you. Refill it as soon as you get home.",kick="THE NIGHT BEFORE"),
 circle(2,word("+1","layer than you",230),"One more layer than you","Dress your baby in one more layer than you’re wearing. If you feel chilly, they probably do too.",NHS,kick="DRESSING"),
 circle(3,word("Hat off","once you’re inside",170),"Hats off as soon as you’re in","Take off hats and extra layers as soon as you’re indoors, or in a warm car, bus or train.",NHS,kick="INDOORS"),
 circle(4,word("Tummy","not hands",140),"Feel the tummy, not the hands","Cool hands and feet are normal. If their tummy feels hot or they’re sweaty, take a layer off.",NHS,kick="QUICK CHECK"),
 circle(5,word("Uncovered","no muslin over the pram",100),"Never cover the pram","Don’t drape a muslin or blanket over the pram to block light or noise. Your baby can overheat.",NHS,kick="THE PRAM"),
 circle(6,word("Your right","café, shop or bus",108),"Feed wherever you need to","You’re legally allowed to breastfeed in public, including cafés, shops and buses. Treating you badly for it is discrimination.",NHS,kick="FEEDING OUT"),
 circle(7,pimg(BP,480,560),"Start short and close","Plan first trips around a feed, keep them short, and pick places with baby changing. Each one gets easier.",kick="FIRST TRIPS")]
last=hero_last(baby(PH,1080,760,.55,.47,1.45),"Bag packed? Compare prices","Compare changing bag prices from UK shops in one place.",MINT)
pin=pin_hero(baby(PH,1000,660,.55,.47,1.45),pin_tags("Parenting Tips","Bags &amp; Storage"),"First trips out: 6 tips",
 ["Pack the bag the night before","One more layer than you","Hats off once you’re inside","Hot tummy? Take a layer off","Never cover the pram","Breastfeed anywhere: your right"],
 BG,330,MINT,NAVY,NAVY,"#fff","Source: NHS.","Compare changing bag prices at babysorted.com",line="#fff",photo_h=660,title_fs=60)
render(ROOT+"/out/d",[cover]+s+[last],pin,CSS,NAVY,css(MINT,NAVY,NAVY,"#fff"))
