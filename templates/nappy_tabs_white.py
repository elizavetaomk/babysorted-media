# White "nappy tab" layout (30 Dec 2026): white bg, pink panel, mint fastening-tab TIP n, navy text.
# Used for: Parenting Tips: Nappy rash, 7 NHS tips (Parenting Tips · Bathtime & Changing), Thu 31 Dec 2026, 20:00. Product-led cover
# (previous post Thu 31 Dec 09:00 bedside crib price check is baby-led). Photo 33 (baby in green, lying awake; not a sleep post) on the
# last slide and FB. No medical advice: rash that doesn't go, spreads or comes with a high temperature -> GP or health visitor.
# Labelled facts, NHS "Nappy rash" (nhs.uk/conditions/baby/caring-for-a-newborn/nappy-rash): causes incl. skin in contact with pee or poo for
# a long time, fragranced wipes or wipes with alcohol, nappy rubbing; do: change wet or dirty nappies as soon as possible; clean with water
# or fragrance-free and alcohol-free wipes; keep skin clean and dry, pat or rub gently to dry; leave nappies off when possible; make sure
# nappies fit properly; don't: soaps, baby lotion or bubble bath; talcum powder or antiseptic creams; nappies on too tightly; plastic pants
# over nappies; a pharmacist can recommend a cream; see a GP or health visitor if it doesn't go away, gets worse or spreads, high temperature,
# baby seems very uncomfortable.
# Price read 30 Dec 2026: Tutti Bambini Cushi Baby Changing Mat Leaf £69 (Natural Baby Shower).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec30_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
PH=33
CSS=css("#fff",NAVY,NAVY,"#fff")+".t2{background:"+PINK+";box-shadow:none}"
MAT=b("g_mat.png",700); MATH=b("g_mat_h.png",900)
big=lambda a,c,fs=150: word(a,c,fs)
matv=f'<img src="{MATH}" style="width:640px;{SH}">'
cover=product_cover(MATH,440,tags("Parenting Tips","Bathtime &amp; Changing",NAVY,"#fff",PINK),"Fragranced baby wipes can cause nappy rash",
  "7 NHS tips to prevent it and soothe it.","#fff",PINK,title_fs=70,extra="")
s=[tab_slide(1,big("ASAP","wet or dirty? change it",170),"Change it as soon as it’s wet","Pee and poo left on the skin for a long time is a main cause. Change wet or dirty nappies as soon as you can.",NHS),
 tab_slide(2,big("No fragrance","no alcohol in the wipes",116),"Water or fragrance-free wipes","Clean with water, or wipes with no fragrance and no alcohol. Fragranced wipes can irritate the skin.",NHS),
 tab_slide(3,big("Pat dry","gently, every change",160),"Dry it gently","Keep the skin clean and dry. Pat or rub gently until it’s dry before the new nappy goes on.",NHS),
 tab_slide(4,matv,"Give it nappy-free time","Leave the nappy off when you can, so the skin can breathe. A mat on the floor is the safest place for it.",NHS),
 tab_slide(5,big("Snug","not tight",170),"Check the nappy fits","Nappies should fit properly. Too tight can irritate the skin. Skip plastic pants over nappies.",NHS),
 tab_slide(6,big("No talc","no soap, lotion or bubble bath",150),"Keep it simple","Soap, baby lotion and bubble bath can irritate. The NHS says don’t use talc or antiseptic creams on nappy rash.",NHS),
 tab_slide(7,big("Pharmacist","can suggest a cream",130),"Ask before you buy a cream","If the rash bothers your baby, ask a pharmacist. See your GP or health visitor if it doesn’t go, spreads, or your baby has a high temperature.",NHS)]
last=hero_last(baby(PH,1080,760,.5,.5,1.0),"Changing kit sorted?","Compare changing mat and changing bag prices from UK shops.",PINK)
render(ROOT+"/out/g",[cover]+s+[last],"",CSS,NAVY)
pp=pin_product("NAPPY RASH TIPS UK","Nappy rash: 7 NHS tips to prevent it",MATH,430,"£69",f"Price on BabySorted, {DATE}",
  ["Change wet nappies ASAP","Water or fragrance-free wipes","No talc, soap or bubble bath"],"+4 more, incl. when to see a GP","Compare changing mat prices at babysorted.com",
  "Source: NHS. See your GP or health visitor if a rash doesn’t go or spreads.","#fff",NAVY,PINK,NAVY,"#fff",title_fs=72)
shot_pin(ROOT+"/out/g_pp",css("#fff",NAVY,NAVY,"#fff"),pp)
ff=fb_hero(baby(PH,1080,540,.5,.4,1.0),pin_tags("Parenting Tips","Bathtime &amp; Changing"),"Nappy rash? 7 NHS tips",
 ["Change wet nappies as soon as you can","Water or fragrance-free wipes","Pat the skin dry gently","Give it nappy-free time","A snug, not tight, nappy","No talc, soap or bubble bath","Ask a pharmacist about a cream"],
 MAT,250,"#fff",NAVY,PINK,NAVY,"Source: NHS. See your GP or health visitor if it doesn’t go, spreads or comes with a high temperature.","Compare changing mat prices at babysorted.com",line=PINK,title_fs=56,photo_h=540)
shot_fb(ROOT+"/out/g",css("#fff",NAVY,NAVY,"#fff"),ff)
