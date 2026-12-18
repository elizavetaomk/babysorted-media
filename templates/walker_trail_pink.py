# Pink "trail tiles" layout (reused from trail_tiles_pink, 22 Nov), 18 Dec 2026. Used for: Baby walkers: what UK experts say
# (Mon 21 Dec 2026, 09:00). Photo 66 (toddler walking in a park).
# Facts: RoSPA "Accidents to children" ("The use of baby-walkers and table-mounted high chairs is not recommended").
# Hull University Teaching Hospitals NHS Trust physiotherapy leaflet "On your marks, get set, go" (physiotherapists and other health
# professionals do not recommend baby walkers; they do not teach a child to walk; some studies show they can delay walking; can cause toe
# walking that may continue; risks: falls down stairs, head injuries, burns, trapped arms and legs; a walker can move faster than you can react;
# if used: feet flat on the floor, never leave the child, away from steps, open doors, fires, cookers, radiators and trailing wires, max 20
# minutes at a time; floor play strengthens muscles, babies need a safe space on the floor; push-along toy: hold it steady at first).
# Own check only: APCP (Association of Paediatric Chartered Physiotherapists) baby walkers leaflet, June 2024.
# Prices read from the BabySorted catalog 18 Dec 2026: Le Toy Van Rainbow Walker & Puzzle £99.95, Globber Baby Walker 2in1 Sunshine £59.99.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec16_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
CSS=css(PINK,NAVY,NAVY,"#fff")+".t2{background:#fff;box-shadow:none}"
LT_=b("f_ltv.png",900); GL=b("f_globber.png",900)
PH=66
def trail(k,n=8):
    x=90+(k-1)*(900/(n-1))
    return f'''<svg style="position:absolute;left:0;top:40px" width="1080" height="80"><path d="M60 50 C 250 10, 400 80, 560 40 S 900 20, 1020 50" stroke="#fff" stroke-width="8" stroke-dasharray="2 20" stroke-linecap="round" fill="none"/></svg>
<div class="h" style="position:absolute;left:{x-32}px;top:52px;width:64px;height:64px;border-radius:50%;background:{NAVY};color:#fff;font-size:32px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 8px {PINK}">{k}</div>'''
def tile(bg,a,c,fs=86): return f'<div style="flex:1;background:{bg};border-radius:36px;padding:34px 30px;display:flex;flex-direction:column;justify-content:center"><div class="h" style="font-size:{fs}px">{a}</div><div class="b" style="font-size:34px;margin-top:14px;line-height:1.3;font-weight:600">{c}</div></div>'
def ptile(src,h): return f'<div style="flex:1;background:#fff;border-radius:36px;display:flex;align-items:center;justify-content:center;padding:20px"><img src="{src}" style="height:{h}px;max-width:100%;object-fit:contain;{SH}"></div>'
def sl(k,kick,title,body,tiles,src=None):
    return trail(k)+f'''<div style="position:absolute;left:60px;right:60px;top:150px;height:420px;display:flex;gap:22px">{tiles}</div>
<div style="position:absolute;left:70px;right:70px;top:620px"><div class="kick">{kick}</div><div class="h" style="font-size:64px;margin-top:6px">{title}</div><div class="b" style="margin-top:14px;font-size:36px">{body}</div></div>{src_line(src,1110)}'''
ROSL="Source: RoSPA, the UK accident prevention charity"
cover=hero_cover(baby(PH,1080,800,.55,.55,1.55),tags("Tips","Play &amp; Development"),"Baby walkers don’t teach babies to walk","UK physios and RoSPA say skip them. Here’s what helps instead.",
  f'<img src="{LT_}" style="height:250px;max-width:280px;object-fit:contain;{SH}">',1,card=PINK,fg=NAVY,pill_bg=NAVY,pill_fg="#fff",title_fs=68)
s=[sl(1,"THE ADVICE","Sit-in walkers: not recommended","RoSPA says the use of baby walkers is not recommended. NHS children’s physios don’t recommend them either.",tile("#fff","Sit-in","baby walker")+tile(ROSE,"✕","not recommended",120),ROSL),
 sl(2,"MYTH","They don’t teach walking","Physios say walkers don’t teach a baby to walk. Some studies show they can even delay walking.",tile("#fff","Walk?","not from a walker")+tile(ROSE,"Later","walking can be delayed"),NHS),
 sl(3,"TIPTOES","They can cause toe-walking","A walker can make a baby walk on tiptoes, and the habit can carry on once they walk alone.",tile("#fff","Tiptoe","walking")+tile(ROSE,"Lasts","after walking alone",80),NHS),
 sl(4,"SPEED","Faster than you can react","The risks are falls down stairs, head injuries, burns and trapped arms or legs.",tile("#fff","Stairs","falls")+tile(ROSE,"Burns","and trapped limbs",80),NHS),
 sl(5,"INSTEAD","Floor time builds muscles","Give your baby a safe space on the floor to roll, crawl and pull up. Floor play helps them get strong.",tile("#fff","Floor","roll, crawl, pull up")+tile(ROSE,"Safe","space to move"),NHS),
 sl(6,"WHEN THEY STAND","Try a push-along toy","Once they pull up to stand, a push-along toy helps. Hold it steady at first so it doesn’t run ahead of them.",ptile(LT_,370)+tile(ROSE,"Hold","it steady at first"),NHS),
 sl(7,"ALREADY HAVE ONE?","If you still use one","Feet flat on the floor, never leave them, and keep away from steps, doors, cookers and radiators. 20 minutes at a time, tops.",tile("#fff","20 min","at a time, max",80)+tile(ROSE,"Never","leave them alone",80),NHS)]
def pk(src,h,price,name): return f'<div style="flex:1;background:#fff;border-radius:36px;padding:24px 14px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;text-align:center"><img src="{src}" style="height:{h}px;max-width:100%;object-fit:contain;{SH}"><div class="h" style="font-size:40px;margin-top:10px">{price}</div><div style="font-size:21px;font-weight:600;opacity:.75;line-height:1.25">{name}</div></div>'
s.append(trail(8)+f'''<div style="position:absolute;left:60px;right:60px;top:150px;height:440px;display:flex;gap:18px">{pk(LT_,280,"£99.95","Le Toy Van wooden push-along walker")}{pk(GL,230,"£59.99","Globber 2-in-1 push walker and ride-on")}</div>
<div style="position:absolute;left:70px;right:70px;top:640px"><div class="kick">PUSH-ALONG</div><div class="h" style="font-size:64px;margin-top:6px">Two push-along walkers</div><div class="b" style="margin-top:14px;font-size:36px">Your baby walks behind these, not inside. Check the age and weight limits on each one.</div></div>
<div style="position:absolute;left:70px;right:70px;top:1110px;font-size:23px;font-weight:700;opacity:.7">Prices on BabySorted, 18 Dec 2026</div>''')
last=hero_last(baby(PH,1080,760,.55,.55,1.55),"First steps soon? Compare prices","Compare push-along walker prices from UK shops in one place.","#fff")
render(ROOT+"/out/f",[cover]+s+[last],"",CSS,NAVY)
pp=pin_product("BABY WALKER SAFETY","Baby walkers: what UK experts say",LT_,470,"£99.95","Price on BabySorted, 18 Dec 2026",
  ["Sit-in walkers: not recommended","They don’t teach walking","Floor time builds muscles"],
  "+4 more tips, incl. push-along toys","Compare push-along walker prices at babysorted.com",
  "Sources: RoSPA, the UK accident prevention charity; NHS.",PINK,NAVY,"#fff",NAVY,"#fff",title_fs=76)
shot_pin(ROOT+"/out/f_pp",css(PINK,NAVY,NAVY,"#fff"),pp)
ff=fb_hero(baby(PH,1080,630,.55,.5,1.6),pin_tags("Tips","Play &amp; Development"),"Baby walkers: 6 things to know",
 ["Sit-in walkers: not recommended","They don’t teach walking","Can cause toe-walking","Risk of falls down stairs","Floor time builds muscles","Push-along toy once standing"],
 LT_,250,PINK,NAVY,NAVY,"#fff","Sources: RoSPA, the UK accident prevention charity; NHS.","Compare push-along walker prices at babysorted.com",line="#fff")
shot_fb(ROOT+"/out/f",css(PINK,NAVY,NAVY,"#fff"),ff)
# Lunch L3 Mon 21 Dec 13:00: tummy time (topic of Parenting Tips "Baby hates tummy time?", 8 Nov). NHS "Physical activity guidelines for
#   children under 5" (at least 30 minutes of tummy time spread through the day while awake; supervised floor play); NHS North West London
#   Healthier Together "Tummy time" (start soon after birth; first weeks 1 to 2 minutes; build up to 10 to 15 minutes several times a day;
#   supervised, while awake). Photo 38. Product: Done by Deer Tummy Time Activity Pillow (no price shown).
MP=b("m_pillow.png",700)
l3=pin_hero(baby(38,1000,660,.47,.42,1.25),pin_tags("Parenting Tips","Play &amp; Development").replace("background:#051F45;color:#fff",f"background:{PINK};color:#051F45"),"Tummy time: 6 NHS tips",
  ["Start soon after birth","First weeks: 1 to 2 minutes","Build up to 10 to 15 minutes","At least 30 minutes a day","Only when awake, with you","Sleep is always on the back"],
  MP,230,NAVY,"#fff",PINK,NAVY,"Source: NHS.","Compare tummy time toy prices at babysorted.com",line="rgba(255,255,255,.25)",photo_h=660,title_fs=60)
shot_pin(ROOT+"/out/l3",css(NAVY,"#fff",NAVY,"#fff"),l3)
