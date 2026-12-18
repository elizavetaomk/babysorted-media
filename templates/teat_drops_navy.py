# Navy "flow drops" layout (16 Dec 2026). Used for: #23 Bottle teats: flow, shape and when to change (moved to Sat 19 Dec 2026, 09:00). Photo 68.
# Facts: NHS Best Start in Life "What you need for formula feeding" (teats: 2 basic shapes, rounded and natural; flow rates fast, medium,
# slow; slower flow generally recommended for newborns; switch to faster flow once baby is used to bottle feeding and bigger; spare bottles,
# brushes); "Bottle feeding your baby" and "Feeding on demand" (bottle almost horizontal, slightly tipped, so milk doesn't flow too fast;
# flattened teat: pull gently on the corner of the mouth to release the vacuum; never leave baby alone with a propped-up bottle, may choke;
# never force a feed); "How to sterilise feeding equipment" (check bottle and teat aren't damaged; hot soapy water, clean bottle brush;
# boiling: teats get damaged faster).
# Prices read from the BabySorted catalog 16 Dec 2026: all 9 teat packs in stock £4.40 to £13.80; Tommee Tippee Natural Start teats (2) £5.99.
from dec16_lib import *
CSS=css(NAVY,"#fff",MINT,NAVY)
TT=b("b_teats.png",900)
PH=68
cover=hero_cover(baby(PH,1080,800,.55,.55,1.15),tags("Tips","Nursing &amp; Feeding",MINT,NAVY,PINK),"Hold the bottle almost flat, not tipped up","7 teat and flow tips from the NHS.",
  f'<img src="{TT}" style="height:200px;max-width:290px;object-fit:contain;{SH}">',1,card=NAVY,fg="#fff",pill_bg=PINK,pill_fg=NAVY,title_fs=68)
T=lambda h=360: pimg(TT,h,500)
s=[drops_slide(0,"FLOW RATE",T(),"Slow flow for newborns","A slower-flow teat is generally recommended for newborns, so milk doesn’t reach their mouth too fast.",NHS),
 drops_slide((1,2),"FLOW RATE",T(),"Size up when they’re ready","Once your baby is used to bottle feeding and a bit bigger, you can move to a faster-flow teat.",NHS),
 drops_slide("all","SHAPE",word("2 shapes","rounded or natural",110),"Round or natural shape","Teats come in 2 basic shapes: rounded, and “natural” like a nipple. Try both and see which your baby prefers.",NHS),
 drops_slide(None,"ANGLE",word("Almost flat","just slightly tipped",100),"Keep the bottle almost flat","Hold it nearly horizontal, just slightly tipped, so the milk doesn’t flow too fast.",NHS),
 drops_slide(None,"TEAT FLAT?",T(),"Teat gone flat?","Gently pull on the corner of your baby’s mouth to release the vacuum, then carry on.",NHS),
 drops_slide(None,"SAFETY",word("Stay close","no propped bottles",110),"Never prop the bottle","Don’t leave your baby alone with a propped-up bottle. They could choke on the milk.",NHS),
 drops_slide(None,"EVERY WASH",T(),"Check teats every wash","Wash in hot, soapy water with a bottle brush and check teats for damage. Boiling wears them out faster.",NHS),
 drops_slide("all","PRICES",T(260),"What spare teats cost","Packs of 2 to 6 teats cost £4.40 to £13.80.",small="Prices on BabySorted, 18 Dec 2026")]
last=hero_last(baby(PH,1080,760,.55,.55,1.15),"New teats? Compare prices","Compare bottle and teat prices from UK shops in one place.",PINK,fg="#fff")
render(ROOT+"/out/b",[cover]+s+[last],"",CSS,"#fff")
