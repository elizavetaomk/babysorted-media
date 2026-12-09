# White "packing list" layout (9 Dec 2026): white bg, navy strip of mint tick circles (packed so far), product on a pink panel, navy text.
# Used for: #78 Pumping at work: what to pack (plan title "Best breast pump bags for work"). Labelled facts: NHS "Breastfeeding: back to
# work" (give your employer written notification that you're breastfeeding before returning; they must then do a specific risk
# assessment; workplace regulations require suitable facilities to rest; a clean, warm, private room, not the toilet, for expressing; a
# fridge to store milk; label and date expressed milk). NHS "Expressing breast milk" (back of the fridge up to 8 days at 4C or lower; if
# unsure of the fridge temperature, use within 3 days; cool bag with ice packs up to 24 hours; store in small quantities; pump and
# container clean and sterilised before use). Bag size by pump type: ordinary buying advice, no label.
from dec10_lib import *
CSS=css("#fff",NAVY,NAVY,"#fff")
MC=b("pb_medela.png",400); FS=b("pb_freestyle.png",900); ST=b("pb_stride.png",900); SE=b("pb_set.png",1000)
PH=50; NHS="Source: NHS"
T=7
cover=hero_cover(baby(PH,1080,800,.5,.64,1.0),tags("Buying guide","Nursing &amp; Feeding",NAVY,"#fff",PINK),"Pumping at work: what to pack","Pump, bottles and cooler in one bag.",
  f'<img src="{MC}" style="height:330px;max-width:290px;object-fit:contain;{SH}">',1,card="#fff",title_fs=74)
s=[d_slide(1,T,word("In writing","before you go back",130),"Tell work first","Before you go back, tell your employer in writing that you’re breastfeeding. They must then do a risk assessment for you.",NHS,kick="BEFORE DAY ONE"),
 d_slide(2,T,word("Private","not the toilet",180),"Ask for a proper room","Your employer must give you somewhere suitable to rest. Ask for a clean, private room to express in, and a fridge for your milk.",NHS,kick="AT WORK"),
 d_slide(3,T,f'{pimg(FS,260,380)}{pimg(ST,260,380)}',"Pick the bag by your pump","A wearable pump fits in a handbag. A double pump with tubes and bottles needs a bigger bag with padded sections.",kick="THE BAG"),
 d_slide(4,T,pimg(MC,430,600),"Cool bag: up to 24 hours","Milk that’s been cooled in the fridge can travel in a cool bag with ice packs for up to 24 hours.",NHS,kick="THE JOURNEY"),
 d_slide(5,T,word("4°C","or lower, at the back",210),"Work fridge? Check it","At 4°C or lower, at the back of the fridge, milk keeps for up to 8 days. Not sure how cold the work fridge is? Use it within 3 days.",NHS,kick="STORING"),
 d_slide(6,T,pimg(SE,340,640),"Label and date every bag","Store milk in small amounts to avoid waste, and label and date each one before it goes in the fridge or freezer.",NHS,kick="STORING"),
 d_slide(7,T,word("Spare set","clean, sterilised, ready",130),"Pack a clean spare set","Pump parts must be clean and sterilised before each use. A spare set means no washing up between sessions at work.",NHS,kick="LAST ONE")]
last=hero_last(baby(PH,1080,760,.5,.64,1.0),"Packed? Compare prices first","Compare breast pump prices from UK shops in one place.",PINK)
pin=pin_hero(baby(PH,1000,660,.5,.56,1.0),pin_tags("Buying guide","Nursing &amp; Feeding").replace("background:#fff;color:#051F45",f"background:{PINK};color:#051F45"),"Pumping at work: 6 tips",
 ["Tell work in writing first","Ask for a private room","Pick the bag by your pump","Cool bag: up to 24 hours","Unsure of the fridge? 3 days","Label and date every bag"],
 MC,300,"#fff",NAVY,PINK,NAVY,"Source: NHS.","Compare breast pump prices at babysorted.com",line=PINK,photo_h=660,title_fs=58)
render(ROOT+"/out/d",[cover]+s+[last],pin,CSS,NAVY)
