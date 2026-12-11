# Navy "screen check" layout reused for #4 (new topic, proposed 7 Dec) Pushchair wheels: air, foam or EVA? (Sun 13 Dec 2026, 20:00).
# Ordinary buying advice, no labels. Wheel types taken from catalog descriptions: Out'n'About Nipper V6 (12" air-filled tyres,
# swivel-lock front wheel), Thule Urban Glide 3 (air tyres), Thule Spring 2 and Nuna Mixx Next (foam-filled tyres),
# Ickle Bubba Stomp Stride (treaded EVA wheels).
from dec12_lib import *
CSS=css(NAVY,"#fff",MINT,NAVY)
NP=b("w_nipper.png",900); GL=b("w_glide.png",900); SP=b("w_spring.png",900); MX=b("w_mixx.png",900); ST=b("w_stomp.png",900)
PH=37; T=6
cover=hero_cover(baby(PH,1080,800,.5,.36,1.0),tags("Comparison","Pushchairs",PINK,NAVY,MINT),"Pushchair wheels: air, foam or EVA?","Pick the tyres for your walks.",
  f'<img src="{SP}" style="height:330px;max-width:290px;object-fit:contain;{SH}">',1,card=NAVY,fg="#fff",pill_bg=MINT,pill_fg=NAVY,title_fs=72)
s=[screen(1,T,two(NP,GL,470,450),"Air-filled: the softest ride","Air tyres soak up grass, gravel and forest paths. The catch: they can puncture and need pumping up.",small="Seen on: Out’n’About Nipper V6, Thule Urban Glide 3"),
 screen(2,T,two(SP,MX,470,450),"Foam-filled: no flat tyres","They look like air tyres but can’t go flat. The ride is a little firmer, and there’s no pump to carry.",small="Seen on: Thule Spring 2, Nuna Mixx Next"),
 screen(3,T,pimg(ST,480,560),"EVA wheels: light and simple","Hard foam wheels with no upkeep, common on compact strollers. Fine on pavements, but you feel kerbs and cobbles.",small="Seen on: Ickle Bubba Stomp Stride"),
 screen(4,T,word("Bigger","rolls over kerbs",190,NAVY),"Bigger wheels, easier kerbs","Large rear wheels roll over kerbs and roots more easily. Smaller wheels make a smaller fold."),
 screen(5,T,word("Lock","the front wheel off-road",210,NAVY),"Lock the front wheel off-road","Swivel front wheels steer easily in shops. On rough ground, lock them straight so they don’t wobble."),
 screen(6,T,word("Your walks","pick tyres to match",120,NAVY),"Match wheels to your walks","Mostly pavements and buses? EVA or foam is fine. Fields and forest paths every week? Go for air or big foam tyres.")]
last=hero_last(baby(PH,1080,760,.5,.36,1.0),"Know your wheels? Compare prices","Compare pushchair prices from UK shops in one place.",MINT,fg="#fff")
pin=pin_hero(baby(PH,1000,660,.5,.36,1.0),pin_tags("Comparison","Pushchairs").replace("background:#fff;color:#051F45",f"background:{MINT};color:#051F45"),"Pushchair wheels: which type?",
 ["Air: softest, can puncture","Foam-filled: never goes flat","EVA: light, feels bumps","Bigger wheels, easier kerbs","Lock the front wheel off-road","Match wheels to your walks"],
 SP,320,NAVY,"#fff",MINT,NAVY,"","Compare pushchair prices at babysorted.com",line="rgba(255,255,255,.25)",photo_h=660,title_fs=58)
render(ROOT+"/out/e",[cover]+s+[last],pin,CSS,"#fff",css(NAVY,"#fff",NAVY,"#fff"))
