# Navy "wrapped gift" layout (23 Dec 2026): navy bg, white panel crossed by deeper-pink ribbons with a bow, mint number disc, white text.
# Used for: Parenting Tips: New toys on Christmas Day, 8 safety checks (Parenting Tips · Play & Development), Thu 24 Dec 2026, 09:00.
# Baby-led cover, photo 79 (smiling close-up; new photo 23 Dec, replaced 36).
# Facts: GOV.UK OPSS "Button batteries campaign: how to stay safe" (swallowed: go straight to A&E or call 999, act fast even without
# symptoms, bring the packaging, no food or drink, don't make them vomit; compartments not secured by a screw: move out of reach;
# spares out of reach, not loose in drawers; dead batteries can still hurt; items incl. remotes, car key fobs, scales, novelty singing Santas).
# NHS (Great Ormond Street Hospital "Button batteries - using them safely": greeting cards that make a sound; go to A&E as quickly as possible).
# GOV.UK "12 rules to help you shop safely for children this Christmas" (festive novelties can look like toys; age markings relate to
# risks such as small parts and sharp points; loose ribbons; clear boxes, plastic bags and wire once toys are unwrapped; check owned toys for wear).
# Price read from the BabySorted catalog 23 Dec 2026: Mamas & Papas Grateful Garden Flower Grabber Ring Rattle £6.40.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec23_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
CSS=css(NAVY,"#fff",MINT,NAVY)+".t2{box-shadow:inset 0 0 0 3px #fff}"
RAT=b("b_rattle.png",800)
PH=79
big=lambda a,c,fs=150: word(a,c,fs)
NG="Sources: NHS; GOV.UK"
cover=hero_cover(baby(PH,1080,800,.5,.53,1.0),tags("Parenting Tips","Play &amp; Development",MINT,NAVY,"#fff"),
  "Singing cards and toy remotes hide button batteries",
  "8 safety checks for new toys on Christmas Day.",f'<img src="{RAT}" style="height:240px;max-width:250px;object-fit:contain;{SH}">',1,
  card=NAVY,fg="#fff",pill_bg=MINT,pill_fg=NAVY,title_fs=62)
s=[gift_slide(1,big("Screw?","on every battery lid"),"Check every battery lid","A button battery lid should be closed with a screw. If it isn’t, keep that item out of reach.",GOV),
 gift_slide(2,big("Hidden","in cards and remotes",140),"Not just in toys","Singing cards, remotes, car keys, kitchen scales and novelty Santas can all have button batteries.",NG),
 gift_slide(3,big("A&amp;E","straight away",170),"Swallowed one? Go to A&amp;E now","Go straight to A&amp;E or call 999, even if your child seems fine. No food or drink, and don’t make them sick.",NG,"Take the packaging or the toy with you if you can."),
 gift_slide(4,big("Spares","out of reach",150),"Spares and dead ones too","Keep spare batteries locked away, not loose in a drawer. Used batteries can still badly hurt a child.",GOV),
 gift_slide(5,pimg(RAT,420,500),"Read the age mark","Age warnings are about real risks like small parts and sharp points, not how clever your child is.",GOV),
 gift_slide(6,big("Decor","is not a toy",160),"Decorations aren’t toys","Festive novelties can look like toys. Keep them up high, away from little hands.",GOV),
 gift_slide(7,big("Bin it","bags, ribbon, wire",150),"Clear the wrapping fast","Plastic bags, loose ribbons and wire ties are a risk. Clear them as soon as presents are open.",GOV),
 gift_slide(8,big("Worn?","old favourites",150),"Check hand-me-down toys","Old toys can wear out. Look for sharp edges, loose parts or filling coming through.",GOV)]
last=hero_last(baby(PH,1080,760,.5,.53,1.0),"Toys sorted?","Compare baby toy prices from UK shops in one place.",MINT,fg="#fff")
render(ROOT+"/out/f",[cover]+s+[last],"",CSS,"#fff")
pp=pin_product("BABY TOY SAFETY UK","New toys at Christmas: 8 safety checks",RAT,470,"£6.40",f"Price on BabySorted, {DATE}",
  ["Check every battery lid","Swallowed one? A&amp;E now","Read the age mark"],
  "+5 more checks, incl. hidden batteries","Compare baby toy prices at babysorted.com",
  "Sources: NHS; GOV.UK.",NAVY,"#fff","#fff",MINT,NAVY,title_fs=74)
shot_pin(ROOT+"/out/f_pp",css(NAVY,"#fff",MINT,NAVY),pp)
ff=fb_hero(baby(PH,1080,630,.5,.53,1.0),pin_tags("Parenting Tips","Play &amp; Development"),"New toys: 6 safety checks",
 ["Check every battery lid","Batteries hide in cards","Swallowed one? A&amp;E now","Read the age mark","Clear the wrapping fast","Check old favourites"],
 RAT,220,NAVY,"#fff",MINT,NAVY,"Sources: NHS; GOV.UK.","Compare baby toy prices at babysorted.com",line="#1d3a63",title_fs=58)
shot_fb(ROOT+"/out/f",css(NAVY,"#fff",MINT,NAVY),ff)
