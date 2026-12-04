# Mint "trip card" layout (4 Dec 2026): mint bg, product standing on mint, white text card below with a navy luggage-tag kicker.
# Used for: #68 Best travel cots for trips and grandparents. Labelled facts: The Lullaby Trust "Safer sleep on holiday" (don't put folded
# blankets or a quilt under the baby; some replacement mattresses can leave a gap between the mesh sides and the base; travel cot
# mattresses firm, flat, in good condition; hotel cots don't always follow safer sleep guidelines; keep the cot away from radiators,
# windows and air conditioning), Lullaby Trust early years checklist (travel cots BS EN 716-1:2017, mattresses BS EN 16890).
# Prices from the BabySorted catalog on 4 Dec 2026 (in-stock travel cots, cheapest Kinderkraft Joy Light £32.95, dearest Nuna SENA Aire / PAAL £250).
from dec05_lib import *
CSS=css(MINT,NAVY,NAVY,"#fff")
ST=b("stardust.png",900); BJ=b("bjorn.png",900); KU=b("kubbie.png",900); CO=b("contour.png",700); SE=b("sena.png",900); SL=b("slumber.png",1000)
PH=29; LUL="Source: The Lullaby Trust, the UK safer baby sleep charity"
cover=hero_cover(baby(PH,1080,800,.5,.55,1.0),tags("Buying guide","Kids Furniture",NAVY,"#fff","#fff"),"Best travel cots for trips and grandparents","One bed for home and away.",
  f'<img src="{ST}" style="height:270px;max-width:290px;object-fit:contain;{SH}">',1,card=MINT,title_fs=68,pill="Swipe before you buy")
s=[b_slide("LIGHT OR STURDY?",pimg(BJ,420,560)+pimg(KU,430,380),"Pick for where it lives","Light pop-up cots suit flights and weekends away. A sturdier cot with wheels suits a room at grandma’s.",price=f"Travel cots from £32.95 to £250 · Prices on BabySorted, {DATE}"),
 b_slide("SMALL BABY?",pimg(CO,440,700),"Look for a raised bassinet","Some travel cots have a higher bassinet level for the early months. Check the maker’s age or weight limit for it."),
 b_slide("THE MATTRESS",pimg(SE,440,760),"Use the mattress made for it","Travel cot mattresses feel thin and hard. That’s fine. Don’t add folded blankets or a quilt underneath.",LUL),
 b_slide("REPLACING IT?",pimg(ST,440,700),"Mind the gap at the sides","A wrong replacement mattress can leave a gap between the mesh sides and the base. Check the maker’s advice first.",LUL),
 b_slide("THE LABEL",word("BS EN 716","the travel cot standard",120),"Check the standard","Travel cots should meet BS EN 716, and their mattresses BS EN 16890. Look for it on the label or listing.",LUL),
 b_slide("HOTEL COT?",word("Ask first","before you book",170),"Don’t assume the hotel cot is safe","Hotel cots don’t always follow safer sleep advice. Ask ahead, and pack a waterproof sheet if you’re unsure.",LUL),
 b_slide("SET-UP",pimg(SL,400,820),"Away from heat and windows","Put the cot away from radiators, windows and air con. Then practise the fold at home before the trip.",LUL)]
last=hero_last(baby(PH,1080,760,.5,.55,1.0),"Packed? Compare first","Compare travel cot prices from UK shops in one place.","#fff")
pin=pin_hero(baby(PH,1000,660,.5,.55,1.0),pin_tags("Buying guide","Kids Furniture"),"Travel cots: 6 smart checks",
 ["Light or sturdy: pick by trip","Bassinet level for small babies","Only the mattress made for it","No blankets under the baby","Look for BS EN 716","Away from radiators and windows"],
 ST,250,MINT,NAVY,NAVY,"#fff","Source: The Lullaby Trust, the UK safer baby sleep charity.","Compare travel cot prices at babysorted.com",line="#fff",photo_h=660,title_fs=58)
render(ROOT+"/out/b",[cover]+s+[last],pin,CSS,NAVY)
