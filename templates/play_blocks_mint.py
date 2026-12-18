# Mint "play blocks" layout (16 Dec 2026). Used for: Parenting Tips #18 Play in the first year: what really helps (moved to Sun 20 Dec 2026, 09:00). Photo 48.
# Facts: NHS "Baby and toddler play ideas" (play doesn't need to be difficult or expensive; use things lying around the house; your child
# learns more from you than from any toy; from 4 months put toys near your baby to reach; water play with plastic bottles and a bowl, never
# leave a young child alone with water, a baby can drown in less than 5 cm; check toys for sharp edges or small parts; "Not suitable for
# children under 36 months" = not for under 3s; button batteries: keep away, if swallowed go to A&E straight away or call 999).
# NHS Best Start in Life "Baby moves" (newborns love it when you tickle their face or count fingers and toes; peek-a-boo; no signs of moving
# by 12 months: ask your health visitor). No price slide (Parenting Tips). Gym price read 16 Dec 2026 for the pin: £71.25.
from dec16_lib import *
CSS=css(MINT,NAVY,NAVY,"#fff")
GY=b("d_gym.png",900); RA=b("d_rattles.png",900)
PH=48
cover=hero_cover(baby(PH,1080,800,.6,.42,1.25),tags("Parenting Tips","Play &amp; Development",NAVY,"#fff","#fff"),"Your baby learns more from you than any toy","8 NHS play ideas for the first year.",
  f'<img src="{GY}" style="height:250px;max-width:290px;object-fit:contain;{SH}">',1,card=MINT,title_fs=68)
Gy=lambda h=470: pimg(GY,h,620); Ra=lambda h=380: pimg(RA,h,620)
s=[blocks_slide(1,word("You","the best toy",190),"You’re the best toy","Get stuck in yourself. Your baby learns more from you than from any toy.",NHS),
 blocks_slide(2,word("Peek-<br>a-boo","again and again",110),"Newborn games","Tickle their face, count their fingers and toes, and play peek-a-boo over and over.",NHS),
 blocks_slide(3,Gy(),"From 4 months: reach","Put toys near your baby so they can reach for them. Talk and sing while you hold them.",NHS),
 blocks_slide(4,word("£0","things you already have",170),"Free toys count","Play doesn’t need to be expensive. Use things you already have around the house.",NHS),
 blocks_slide(5,word("&lt;5 cm","of water is enough",160),"Water play, always with you","A plastic bowl and bottles make great play. Never leave a baby alone: they can drown in under 5 cm of water.",NHS),
 blocks_slide(6,Ra(),"Check every toy","Look for small parts and sharp edges. “Not suitable under 36 months” means not for under 3s.",NHS),
 blocks_slide(7,word("A&amp;E","straight away",160),"Button batteries","Keep them well away. If one is swallowed, go to A&amp;E straight away or call 999 (UK emergency, free).",NHS),
 blocks_slide(8,word("12 months","not moving yet?",110),"Not moving by 12 months?","If your baby shows no signs of moving by then, ask your health visitor for advice.",NHS)]
last=hero_last(baby(PH,1080,760,.6,.42,1.25),"Play gym shopping? Compare prices","Compare baby play gym prices from UK shops in one place.","#fff")
render(ROOT+"/out/d",[cover]+s+[last],"",CSS,NAVY)
