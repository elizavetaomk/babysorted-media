# Pink "bag pocket" layout (9 Dec 2026): pink bg, white card with a deeper-pink dashed stitch line, navy zip-pull tab "POCKET n", navy text.
# Used for: #77 Changing bags: what actually matters. Labelled facts: RoSPA "Nappy sacks" (keep them out of reach of babies and young children; never leave them in or near a cot,
# pram or changing area), NHS "Formula milk: common questions" (if you need to feed away from home: a measured amount of formula powder in
# a small, clean, dry container, a vacuum flask of hot water that's just been boiled, an empty sterilised bottle; make up the feed only
# when needed). "Pushchair makers warn" about heavy bags on handles (makers' manuals, no brand named). Lining, backpack/tote, one-hand
# test: ordinary buying advice, no label.
from dec10_lib import *
CSS=css(PINK,NAVY,NAVY,"#fff")
TO=b("bag_tote.png",900); FI=b("bag_finnson.png",900); KA=b("bag_kaos.png",900); DB=b("bag_dbd.png",900); AV=b("bag_avery.png",900); BU=b("bag_bugaboo.png",800)
PH=15; ROS="Source: RoSPA, the UK accident prevention charity"
cover=hero_cover(baby(PH,1080,800,.64,.40,1.6),tags("Buying guide","Bags &amp; Storage"),"Changing bags: what really matters","Pockets beat patterns every time.",
  f'<img src="{TO}" style="width:290px;object-fit:contain;{SH}">',1,card="#fff",title_fs=70)
s=[c_slide(1,pimg(TO,420,820),"Wipe-clean inside","Leaks happen inside the bag, not just outside. A wipe-clean lining saves the whole bag from one bad nappy."),
 c_slide(2,pimg(FI,450,800),"A mat that lives in the bag","A padded, wipe-clean mat with its own pocket means you’re never caught without one. Check it’s long enough for a wriggly baby."),
 c_slide(3,pimg(KA,420,820),"A zipped pocket for nappy sacks","Keep nappy sacks out of reach, and never in or near a cot, pram or changing area. A zipped pocket keeps them shut away.",ROS),
 c_slide(4,pimg(DB,430,800),"An insulated bottle pocket","Formula out and about? Take measured powder in a clean, dry pot, a flask of just-boiled water and an empty sterilised bottle. Make it up when needed.","Source: NHS"),
 c_slide(5,pimg(AV,430,800),"Pram clips: light loads only","Pushchair makers warn that heavy bags on the handle can tip it over. Clip on a light bag and put the heavy things in the basket."),
 c_slide(6,pimg(BU,440,700),"Backpack or tote?","A backpack keeps both hands free for your baby or the buggy. A tote opens wide, so you see everything at once."),
 c_slide(7,word("1 hand","open, grab, close",200),"Do the one-hand test","In the shop, hold something heavy in one arm. Can you open the main pocket and find the wipes with the other?",tab="LAST CHECK")]
last=hero_last(baby(PH,1080,760,.64,.40,1.6),"Packed? Compare prices first","Compare changing bag prices from UK shops in one place.","#fff")
pin=pin_hero(baby(PH,1000,660,.64,.40,1.6),pin_tags("Buying guide","Bags &amp; Storage"),"Changing bag: 6 must-haves",
 ["Wipe-clean lining","A changing mat built in","Zipped pocket for nappy sacks","Insulated bottle pocket","Light loads on pram clips","Pass the one-hand test"],
 DB,280,PINK,NAVY,NAVY,"#fff","Sources: RoSPA, the UK accident prevention charity; NHS.","Compare changing bag prices at babysorted.com",line="#fff",photo_h=660,title_fs=58)
render(ROOT+"/out/c",[cover]+s+[last],pin,CSS,NAVY)
