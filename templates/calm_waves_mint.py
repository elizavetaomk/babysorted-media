# Mint "calm card" layout (14 Dec 2026): white card with soft deeper-pink sound-wave rings around the product or a short word, navy pill, navy text.
# Used for: Parenting Tips - Crying baby? Calm ideas that help (new topic from the 7 Dec list, #29; Wed 16 Dec 2026, 09:00). Photo 51.
# Facts: NHS "Soothing a crying baby" (reasons: hunger, dirty or wet nappy, tiredness, cuddle, wind, too hot or cold, boredom,
# overstimulation; gentle background noise; hold, sway, talk, sing, sling; pram walk or drive, asleep in car seat -> firm flat surface;
# stroke back; warm bath calms some, others cry more; lie them down after a feed, too much rocking can keep them awake; crying increases
# around 2 weeks, reduces around 3 months, afternoon and evening hardest; put baby safely in cot or pram, close the door, 10 minutes;
# never shake; Cry-sis 0800 448 0737 free, 9am to 10pm, 7 days; GP or 111 if unwell). No prices.
from dec14_lib import *
CSS=css(MINT,NAVY,NAVY,"#fff")
WN=b("wn_melba.png",900)
PH=51
cover=hero_cover(baby(PH,1080,800,.47,.33,1.0),tags("Parenting Tips","Nursery",NAVY,"#fff","#fff"),"Crying baby? Calm ideas that help","And a plan for you, too.",
  f'<img src="{WN}" style="height:300px;max-width:290px;object-fit:contain;{SH}">',1,card=MINT,title_fs=72)
s=[calm_slide(1,word("Check","one thing at a time",150),"Run through the basics","Hungry, wet nappy, tired, too hot or cold, wind, bored or overstimulated? Try one at a time.",NHS),
 calm_slide(2,pimg(WN,420,500),"Gentle background noise","A steady, gentle sound in the background can distract a crying baby and help them settle.",NHS),
 calm_slide(3,word("Sway","hold, walk, sing",160),"Hold, sway, walk","Hold them close and sway, talk or sing. A walk in the pram helps some babies settle.",NHS),
 calm_slide(4,word("Bath?","calms some babies",150),"A warm bath or a back rub","Gently stroke their back. A warm bath calms some babies, but others cry more. See what works for yours.",NHS),
 calm_slide(5,word("Less","rocking after a feed",160),"Sometimes, less is more","Too much rocking and singing can keep a baby awake. After a feed, try lying them down calmly.",NHS),
 calm_slide(6,word("2 wk – 3 m","crying often peaks",110),"It often peaks, then eases","Crying tends to build from around 2 weeks and eases around 3 months. Evenings are often hardest.",NHS,kick="GOOD TO KNOW"),
 calm_slide(7,word("10 min","just for you",150),"Need a break? Put baby down","Lay your baby safely in their cot or pram, close the door and take 10 minutes. Never shake a baby.",NHS,kick="FOR YOU"),
 calm_slide(8,word("0800 448 0737","Cry-sis helpline, UK",88),"You don’t have to cope alone","Cry-sis: free call, 9am to 10pm, 7 days. Worried your baby is unwell? Call your GP or NHS 111.",NHS,kick="HELP")]
last=hero_last(baby(PH,1080,760,.47,.32,1.0),"Calmer evenings? Compare prices","Compare white noise machine prices from UK shops in one place.","#fff")
pin=pin_hero(baby(PH,1000,660,.47,.3,1.05),pin_tags("Parenting Tips","Nursery"),"Crying baby? 6 calm ideas",
 ["Check hunger, nappy, temperature","Gentle background noise","Hold, sway, walk or sing","Warm bath or a back rub","Need a break? Baby down safely","Cry-sis (UK, free): 0800 448 0737"],
 WN,250,"#fff",NAVY,MINT,NAVY,"Source: NHS.","Compare soother prices at babysorted.com",line=MINT,photo_h=660,title_fs=58)
render(ROOT+"/out/d",[cover]+s+[last],pin,CSS,NAVY,css("#fff",NAVY,NAVY,"#fff"))
