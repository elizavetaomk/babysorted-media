# Pink "height ruler" layout (4 Dec 2026): pink bg, navy cm ruler strip on the left with a mint marker, product on a white panel,
# navy handle-range badge. Used for: #71 Best pushchairs for tall parents. Ordinary buying advice: no Source labels, no prices.
# Handle ranges are the makers' figures from the product details in the BabySorted catalog (4 Dec 2026): Egg 3 99-111cm,
# Out 'n' About Nipper Single V6 73-108cm, Bugaboo Cub 89-108cm, iCandy Peach 7 95-105cm.
from dec05_lib import *
CSS=css(PINK,NAVY,NAVY,"#fff")
EG=b("egg.png",900); NI=b("nipper.png",900); CU=b("cub.png",1000); PE=b("peach.png",900)
PH=14; SP="Handle heights: makers’ figures, listed on BabySorted"
cover=hero_cover(baby(PH,1080,800,.42,.45,1.25),tags("Buying guide","Pushchairs"),"Best pushchairs for tall parents","Stop stooping on the school run.",
  f'<img src="{EG}" style="height:330px;max-width:290px;object-fit:contain;{SH}">',1,card=PINK,title_fs=76,pill="Swipe before you buy")
s=[e_slide("THE TOP NUMBER",pimg(EG,500,700),"Check the highest handle height","“Adjustable” can mean just a few cm. Look for the handle range in cm and check the top end.","Egg 3: 99–111 cm",40,SP),
 e_slide("TWO HEIGHTS AT HOME?",pimg(NI,490,760),"Get a wide range","If one of you is much shorter, a wide range suits you both. This Out ’n’ About Nipper V6 goes from 73 to 108 cm.","Nipper V6: 73–108 cm",90,SP),
 e_slide("YOUR NUMBER",word("Floor to hands","your comfy height in cm",120),"Find your own handle height","Stand straight, arms relaxed, elbows slightly bent. Measure from the floor to your hands. Shop for that number.",None,200),
 e_slide("STRIDE ROOM",pimg(PE,490,760),"Mind your feet","Tall parents often kick the basket or rear axle. Walk at your full stride in the shop before you buy.","Peach 7: 95–105 cm",None,SP),
 e_slide("SEAT HEIGHT",pimg(CU,470,760),"A higher seat saves your back","A higher seat or carrycot means less bending to lift your baby in and out, many times a day.","Bugaboo Cub: 89–108 cm",None,SP),
 e_slide("COMPACT STROLLERS",word("Fixed?","check before you buy",190),"Watch for fixed handles","Many compact strollers have a fixed handle. If it’s too low for you, nothing will fix it later.",None,320),
 e_slide("LAST CHECK",word("Push it","loaded, on a kerb",200),"Test it with weight in","Push it with weight in the seat and the basket, and tip it up a kerb. A load changes how it feels.",None,None)]
last=hero_last(baby(PH,1080,760,.42,.45,1.25),"Stand tall, compare prices","Compare pushchair prices from UK shops in one place.","#fff")
pin=pin_hero(baby(PH,1000,660,.42,.45,1.25),pin_tags("Buying guide","Pushchairs"),"Tall parent? 6 pram checks",
 ["Check the top handle height","Wide range if heights differ","Find your own handle height","Room for a full stride","Higher seat, less bending","Fixed handle? Check it first"],
 EG,300,PINK,NAVY,NAVY,"#fff","Handle heights are the makers’ figures, listed on BabySorted.","Compare pushchair prices at babysorted.com",line="#fff",photo_h=660,title_fs=58)
render(ROOT+"/out/e",[cover]+s+[last],pin,CSS,NAVY)
