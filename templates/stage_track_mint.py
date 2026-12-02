# Mint "stage track" layout (2 Dec 2026): mint bg, a three-step stage track (Teething / First foods / Self-feeding) at the top
# with the current stage in navy, the product on a white rounded card, navy text below. Used for: #64 Bibs that really work.
# No prices. Labelled facts: NHS "Baby teething symptoms" (most babies start teething at around 6 months; dribbling more than
# usual), NHS "Tips for helping your teething baby" (gently wiping their face may help prevent a rash), NHS Best Start in Life
# "Preparing food safely" (solid foods from around 6 months; always supervise babies while eating; seated safely upright in a
# highchair). Bib buying advice (absorbent backs, pockets, press studs, sleeves) is ours, no label.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from extras import *
CSS=css(MINT,NAVY,NAVY,"#fff")+".t2{background:#fff;box-shadow:none}"
NHS="Source: NHS"
SB=b("silbib.png",900); SL=b("sleeved.png",900); BA=b("bandana.png",700); DR=b("dribble.png",800)
PH=61
STAGES=["Teething","First foods","Self-feeding"]
def track(k):
    out=""
    for i,s in enumerate(STAGES):
        on=i==k
        out+=f'<div style="flex:1;text-align:center;padding:14px 8px;border-radius:30px;font-weight:800;font-size:27px;background:{NAVY if on else "#fff"};color:{"#fff" if on else NAVY};opacity:{1 if on or k<0 else .55}">{i+1} · {s}</div>'
    return f'<div style="position:absolute;left:60px;right:60px;top:56px;display:flex;gap:12px">{out}</div>'
def slide(k,inner,title,body,src="",kick=""):
    s=f'<div style="position:absolute;left:70px;right:70px;top:1190px;font-size:23px;font-weight:700;opacity:.75">{src}</div>' if src else ""
    kk=f'<div class="kick" style="margin-bottom:10px">{kick}</div>' if kick else ""
    return track(k)+f'''<div style="position:absolute;left:60px;right:60px;top:146px;height:500px;background:#fff;border-radius:44px;display:flex;align-items:center;justify-content:center;gap:30px">{inner}</div>
<div style="position:absolute;left:70px;right:70px;top:690px">{kk}<div class="h" style="font-size:66px">{title}</div><div class="b" style="margin-top:16px;font-size:38px">{body}</div></div>{s}'''
pimg=lambda s,h: f'<img src="{s}" style="height:{h}px;max-width:860px;object-fit:contain;{SH}">'
word=lambda a,c,fs=150: f'<div style="text-align:center"><div class="h" style="font-size:{fs}px">{a}</div><div style="font-weight:700;font-size:34px;opacity:.7;margin-top:6px">{c}</div></div>'
mini=lambda s,lab,h: f'<div style="text-align:center"><div style="height:300px;display:flex;align-items:flex-end;justify-content:center">{pimg(s,h)}</div><div class="h" style="font-size:30px;margin-top:18px">{lab}</div></div>'
cover=hero_cover(baby(PH,1080,800,.5,.42,1.9),'<div class="tags"><span class="tag t1">Buying guide</span><span class="tag t2">Nursing &amp; Feeding</span></div>',
 "Bibs that really work","The right bib depends on the stage.",f'<img src="{SB}" style="height:330px;{SH}">',1,card=MINT,title_fs=78,pill="Swipe for the right bib")
s2=slide(-1,mini(BA,"Bandana",250)+mini(SB,"Pocket",280)+mini(SL,"Sleeved",230),"3 stages, 3 different bibs","One bib rarely does it all. What works for dribble is useless for yoghurt, and the other way round.",kick="THE SHORT VERSION")
s3=slide(0,pimg(BA,420),"Teething: a bandana bib","Most babies start teething at around 6 months and dribble more. Gently wiping their face may help prevent a rash.",NHS)
s4=slide(0,pimg(DR,400),"Check the back, not the print","A thin printed front soaks through fast. Look for an absorbent back layer, and buy a pack: on teething days you may swap a few.")
s5=slide(1,pimg(SB,440),"First foods: a pocket bib","Solid foods start from around 6 months. A soft silicone bib with a deep pocket catches what drops and rinses clean under the tap.",NHS)
s6=slide(1,word("Pop, pop","press studs with room to grow",150),"Check the neck too","Choose a soft collar with several press-stud holes, so it fits now and later. Hook-and-loop is quick, but babies learn to pull it off.")
s7=slide(2,pimg(SL,420),"Self-feeding: sleeves on","Once your baby grabs the spoon, food goes up the arms too. A long-sleeved bib with elastic cuffs can save an outfit per meal.")
s8=slide(2,word("Wipe or wash?","pick one per stage",130),"Think about the clean-up","Silicone wipes clean in seconds. Fabric and coated sleeved bibs go in the wash, so you need more than one.")
s9=slide(-1,word("Stay close","every meal",170),"A bib is not a babysitter","Always stay with your baby while they eat, sitting upright in a highchair.",NHS,kick="SAFETY FIRST")
s10=hero_last(baby(PH,1080,760,.5,.42,1.9),"The right bib for each stage","Compare bib prices from UK shops in one place.","#fff")
pin=pin_hero(baby(PH,1000,660,.5,.42,1.9),pin_tags("Buying guide","Nursing &amp; Feeding").replace("background:#fff;color:#051F45","background:#DDF5E3;color:#051F45"),"Bibs by stage: 6 tips",
 ["Teething: a bandana bib","Wipe dribble to help stop a rash","First foods: silicone with a pocket","Soft neck with press studs to grow","Self-feeding: long sleeves, cuffs","Always stay close while they eat"],
 SB,300,MINT,NAVY,NAVY,"#fff","Source: NHS (teething, first foods and safe eating).","Compare bib prices at babysorted.com",line="#fff",photo_h=660,title_fs=58)
render(ROOT+"/out/g",[cover,s2,s3,s4,s5,s6,s7,s8,s9,s10],pin,CSS,NAVY)
