# Facebook 4:5 images for the posts still waiting on 15-16 Dec 2026: C Long drives with a newborn (photo 60), D Crying baby (photo 51).
# Same facts and sources as road_stops_white.py and calm_waves_mint.py.
from fb_hero import *
PX=b("cs_pixel.png",900); WN=b("wn_melba.png",900)
c=fb_hero(baby(60,1080,630,.5,.33,1.0),pin_tags("Tips","Car Seats"),"Long drive with a newborn?",
 ["Keep newborn trips short","Regular breaks, baby out","Adult in the back, or a mirror","Slumped? Stop, sit them up","Hats and coats off in the car","Out of the seat on arrival"],
 PX,250,PINK,NAVY,NAVY,"#fff","Source: The Lullaby Trust, the UK safer baby sleep charity.","Compare car seat prices at babysorted.com",line="#fff")
shot_fb(ROOT+"/out/c",css(PINK,NAVY,NAVY,"#fff"),c)
d=fb_hero(baby(51,1080,630,.47,.3,1.0),pin_tags("Parenting Tips","Nursery"),"Crying baby? 6 calm ideas",
 ["Check hunger, nappy, temperature","Gentle background noise","Hold, sway, walk or sing","Warm bath or a back rub","Need a break? Baby down safely","Cry-sis (UK, free): 0800 448 0737"],
 WN,250,"#fff",NAVY,MINT,NAVY,"Source: NHS.","Compare soother prices at babysorted.com",line=MINT)
shot_fb(ROOT+"/out/d",css(MINT,NAVY,NAVY,"#fff").replace("background:#DDF5E3;","background:#fff;",1),d)
