# Lunchtime pins for Thu 31 Dec 2026 and Fri 1 Jan 2027 (13:00), photo-led (pin_hero, control group of the Pinterest test).
# L9 Thu 31 Dec: talking to your baby (topic of Parenting Tips #70 Reading to your baby / #94 Play). Facts: NHS Best Start in Life
#   "First sounds: 0 to 6 months": face-to-face time helps baby see your face as you talk; respond when baby makes noises; talk about what
#   you're doing during nappy changes; sing songs and rhymes with actions and lots of repetition; read aloud; avoid screen time.
#   Photo 36 (laughing on a rug, crop above the chest: text on the top). Product: Avery Row Fabric Baby Book (no price).
# L10 Fri 1 Jan: early hunger signs (topic of #31 Bottle feeding starter kit / #16 Breastfeeding essentials). Facts: NHS Best Start in Life
#   "Feeding on demand": hands or fingers to suck, eyes moving around, rooting for the teat, wriggling and restless, opening and closing the
#   mouth; spotting early signs before crying makes feeding easier; never force a baby to finish a bottle. West Suffolk NHS FT "Feeding cues":
#   crying is a late sign of hunger. Photo 07 (hand holding a finger, no face). Product: Tommee Tippee Natural Start bottles (no price).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec30_lib import *
BK=b("l9_book.png",600); BT=b("l10_bottle.png",600)
l9=pin_hero(baby(36,1000,680,.5,.26,1.3),pin_tags("Parenting Tips","Play &amp; Development"),"Talking to your baby: 6 NHS ideas",
  ["Get face to face","Answer their coos and babbles","Talk through nappy changes","Sing rhymes with actions","Read aloud to them","Skip screen time"],
  BK,320,PINK,NAVY,NAVY,"#fff","Source: NHS.","Compare baby book prices at babysorted.com",line="#fff",photo_h=680,title_fs=56)
shot_pin(ROOT+"/out/l9",css(PINK,NAVY,NAVY,"#fff"),l9)
l10=pin_hero(baby(7,1000,680,.45,.55,1.0),pin_tags("Nursing &amp; Feeding","Bottles"),"Is your baby hungry? 6 early signs",
  ["Sucking hands or fingers","Rooting for the breast or teat","Opening and closing the mouth","Eyes moving around","Wriggling and restless","Crying is a late sign"],
  BT,300,NAVY,"#fff",MINT,NAVY,"Source: NHS.","Compare baby bottle prices at babysorted.com",line="#1d3a63",photo_h=680,title_fs=56)
shot_pin(ROOT+"/out/l10",css(NAVY,"#fff",MINT,NAVY),l10)
