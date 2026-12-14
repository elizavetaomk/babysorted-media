# Pink "timer dial" layout (14 Dec 2026): white clock dial with the key number, product on a deeper-pink panel, navy text.
# Used for: Formula feeds away from home (new topic from the 7 Dec list, #25; Tue 15 Dec 2026, 09:00). Photo 69.
# Facts: NHS "Formula milk: common questions" (away from home: measured powder in a small clean dry container, a vacuum flask of just-boiled
# water, an empty sterilised bottle with cap and ring; flask needn't be sterilised but clean and only for baby; full and sealed keeps water
# above 70C for several hours; make up a fresh feed only when needed, water still hot; cool sealed bottle under cold running water;
# ready-to-feed liquid formula as an alternative; carrying a made-up feed is a one-off: cool, fridge, cool bag with ice pack, within 4 hours;
# no ice pack or fridge: within 2 hours; fridge: within 24 hours). No prices.
from dec14_lib import *
CSS=css(PINK,NAVY,NAVY,"#fff")
MP=b("f_mampow.png",900); FL=b("f_flask.png",500)
PH=69
two=f'<div style="display:flex;gap:26px;align-items:flex-end">{pimg(MP,300,300)}{pimg(FL,500,150)}</div>'
cover=hero_cover(baby(PH,1080,800,.45,.5,1.15),tags("Tips","Nursing &amp; Feeding",NAVY,"#fff",ROSE),"Formula feeds away from home","What to pack, how long it keeps.",
  f'<img src="{FL}" style="height:330px;max-width:290px;object-fit:contain;{SH}">',1,card="#fff",title_fs=72)
s=[dial_slide("3","things",two,"What to pack","Measured powder in a clean, dry pot, a flask of just-boiled water and an empty sterilised bottle with its cap on.",NHS,"PACK"),
 dial_slide("70°C","or hotter",pimg(FL,540,200),"Why the flask matters","A full, sealed flask keeps water above 70°C for hours. Hot water is what kills bacteria in the powder.",NHS,"KEEP IT HOT"),
 dial_slide("1","flask for baby",pimg(FL,540,200),"Keep one flask just for feeds","It doesn’t need sterilising, but keep it clean and use it only for your baby’s feeds.",NHS,"CLEAN"),
 dial_slide("Now","not before",pimg(MP,380,440),"Mix it only when needed","Make up a fresh feed when your baby wants it. Cool the sealed bottle under a cold tap before feeding.",NHS,"MIX"),
 dial_slide("No mix","needed",word("Carton","ready-to-feed",110),"The easy back-up: a carton","No flask, no mixing. Ready-to-feed liquid formula is the simple option when you can’t make up a feed.",NHS,"PLAN B"),
 dial_slide("4h","with an ice pack",pimg(MP,380,440),"Made up at home? One-off only","Cool it, chill it in the fridge, then carry it in a cool bag with an ice pack. Use it within 4 hours.",NHS,"COOL BAG"),
 dial_slide("2h","no ice pack",word("24h","in the fridge",150),"No ice pack? 2 hours","Without an ice pack or a fridge, use a made-up feed within 2 hours. In the fridge, within 24 hours.",NHS,"ROOM TEMP")]
last=hero_last(baby(PH,1080,760,.45,.5,1.15),"Packing the bag? Compare prices","Compare bottle and feeding gear prices from UK shops in one place.",ROSE)
pin=pin_hero(baby(PH,1000,660,.45,.5,1.2),pin_tags("Tips","Nursing &amp; Feeding"),"Formula on the go: 6 rules",
 ["Powder, hot flask, empty bottle","Full, sealed flask: 70°C+","Mix only when baby needs it","Carton: the no-mix back-up","Cool bag + ice pack: 4 hours","No ice pack: 2 hours"],
 FL,380,"#fff",NAVY,ROSE,NAVY,"Source: NHS.","Compare feeding gear prices at babysorted.com",line=ROSE,photo_h=660,title_fs=58)
render(ROOT+"/out/b",[cover]+s+[last],pin,CSS,NAVY,css("#fff",NAVY,NAVY,"#fff"))
