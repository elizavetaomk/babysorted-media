# Pink "inspection tag" layout (23 Dec 2026): pink bg, white panel, navy luggage tag CHECK n, deeper-pink sticker, navy text.
# Used for: Second-hand cot: 7 checks before you use one (Tips · Kids Furniture), Wed 23 Dec 2026, 20:00. Product-led cover.
# Photo 85 (baby on the floor, any topic incl. sleep; was 61 before the owner sent new photos 23 Dec) on the last slide, pin stays product-led, FB image.
# Facts: The Lullaby Trust "Second-hand baby products" (generally advise a new mattress for each baby; a second-hand mattress should have
# a well-fitting 100% waterproof cover, no rips or tears, no water damage, be firm and flat with no sagging, fit the cot with no gaps,
# have a fire-resistant label; check the product meets British safety standards: cots and travel cots BS EN 716-1:2017, bedside cribs
# BS EN 1130:2019 and since 2020 no side that fully drops down; search for recalls incl. on GOV.UK; get the instructions from the maker;
# good condition, no broken or missing parts; no adaptations or added decorations; don't use a product differently, e.g. attach a cot to an adult bed).
# Prices read from the BabySorted catalog 23 Dec 2026: Tutti Bambini Misha Cot Bed Golden Oak & Sage £179; Silver Cross TrueFit Eco Fibre Cot Bed Mattress £79.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec23_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
CSS=css(PINK,NAVY,NAVY,"#fff")
COT=b("a_cot.png",1000); MAT=b("a_matt.png",900)
PH=85
big=lambda a,c,fs=150: word(a,c,fs)
cover=product_cover(COT,470,tags("Tips","Kids Furniture",NAVY,"#fff","#fff"),"A second-hand cot can be fine. Replace the mattress",
  "7 checks from The Lullaby Trust before you use a hand-me-down cot.",PINK,"#fff",title_fs=68,
  extra=f'<img src="{MAT}" style="height:150px;max-width:300px;object-fit:contain;align-self:flex-end;margin-bottom:90px;margin-left:-60px;{SH}">')
s=[tag_slide(1,pimg(MAT,300,760),"A new mattress if you can","The Lullaby Trust generally advises a new mattress for each baby, even when the cot is second-hand.",LT,sticker="NEW"),
 tag_slide(2,big("Firm","flat, no dips"),"Used one? Check it closely","Firm and flat with no sagging, a fully waterproof cover, and no rips, tears or water damage.",LT,sticker="PRESS"),
 tag_slide(3,pimg(COT,400,820),"No gaps around the edge","The mattress must fit the cot well, with no gaps. Check the size of both before you buy.",LT,sticker="GAPS"),
 tag_slide(4,big("Label","fire-resistant"),"Find the fire-resistant label","A cot mattress should have a fire-resistant label on it.",LT,sticker="LABEL"),
 tag_slide(5,big("BS EN 716","on the cot",120),"Look for the safety standard","Cots and travel cots should meet BS EN 716. Look on the cot, the box or the maker’s website.",LT,
   "Bedside crib? BS EN 1130:2019. Since 2020 the side shouldn’t fully drop down.",sticker="BS EN"),
 tag_slide(6,big("Recalls","+ the instructions",140),"Check for recalls and parts","Search the model for recalls, including on GOV.UK. Get the instructions from the maker. No broken or missing parts.",LT,sticker="GOV.UK"),
 tag_slide(7,big("As sold","no add-ons",140),"No add-ons, no changes","Skip cots with added decorations, and never adapt one, like fixing a cot to an adult bed.",LT,sticker="AS SOLD")]
s.append(two_prices("#fff",[(COT,300,"£179","Tutti Bambini Misha Cot Bed, Golden Oak &amp; Sage"),(MAT,170,"£79","Silver Cross TrueFit Eco Fibre Cot Bed Mattress")],
  "BUYING NEW INSTEAD?","Cot bed and mattress","A cot bed lasts into the toddler years. Buy the mattress in the exact size the cot needs.",card=PINK))
last=hero_last(baby(PH,1080,760,.42,.4,1.15),"Cot sorted?","Compare cot and cot mattress prices from UK shops in one place.","#fff")
render(ROOT+"/out/e",[cover]+s+[last],"",CSS,NAVY)
pp=pin_product("SECOND-HAND COT UK","Second-hand cot? 7 safety checks first",COT,420,"£179",f"Price on BabySorted, {DATE}",
  ["A new mattress if you can","Firm, flat, no gaps","BS EN 716 on the cot"],
  "+4 more checks, incl. recalls","Compare cot and mattress prices at babysorted.com",
  "Source: The Lullaby Trust, the UK safer baby sleep charity.",PINK,NAVY,"#fff",NAVY,"#fff",title_fs=74)
shot_pin(ROOT+"/out/e_pp",css(PINK,NAVY,NAVY,"#fff"),pp)
ff=fb_hero(baby(PH,1080,630,.42,.4,1.25),pin_tags("Tips","Kids Furniture"),"Second-hand cot: 6 checks",
 ["A new mattress if you can","Firm, flat, no sagging","No gaps around the edge","Fire-resistant label","BS EN 716 on the cot","Check for recalls"],
 COT,200,PINK,NAVY,NAVY,"#fff","Source: The Lullaby Trust, the UK safer baby sleep charity.","Compare cot prices at babysorted.com",line="#fff",title_fs=58)
shot_fb(ROOT+"/out/e",css(PINK,NAVY,NAVY,"#fff"),ff)
