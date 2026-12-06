# Navy "shape card" layout (4 Dec 2026): navy bg, product on a white panel (left), big mint number + shape name (right), white text.
# Used for: #69 Nursing pillows: which shape suits you? Labelled facts: NHS "Breastfeeding: positioning and attachment" (get comfortable
# before a feed; use pillows or cushions if necessary; hold baby close, nose level with the nipple; bring your baby to the breast),
# NHS Best Start in Life "Breastfeeding positions" (rugby hold good after a caesarean, no pressure on tummy and scar; sit with a cushion or
# pillow along your side), The Lullaby Trust baby sleeping products (babies shouldn't lie on or have anything soft around them when
# sleeping; no sleeping in inclined positions). Pillows shown (4 Dec update): Avery Row Riverbank, Puggle Feedy, M&P Seedling pregnancy pillow, Doomoo Softy, Cuddles twin, Avery Row Greenhouse Gingham, BellaMoon Mini Moon. Shape and cover advice is ours, no label. Prices: in-stock nursing pillows on BabySorted,
# 4 Dec 2026, Cuddles Collection 5-in-1 £11.95 to bbhugme Adjustable £80 (pregnancy pillow kits excluded).
from dec05_lib import *
CSS=css(NAVY,"#fff",MINT,NAVY)
SG=b("snuggle.png",900); FE=b("feedy.png",900); SD=b("seedling.png",900); LP=b("longpil.png",900); TW=b("twinpil.png",900); RB=b("riverbank.png",900); DM=b("doomoo.png",900); GG=b("gingham.png",900); BM=b("bellamoon.png",700); MB=b("mbaby.png",900)
PH=67; NHS="Source: NHS"
cover=hero_cover(baby(PH,1080,800,.42,.42,1.45),tags("Buying guide","Nursing &amp; Feeding",MINT,NAVY,"#fff"),"Nursing pillows: which shape suits you?","Your feeding position picks the pillow.",
  f'<img src="{MB}" style="height:190px;max-width:290px;object-fit:contain;{SH}">',1,card=NAVY,fg="#fff",pill_bg=MINT,pill_fg=NAVY,title_fs=68)
s=[c_slide("1","Start with you",pimg(RB,380,560),"Comfort comes first","Get comfortable before a feed, with pillows or cushions if you need them. A pillow lifts your baby, so you don’t lean down.",NHS),
 c_slide("2","C-shape",pimg(FE,380,560),"C-shape: easy to start with","Wraps round your waist for cradle holds and bottle feeds too. Pick a firm one that doesn’t flatten after a week.",price=f"Nursing pillows from £11.95 to £80 · Prices on BabySorted, {DATE}"),
 c_slide("3","Long pillow",pimg(LP,420,560),"Long pillow: two jobs","One long pillow for sleep in pregnancy, then feeds. Great in bed, bulky on a small sofa."),
 c_slide("4","After a caesarean",pimg(DM,370,560),"Keep it off the scar","The rugby hold puts no pressure on your tummy and scar. Sit with a cushion or pillow along your side.",NHS),
 c_slide("5","Twins",pimg(TW,300,580),"Two babies? Twin pillows","A wide twin pillow lets you feed both at once, one on each side. Check the cover zips off for washing."),
 c_slide("6","Covers",pimg(GG,400,560),"Buy a spare cover","Milk, sick and nappy leaks happen. A zip-off washable cover, plus a spare, saves the day."),
 c_slide("7","Not for sleep",pimg(BM,390,560),"For feeds, not sleep","If your baby drifts off, move them onto their back in their own cot or Moses basket.","Source: The Lullaby Trust, the UK safer baby sleep charity")]
last=hero_last(baby(PH,1080,760,.42,.42,1.45),"Found your shape? Compare","Compare nursing pillow prices from UK shops in one place.",MINT,fg="#fff")
pin=pin_hero(baby(PH,1000,660,.42,.42,1.45),pin_tags("Buying guide","Nursing &amp; Feeding").replace("background:#fff;color:#051F45",f"background:{MINT};color:#051F45"),"Nursing pillows by shape",
 ["Get comfy first, lean less","C-shape: the easy all-rounder","Long pillow: pregnancy to feeds","Caesarean: rugby hold, side pillow","Twins: a wide twin pillow","For feeds, never for sleep"],
 MB,170,NAVY,"#fff",MINT,NAVY,"Sources: NHS; The Lullaby Trust, the UK safer baby sleep charity.","Compare nursing pillow prices at babysorted.com",line="rgba(255,255,255,.25)",photo_h=660,title_fs=58)
render(ROOT+"/out/c",[cover]+s+[last],pin,CSS,"#fff")
