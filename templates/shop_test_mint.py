# Mint "test drive" layout (21 Dec 2026): mint bg, white panel with a dashed road line, navy TEST n badge, pink IN THE SHOP sticker,
# navy text. Used for: 8 shop tests before you buy a pushchair (Tips · Pushchairs), Wed 23 Dec 2026, 09:00. Photo 58.
# Facts: buying advice from our own article "Stroller Test Checklist" (no source labels). One safety point: The Lullaby Trust product
# guide (a pram or pushchair used for sleep should lie completely flat, not just reclined), as in from_birth_tags_white.py.
# Price read from the BabySorted catalog 21 Dec 2026: Cybex Orfeo Almond Beige £240.99.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec21_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
CSS=css(MINT,NAVY,NAVY,"#fff")+".t2{background:#fff;box-shadow:none}"
OR=b("d_orfeo.png",1000)
PH=58
deco=star(36,26,26,"#fff")+star(1010,1250,24,"#fff")
big=lambda a,c,fs=150: word(a,c,fs)
cover=hero_cover(baby(PH,1080,800,.5,.5,1.15),tags("Tips","Pushchairs"),"Don’t let staff fold the pushchair. Do it yourself, one-handed",
  "8 tests to do in the shop before you buy, or before the sales.",
  f'<img src="{OR}" style="height:250px;max-width:270px;object-fit:contain;{SH}">',1,card=MINT,fg=NAVY,pill_bg=NAVY,pill_fg="#fff",title_fs=58)
s=[test_slide(1,pimg(OR,500,600),"Fold it yourself, one hand","Not the shop assistant. Hold a bag in your other hand, like you will with a baby."),
 test_slide(2,big("1 hand","down the aisle"),"Push it with one hand","Walk it down an aisle and round a corner. Does it pull to one side?"),
 test_slide(3,big("Doorway","the tightest one",140),"Turn it in a tight spot","Find the narrowest doorway in the shop. That’s your hallway, café and lift."),
 test_slide(4,big("Flat","not just reclined"),"Lie the seat fully flat","Using it from birth? For sleep, a baby needs it completely flat, not just reclined.",LT),
 test_slide(5,big("Both","of you",160),"Set the handle for both of you","Try it at your height and your partner’s. Stooping gets old fast."),
 test_slide(6,big("Click","on and off, twice"),"Click the car seat on and off","Buying a travel system? Fit and remove the car seat yourself, more than once."),
 test_slide(7,big("Full","basket, then fold"),"Load the basket, then fold","Put a heavy bag in the basket. Can you still reach it, push it and fold it?"),
 test_slide(8,big("Stands?","when folded",140),"Does it stand when folded?","Fold it and let go. One that falls over needs a wall every time.")]
s=[deco+x for x in s]
last=hero_last(baby(PH,1080,760,.5,.5,1.15),"Found the one?","Compare pushchair prices from UK shops in one place.","#fff")
render(ROOT+"/out/d",[cover]+s+[last],"",CSS,NAVY)
pp=pin_product("PUSHCHAIR BUYING TIPS UK","8 pushchair tests to do in the shop",OR,520,"£240.99",f"Price on BabySorted, {DATE}",
  ["Fold it yourself, one hand","Lie the seat fully flat","Load the basket, then fold"],
  "+5 more shop tests","Compare pushchair prices at babysorted.com",
  "Source for the lie-flat point: The Lullaby Trust, the UK safer baby sleep charity.",MINT,NAVY,"#fff",NAVY,"#fff",title_fs=76)
shot_pin(ROOT+"/out/d_pp",css(MINT,NAVY,NAVY,"#fff"),pp)
ff=fb_hero(baby(PH,1080,630,.5,.5,1.15),pin_tags("Tips","Pushchairs"),"Pushchair: 6 shop tests",
 ["Fold it yourself, one hand","Push it with one hand","Turn it in a tight doorway","Lie the seat fully flat","Load the basket, then fold","Does it stand when folded?"],
 OR,330,MINT,NAVY,NAVY,"#fff","Lie-flat point: The Lullaby Trust, the UK safer baby sleep charity.","Compare pushchair prices at babysorted.com",line="#fff",title_fs=58)
shot_fb(ROOT+"/out/d",css(MINT,NAVY,NAVY,"#fff"),ff)
