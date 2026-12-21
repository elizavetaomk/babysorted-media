# Navy "packing list" layout (21 Dec 2026): navy bg, white item card, a row of 8 tick boxes that fill up, white text.
# Used for: Hospital bag checklist (Checklist · Bags & Storage), Mon 21 Dec 2026, 20:00. Photo 21 (newborn on pink).
# Facts: NHS Best Start in Life "Hospital bag checklist" (birth plan and hospital notes; eye mask may help on the brightly lit ward;
# your own pillows; a fan or water spray to keep cool; extra-long charging cable may be useful; 2 packets of super-absorbent maternity
# pads; 5 or 6 pairs of knickers, disposable may be useful; breast pads; baby: bodysuits, vests, sleepsuits, going-home outfit, hat,
# scratch mittens, socks, snowsuit if cold, nappies, muslins, car seat for the trip home; partner: change of clothes, snacks,
# swimwear for a birth pool, spare change for the car park and vending machine).
# GOV.UK "Child car seats: the law" (children must normally use a child car seat until 12 years old or 135cm).
# NHS (MKUH car seat leaflet, as in coat_rule_mint.py): take off snowsuits and thick coats before the harness goes on.
# Prices read from the BabySorted catalog 21 Dec 2026: Done by Deer Quilted Changing Bag Sand £63.96; Cybex Cloud G3 Plus Almond Beige £174.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec21_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
CSS=css(NAVY,"#fff",PINK,NAVY)
BAG=b("a_bag.png",900); SEAT=b("a_seat.png",900)
PH=21
GOV="Source: GOV.UK"
big=lambda a,c,fs=150: word(a,c,fs)
# Product-led cover (alternates with baby-led covers, owner's decision 21 Dec 2026): the car seat big, the bag small beside it.
cover=product_cover(SEAT,600,tags("Checklist","Bags &amp; Storage",PINK,NAVY),"Pack the car seat, not just the bag",
  "The NHS hospital bag list, plus the item the law asks for on day one.",NAVY,"#fff",fg="#fff",pill_bg=PINK,pill_fg=NAVY,title_fs=74,
  extra=f'<img src="{BAG}" style="height:260px;max-width:300px;object-fit:contain;align-self:flex-end;margin-bottom:70px;{SH}">')
T=8
s=[pack_slide(1,T,pimg(SEAT,470,700),"The car seat for the drive home","By law, children must normally travel in a child car seat. That includes the first trip home, so fit it in your car before the due date.",GOV),
 pack_slide(2,T,big("Notes","and birth plan"),"Notes and birth plan on top","Pack your hospital notes and birth plan where you or your birth partner can grab them first."),
 pack_slide(3,T,big("Long","phone cable"),"An extra-long phone cable","The NHS list suggests one, so your phone still reaches you in bed. Add the charger and a music playlist."),
 pack_slide(4,T,big("Zzz","eye mask + pillow"),"An eye mask and your own pillow","Wards can be brightly lit. An eye mask may help you sleep, and your own pillows help too."),
 pack_slide(5,T,big("Cool","fan or water spray"),"A fan or water spray","The NHS list suggests a small fan or a water spray to help you keep cool in labour."),
 pack_slide(6,T,big("2 packs","maternity pads",130),"More pads than you think","2 packs of super-absorbent maternity pads, 5 or 6 pairs of knickers (disposable ones help) and breast pads."),
 pack_slide(7,T,big("Going home","outfit + hat + snowsuit",120),"Baby’s going-home kit","Vests, sleepsuits, a hat, mittens, socks, nappies and a muslin. Cold out? A snowsuit for the walk to the car.","Source: NHS","Snowsuit off before the car seat straps go on."),
 pack_slide(8,T,big("£ coins","car park + snacks",130),"Birth partner: coins and snacks","Change for the car park and vending machines, snacks, a change of clothes, and swimwear if there’s a birth pool.")]
last=hero_last(baby(PH,1080,760,.5,.42,1.15),"Bag packed? Compare prices","Compare changing bag and car seat prices from UK shops in one place.",PINK,fg="#fff")
render(ROOT+"/out/a",[cover]+s+[last],"",CSS,"#fff")
pp=pin_product("HOSPITAL BAG CHECKLIST UK","What to pack in your hospital bag",BAG,430,"£63.96",f"Price on BabySorted, {DATE}",
  ["The car seat for the drive home","An extra-long phone cable","2 packs of maternity pads"],
  "+5 more items, from the NHS list","Compare changing bag prices at babysorted.com",
  "Sources: NHS; GOV.UK.",NAVY,"#fff","#fff",PINK,NAVY,title_fs=76)
shot_pin(ROOT+"/out/a_pp",css(NAVY,"#fff",PINK,NAVY),pp)
ff=fb_hero(baby(PH,1080,630,.5,.42,1.2),pin_tags("Checklist","Bags &amp; Storage").replace("background:#051F45;color:#fff",f"background:{PINK};color:#051F45"),"Hospital bag: 6 items worth packing",
 ["Car seat for the drive home","Extra-long phone cable","Eye mask and own pillow","Fan or water spray","2 packs of maternity pads","Coins for the car park"],
 BAG,230,NAVY,"#fff",PINK,NAVY,"Sources: NHS; GOV.UK.","Compare changing bag prices at babysorted.com",line="rgba(255,255,255,.25)",title_fs=56)
shot_fb(ROOT+"/out/a",css(NAVY,"#fff",PINK,NAVY),ff)
