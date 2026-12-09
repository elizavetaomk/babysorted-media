# Lunchtime Pinterest extras for 10-11 Dec 2026 (reuse published topics; photo-led pins, one photo each, no IG, no Stories).
# L1 Thu 10 Dec: cot mattress checks (topic of #11 How to choose a cot mattress). Facts: The Lullaby Trust "Mattresses and bedding"
#    (firm, flat, protected by a waterproof cover; head should sink no more than a few millimetres; no raised or cushioned edges; good
#    condition with no rips, tears or sagging; fits the cot properly with no gaps; a second-hand mattress needs a 100% waterproof cover,
#    no rips, tears or water damage, and a fire-resistant label).
# L2 Fri 11 Dec: high chair meals (topics #25 / #30 high chairs, Parenting Tips #65 weaning). Facts: NHS "Your baby's first solid foods"
#    (always use a securely fitted safety harness in a high chair; sitting upright so they can swallow properly; always stay with your
#    baby when they're eating in case they choke; choking is different from gagging), NHS Best Start in Life "How to start weaning"
#    (never force them to eat; let them have a go with the spoon), RoSPA "Falls" hub (always use a securely fitted five-point harness).
from dec10_lib import *
MB=b("mat_boori.png",800)
l1=pin_hero(baby(31,1000,660,.42,.3,1.0),pin_tags("Tips","Kids Furniture").replace("background:#051F45;color:#fff",f"background:{MINT};color:#051F45"),"Cot mattress: 6 quick checks",
  ["Firm: head sinks only a few mm","Flat, no padded edges","Waterproof cover, no rips","Fits the cot, no gaps","No sagging anywhere","Used one? Find the fire label"],
  MB,150,NAVY,"#fff",MINT,NAVY,"Source: The Lullaby Trust, the UK safer baby sleep charity.","Compare cot mattress prices at babysorted.com",line="rgba(255,255,255,.25)",photo_h=660,title_fs=58)
shot_pin(ROOT+"/out/l1",css(NAVY,"#fff",NAVY,"#fff"),l1)
HC=b("hc_nesta.png",600)
l2=pin_hero(baby(30,1000,660,.42,.42,1.25),pin_tags("Parenting Tips","High Chairs"),"High chair meals: 6 safe habits",
  ["Strap in every time","Sit them upright to swallow","Stay with them all meal","Gagging isn’t choking","Let them lead, never force","Let them try the spoon"],
  HC,360,MINT,NAVY,NAVY,"#fff","Sources: NHS; RoSPA, the UK accident prevention charity.","Compare high chair prices at babysorted.com",line="#fff",photo_h=660,title_fs=56)
shot_pin(ROOT+"/out/l2",css(MINT,NAVY,NAVY,"#fff"),l2)
