# Product-led main pins (Pinterest format test, 15-30 Dec) and Facebook 4:5 images for the 16-18 Dec 2026 posts, plus the photo-led
# lunchtime pins. Facts and sources as in bouncer_stamps_pink.py, teat_drops_navy.py, toddler_track_white.py and play_blocks_mint.py.
# Lunch L1 (moved to Sat 19 Dec): Moses basket or bedside crib safety basics (topic of #53). The Lullaby Trust "Product guide" (bedside cribs since 2020
#   should meet BS EN 1130:2019; Moses baskets BS EN 1466:2014 or :2023; mattress firm, head sinks no more than a few mm; flat; fitted
#   waterproof cover; fits with no gaps; no extra padding; same room as an adult day and night) and "Baby monitors" (same room for the
#   first six months, day or night). Photo 59. Product: Tutti Bambini Cozee Air 2 (no price shown).
# Lunch L2 (moved to Sun 20 Dec): burping your baby (topic of #31 bottle feeding starter kit). NHS Best Start in Life "How to burp your baby" (support
#   head and neck; over the shoulder, walking can help; sitting on your lap leaning slightly forward, chin supported, no pressure on throat;
#   face down across your lap; a couple of minutes is enough; trapped wind: lie on back, massage tummy, bicycle legs; still struggling: talk
#   to your health visitor). Photo 57. Product: Puggle muslin squares (no price shown).
# Prices re-read from the BabySorted catalog 18 Dec 2026 (unchanged for the products shown).
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
from dec16_lib import *
HV=b("a_haven.png",900); TT=b("b_teats.png",900); DI=b("c_dino.png",900); GW=b("c_gaws.png",900); GY=b("d_gym.png",900)
CZ=b("l_cozee.png",700); MU=b("l_muslin.png",700)
P="Price on BabySorted, 18 Dec 2026"
# --- product-led main pins
a=pin_product("BABY BOUNCER SAFETY","Baby bouncer safety: 7 rules to know",HV,500,"£99",P,
  ["Awake and watched only","Asleep? Move them to a cot","Floor only, never a table"],
  "+4 more rules, incl. second-hand checks","Compare bouncer prices at babysorted.com",
  "Sources: The Lullaby Trust, the UK safer baby sleep charity; RoSPA, the UK accident prevention charity.",PINK,NAVY,"#fff",NAVY,"#fff")
shot_pin(ROOT+"/out/a_pp",css(PINK,NAVY,NAVY,"#fff"),a)
bb=pin_product("BOTTLE FEEDING TIPS","Bottle teats: which flow, and when to change",TT,330,"£5.99",P,
  ["Slow flow for newborns","Bottle almost flat","Check teats every wash"],
  "+4 more teat tips from the NHS","Compare bottle and teat prices at babysorted.com",
  "Source: NHS.",NAVY,"#fff","#fff",PINK,NAVY,title_fs=72)
shot_pin(ROOT+"/out/b_pp",css(NAVY,"#fff",NAVY,"#fff"),bb)
c=pin_product("COT TO BED","When to move from cot to toddler bed",DI,440,"£89.95",P,
  ["Most move at 18 months to 3","Climbing out? Time to switch","Window locks, stair gates"],
  "+4 more checks before the big move","Compare toddler bed prices at babysorted.com",
  "Sources: NHS; RoSPA, the UK accident prevention charity.","#fff",NAVY,ROSE,NAVY,"#fff")
shot_pin(ROOT+"/out/c_pp",css("#fff",NAVY,NAVY,"#fff"),c)
d=pin_product("BABY PLAY IDEAS 0-12 MONTHS","Baby play ideas for the first year (NHS)",GY,470,"£71.25",P,
  ["You’re the best toy","From 4 months: toys to reach","Free toys from around the house"],
  "+5 more ideas and toy safety checks","Compare play gym prices at babysorted.com",
  "Source: NHS.",MINT,NAVY,"#fff",NAVY,"#fff",title_fs=72)
shot_pin(ROOT+"/out/d_pp",css(MINT,NAVY,NAVY,"#fff"),d)
# --- Facebook 4:5
fa=fb_hero(baby(54,1080,630,.52,.45,1.3),pin_tags("Tips","Play &amp; Development"),"Bouncer safety: 6 rules",
 ["Awake and watched only","Asleep? Move them to a cot","Head can flop when tilted","Floor only, never a table","Swings and rockers too","Second-hand? Check recalls"],
 HV,250,PINK,NAVY,NAVY,"#fff","Sources: The Lullaby Trust, the UK safer baby sleep charity; RoSPA, the UK accident prevention charity.","Compare bouncer prices at babysorted.com",line="#fff")
shot_fb(ROOT+"/out/a",css(PINK,NAVY,NAVY,"#fff"),fa)
fbb=fb_hero(baby(68,1080,630,.55,.55,1.1),pin_tags("Tips","Nursing &amp; Feeding").replace("background:#051F45;color:#fff",f"background:{PINK};color:#051F45"),"Bottle teats: 6 NHS tips",
 ["Slow flow for newborns","Faster flow as they grow","Round or natural shape","Bottle almost flat","Teat flat? Release the vacuum","Never prop the bottle"],
 TT,170,NAVY,"#fff",PINK,NAVY,"Source: NHS.","Compare bottle and teat prices at babysorted.com",line="rgba(255,255,255,.25)")
shot_fb(ROOT+"/out/b",css(NAVY,"#fff",NAVY,"#fff"),fbb)
fc=fb_hero(baby(32,1080,630,.5,.17,1.0),pin_tags("Tips","Kids Furniture").replace("background:#fff;color:#051F45",f"background:{PINK};color:#051F45"),"Cot to big bed: 6 checks",
 ["Most move at 18 months to 3","Climbing out? Time to switch","Cot bed or toddler bed","Low, with side guards","Window locks, stair gates","No bunk beds under 6"],
 DI,220,"#fff",NAVY,NAVY,"#fff","Sources: NHS; RoSPA, the UK accident prevention charity.","Compare toddler bed prices at babysorted.com",line=PINK)
shot_fb(ROOT+"/out/c",css("#fff",NAVY,NAVY,"#fff"),fc)
fd=fb_hero(baby(48,1080,630,.6,.4,1.25),pin_tags("Parenting Tips","Play &amp; Development"),"Play in year one: 6 ideas",
 ["You’re the best toy","Peek-a-boo, count toes","From 4 months: toys to reach","Free toys from home","Water play, always with you","Check toys for small parts"],
 GY,230,MINT,NAVY,NAVY,"#fff","Source: NHS.","Compare play gym prices at babysorted.com",line="#fff")
shot_fb(ROOT+"/out/d",css(MINT,NAVY,NAVY,"#fff"),fd)
# --- lunchtime photo-led pins (also used on Facebook)
l1=pin_hero(baby(59,1000,660,.5,.42,1.15),pin_tags("Tips","Kids Furniture"),"Moses basket or crib: 6 safety checks",
  ["Bedside crib: BS EN 1130:2019","Moses basket: BS EN 1466","Firm, flat mattress","Waterproof cover, no gaps","No extra padding","Same room, first 6 months"],
  CZ,300,PINK,NAVY,NAVY,"#fff","Source: The Lullaby Trust, the UK safer baby sleep charity.","Compare bedside crib prices at babysorted.com",line="#fff",photo_h=660,title_fs=56)
shot_pin(ROOT+"/out/l1",css(PINK,NAVY,NAVY,"#fff"),l1)
l2=pin_hero(baby(57,1000,660,.42,.3,1.0),pin_tags("Tips","Nursing &amp; Feeding"),"Burping your baby: 3 holds",
  ["Support head and neck","Over your shoulder, then walk","Sitting on your lap, lean forward","Face down across your lap","A couple of minutes is enough","Still windy? Ask your health visitor"],
  MU,280,"#fff",NAVY,NAVY,"#fff","Source: NHS.","Compare muslin prices at babysorted.com",line=PINK,photo_h=660,title_fs=60)
shot_pin(ROOT+"/out/l2",css("#fff",NAVY,NAVY,"#fff"),l2)
