# Lunchtime Pinterest extras for 1-2 Dec 2026 (moved from the unapproved 28-29 Nov drafts in lunch_pins_nov28.py).
# L1 Tue 1 Dec: baby-safe Christmas. L2 Wed 2 Dec: baby seat in the front. Facts and sources: see lunch_pins_nov28.py.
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
l1=pin_hero(baby(26,1000,680,.42,.45,1.0),pin_tags("Parenting Tips","Play &amp; Development"),"A baby-safe Christmas: 6 checks",
  ["Decorations up high: they’re not toys","Under 3? Check the toy’s age label","Lights: UK safety mark, off at bedtime","Candles out of reach, away from the tree","Tidy trailing cables from new gadgets","Lock spare button batteries away"],
  None,0,"#fff",NAVY,PINK,NAVY,f"Sources: {ROS}; GOV.UK.","Compare baby gift prices at babysorted.com",line=PINK,photo_h=660,title_fs=56)
shot(ROOT+"/out/l1",css("#fff",NAVY,NAVY,"#fff"),l1)
CG=b("cloudg3.png",800)
l2=pin_hero(baby(54,1000,640,.56,.52,1.6),pin_tags("Tips","Car Seats"),"Baby seat in the front? 5 rules",
  ["The back seat is safer","Rear-facing: airbag must be off","Check the car handbook first","Forward-facing: seat right back","Never in a side-facing seat"],
  CG,200,MINT,NAVY,NAVY,"#fff",f"Sources: GOV.UK; {ROS}. A rear-facing seat in front of an active airbag is illegal.","Compare car seat prices at babysorted.com",line="#fff",photo_h=640,title_fs=58)
shot(ROOT+"/out/l2",css(MINT,NAVY,NAVY,"#fff"),l2)
