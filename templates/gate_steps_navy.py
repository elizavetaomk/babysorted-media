# Navy "stair steps" layout (14 Dec 2026): pink product panel, pink staircase panel with the step for each tip in white, white text.
# Used for: Pressure-fit or screw-fit stair gate? (new topic from the 7 Dec list, #19; Mon 14 Dec 2026, 20:00). Photo 55.
# Facts: NHS (Just One Norfolk, Norfolk NHS children's service) "Safety gates" (BS EN 1930:2011, fit using instructions; second-hand only with
# the standard and instructions; top-of-stairs gate uses a screw-fix fitting and no bottom bar to trip over; keep closed, don't climb over;
# check regularly it copes with a toddler's rattle; never fix one gate on top of another; use once baby can roll and get from one part of a
# room to another; remove if the child tries to climb over or can open it; don't adapt gates). nhs.uk "Baby and toddler safety" (gates at
# top and bottom of stairs until at least 2). RoSPA falls hub (wall-mounted gates top and bottom for under 24 months; EN1930:2011) - own check.
# Prices read from the BabySorted catalog 14 Dec 2026: all 5 gate listings (single gates £19.95, £25.95; 2-packs £36.95, £49.95; extension £14.95).
from dec14_lib import *
CSS=css(NAVY,"#fff",MINT,NAVY)
NT=b("g_notrip.png",900); MU=b("g_multi.png",900)
PH=55
cover=hero_cover(baby(PH,1080,800,.5,.33,1.25),tags("Comparison","Kids Furniture",MINT,NAVY,PINK),"Pressure-fit or screw-fit stair gate?","Where each one is safe.",
  f'<img src="{NT}" style="height:300px;max-width:290px;object-fit:contain;{SH}">',1,card=NAVY,fg="#fff",pill_bg=PINK,pill_fg=NAVY,title_fs=70)
s=[stair_slide(5,"TOP STEP",pimg(MU,430,560),"Top of the stairs: screw-fit","Use a gate that screws into the wall, with no bar along the floor to trip over.",NHS),
 stair_slide(0,"BOTTOM STEP",pimg(NT,430,560),"Pressure-fit: bottom or doorway","Pressure-fit gates wedge between two walls and leave no holes. Use them at the bottom of the stairs or in a doorway."),
 stair_slide(None,"BOTH ENDS",word("2+","years old",190),"A gate at each end","Keep gates at the top and the bottom of the stairs until your child is at least 2.",NHS),
 stair_slide(None,"WHEN TO FIT",word("Rolling?","fit the gates now",120),"Fit them before crawling","Put gates up once your baby can roll and get from one part of a room to another.",NHS),
 stair_slide(None,"THE LABEL",word("EN 1930","on the box",120),"Look for BS EN 1930:2011","Check the box for this safety standard. Second-hand? Only with the standard and the fitting instructions.",NHS),
 stair_slide(None,"RATTLE TEST",pimg(NT,430,560),"Give it a good rattle","Check often that it stays firm when a toddler shakes it. Never fix one gate on top of another.",NHS),
 stair_slide(None,"TAKE IT DOWN",word("Climbing?","time to remove it",115),"Climbing it? Take it down","Remove a gate once your child tries to climb over it or can open it. Don’t adapt it to stop them.",NHS),
 stair_slide(None,"PRICES",f'<div style="display:flex;gap:10px;align-items:center">{pimg(NT,300,290)}{pimg(MU,300,290)}</div>',"What a stair gate costs","Single gates £19.95 to £25.95. Twin packs £36.95 to £49.95, handy for the top and the bottom.",small="Prices on BabySorted, 14 Dec 2026")]
last=hero_last(baby(PH,1080,760,.5,.3,1.25),"Gate shopping? Compare prices","Compare stair gate prices from UK shops in one place.",PINK,fg="#fff")
pin=pin_hero(baby(PH,1000,660,.5,.3,1.3),pin_tags("Comparison","Kids Furniture").replace("background:#051F45;color:#fff",f"background:{MINT};color:#051F45"),"Stair gates: 6 safety rules",
 ["Top of stairs: screw-fit, no floor bar","Pressure-fit: bottom or doorway","Gates at both ends until 2+","Fit them once baby can roll","Look for BS EN 1930:2011","Climbing it? Take it down"],
 MU,260,NAVY,"#fff",PINK,NAVY,"Source: NHS.","Compare stair gate prices at babysorted.com",line="rgba(255,255,255,.25)",photo_h=660,title_fs=58)
render(ROOT+"/out/a",[cover]+s+[last],pin,CSS,"#fff",css(NAVY,"#fff",NAVY,"#fff"))
