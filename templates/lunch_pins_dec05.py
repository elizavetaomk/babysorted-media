# Lunchtime Pinterest extras for 5-7 Dec 2026 (reuse published topics; photo-led pins, one photo each, no IG, no Stories).
# L5 Sat 5 Dec: bath time safety (topic of Parenting Tips #55). Facts: NHS "Washing and bathing your baby" (run the cold water first,
#    then add hot; warm not hot, check with wrist or elbow; never leave your baby alone in the bath, even for a second; RoSPA recommends
#    bath seats are not used), NHS Best Start in Life "Bathing your baby" (fill to about 8 to 10cm), RoSPA "Baby bath seats"
#    (bath seats are not safety devices).
# L6 Sun 6 Dec: safe nappy changes (topic of #44 changing units). Facts: NHS "How to change your baby's nappy" (best place is a mat or
#    towel on the floor; get everything you need in one place; never walk away or turn your back; don't rely on the straps), NHS baby and
#    toddler safety (don't leave baby unattended on a bed, sofa or changing table), RoSPA nappy sacks (can cause suffocation or choking;
#    never leave them in or near a cot, pram or changing area).
# L7 Mon 7 Dec: clean pump, safe milk (topics #4 / #41 breast pumps). Facts: NHS "Expressing breast milk" (wash hands before you start;
#    pump and container clean and sterilised; fridge up to 8 days at 4C or lower; freezer up to 6 months at -18C or lower; cool bag with
#    ice packs up to 24 hours), NHS "Sterilising baby bottles" (hot soapy water after feeds; rinse in clean cold water before sterilising;
#    dishwasher cleans but does not sterilise).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from extras import *
def shot(out,CSS,body):
    os.makedirs(out,exist_ok=True)
    with sync_playwright() as p:
        br=p.chromium.launch(); pg=br.new_page(viewport=dict(width=1000,height=1500),device_scale_factor=2)
        pg.set_content(f"<html><head><style>{CSS.replace('width:1080px;height:1350px','width:1000px;height:1500px')}</style></head><body>{body}</body></html>"); pg.wait_for_timeout(350)
        pg.screenshot(path=f"{out}/pin.png"); br.close()
    Image.open(f"{out}/pin.png").resize((667,1000)).save(f"{out}/pinp.png")
ROS="RoSPA, the UK accident prevention charity"
NA=b("nati.png",700)
l5=pin_hero(baby(8,1000,660,.5,.4,1.1),pin_tags("Parenting Tips","Bathtime &amp; Changing"),"Bath time: 6 safety checks",
  ["Cold water in first, then hot","Warm, not hot: elbow test","About 8 to 10cm of water","Never leave them alone in it","Bath seats aren’t safety devices","Empty the bath straight after"],
  NA,200,PINK,NAVY,NAVY,"#fff",f"Sources: NHS; {ROS}.","Compare baby bath prices at babysorted.com",line="#fff",photo_h=660,title_fs=58)
shot(ROOT+"/out/l5",css(PINK,NAVY,NAVY,"#fff"),l5)
MT=b("mat.png",600)
l6=pin_hero(baby(52,1000,660,.5,.42,1.6),pin_tags("Parenting Tips","Bathtime &amp; Changing"),"Nappy changes: 6 safe habits",
  ["Change on a mat on the floor","Get everything ready first","Never turn your back","Don’t rely on the straps","Nappy sacks out of reach","No sacks near the cot or pram"],
  MT,290,MINT,NAVY,NAVY,"#fff",f"Sources: NHS; {ROS}.","Compare changing mat prices at babysorted.com",line="#fff",photo_h=660,title_fs=58)
shot(ROOT+"/out/l6",css(MINT,NAVY,NAVY,"#fff"),l6)
MA=b("mam.png",700)
l7=pin_hero(baby(43,1000,660,.62,.4,1.7),pin_tags("Tips","Nursing &amp; Feeding").replace("background:#fff;color:#051F45",f"background:{PINK};color:#051F45"),"Expressing: clean and store",
  ["Wash your hands first","Hot soapy water, then rinse","Sterilise pump parts","Fridge (4°C or less): 8 days","Freezer: up to 6 months","Cool bag, ice packs: 24 hours"],
  MA,280,"#fff",NAVY,PINK,NAVY,"Source: NHS. A dishwasher cleans but doesn’t sterilise.","Compare breast pump prices at babysorted.com",line=PINK,photo_h=660,title_fs=58)
shot(ROOT+"/out/l7",css("#fff",NAVY,NAVY,"#fff"),l7)
