# Lunchtime Pinterest extras for 3-4 Dec 2026 (reuse published topics; photo-led pins, one photo each, no IG, no Stories).
# L3 Thu 3 Dec: stop furniture tipping (topics #19 / #60; moved from the unapproved 30 Nov draft in lunch_pins_nov28.py).
#    Facts: RoSPA accidents to children (unsecured drawers pull over easily; furniture at risk of being pulled over should be
#    secured to the wall), RoSPA flat-screen TVs (anti-tip straps; plasterboard: fix brackets into the wooden studs; discourage
#    toddlers from pulling up on the TV), RoSPA falls hub (never place furniture near windows; window restrictors upstairs).
# L4 Fri 4 Dec: cut finger foods safely (topic of #65 First foods). Facts: NHS Best Start in Life "Preparing food safely"
#    (small round fruits like grapes, cherries, berries, cherry tomatoes into quarters; sausages in half then lengthways; no whole
#    nuts or popcorn under 5; melon and apple in slices not chunks; carrots etc. in narrow batons or steamed soft; supervise,
#    seated upright in a highchair).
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
SL=b("sleigh.png",700)
l3=pin_hero(baby(47,1000,660,.62,.5,1.0),pin_tags("Tips","Kids Furniture"),"Stop furniture tipping: 6 checks",
  ["Fix drawers and tall units to the wall","Strap the TV with anti-tip straps","Plasterboard? Fix into the studs","Keep furniture away from windows","Window restrictors upstairs","No pulling up on drawers or the TV"],
  SL,280,ROSE,NAVY,NAVY,"#fff",f"Source: {ROS}.","Compare nursery furniture prices at babysorted.com",line="#fff",photo_h=660,title_fs=56)
shot(ROOT+"/out/l3",css(ROSE,NAVY,NAVY,"#fff"),l3)
PL=b("plate.png",700)
l4=pin_hero(baby(71,1000,660,.45,.5,1.0),pin_tags("Parenting Tips","Nursing &amp; Feeding"),"Finger foods: cut them safe",
  ["Grapes, berries, cherry tomatoes: quarters","Sausages: halve, then cut lengthways","Apple and melon: slices, not chunks","Carrots: narrow batons or steamed soft","No whole nuts or popcorn under 5","Sit upright, and stay with them"],
  PL,230,PINK,NAVY,NAVY,"#fff","Source: NHS.","Compare weaning gear prices at babysorted.com",line="#fff",photo_h=660,title_fs=58)
shot(ROOT+"/out/l4",css(PINK,NAVY,NAVY,"#fff"),l4)
