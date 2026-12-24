# Facebook comparison-intro images (owner's test, 24 Dec 2026) for the 25-26 Dec main posts. Facts are from each product's catalog
# description; prices read from the BabySorted catalog 24 Dec 2026.
# A Second-hand cot: Mamas & Papas Vyne Cot White/Oak £159 (cot, 2 base heights, birth to 18 months per the maker);
#   Tutti Bambini Alba Mini Cot Bed White £159 (3 mattress heights, converts to toddler bed and sofa); Misha Cot Bed Golden Oak & Sage £179
#   (3 mattress positions, cot to toddler bed to sofa bed).
# B Toys: Mamas & Papas Lamb Chime £6.40 (0m+, hidden chime, ribbon loop for pram or car seat); Eddie Elephant Chime £6.40 (0m+, hidden
#   chime, faux fur); Flower Grabber Ring Rattle £6.40 (0m+, rattle, crinkly petals).
# C Car seat: Maxi-Cosi CabrioFix i-Size £129.95 (rearward-facing infant carrier, newborn inlay, seat belt or ISOFIX base); Britax Römer
#   Dualfix M Plus 360 £169 (61-105 cm, 3 months to 4 years, rotates 360, rear or forward facing); Maxi-Cosi Pearl 360 £174.97 (3 months
#   to 4 years, rotation via the base, sold separately).
# D Boxing Day: Etta Nursing Chair £349 CuddleCo vs £499 Natural Baby Shower; Venus Max Double £249 Ickle Bubba vs £349 Kiddies Kingdom;
#   Origin Wardrobe Cashmere £360 Tutti Bambini vs £450 Kiddies Kingdom.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from fb_compare import *
D="24 Dec 2026"; PN=f"Prices on BabySorted, {D}"
G=lambda n,w=700: b(n,w)
a=fb_compare("CHOOSING A COT? STEP 1","3 cots side by side",
 [(G("fc_vyne.png"),210,"Mamas &amp; Papas Vyne Cot, White/Oak","£159",[("Type","Cot"),("Base heights","2"),("Use","Birth to 18 months")]),
  (G("fc_alba.png"),210,"Tutti Bambini Alba Mini Cot Bed","£159",[("Type","Mini cot bed"),("Mattress heights","3"),("Turns into","Toddler bed, sofa")]),
  (G("a_cot.png"),210,"Tutti Bambini Misha Cot Bed, Sage","£179",[("Type","Cot bed"),("Mattress heights","3"),("Turns into","Toddler bed, sofa bed")])],
 PN,["3 cots to compare","Every UK shop’s price","7 checks for a second-hand cot"],"Finish on babysorted.com",PINK,NAVY,"#fff",ROSE)
shot_fb(ROOT+"/out/e_fbc",css(PINK,NAVY,NAVY,"#fff"),a)
bb=fb_compare("FIRST TOY? STEP 1","3 soft toys from birth",
 [(G("fc_lamb.png"),230,"Mamas &amp; Papas Lamb Chime Soft Toy","£6.40",[("Age on label","From birth"),("Sound","Hidden chime"),("Extra","Loop for the pram")]),
  (G("fc_eddie.png"),220,"Mamas &amp; Papas Eddie Elephant Chime","£6.40",[("Age on label","From birth"),("Sound","Hidden chime"),("Feel","Soft faux fur")]),
  (G("b_rattle.png"),230,"Mamas &amp; Papas Flower Ring Rattle","£6.40",[("Age on label","From birth"),("Sound","Rattle + crinkle"),("Feel","Soft petals")])],
 PN,["3 first toys to compare","Every UK shop’s price","8 safety checks for new toys"],"Finish on babysorted.com",NAVY,"#fff","#fff",MINT)
shot_fb(ROOT+"/out/f_fbc",css(NAVY,"#fff",MINT,NAVY),bb)
c=fb_compare("REPLACING A CAR SEAT? STEP 1","3 car seats to compare",
 [(G("c_cabrio.png"),230,"Maxi-Cosi CabrioFix i-Size","£129.95",[("Type","Infant carrier"),("From","Birth, newborn inlay"),("Fitting","Seat belt or ISOFIX base")]),
  (G("c_seat.png"),230,"Britax Römer Dualfix M Plus 360","£169",[("Type","Rotating seat"),("Fits","61–105 cm"),("Age","3 months to 4 years")]),
  (G("fc_pearl.png"),240,"Maxi-Cosi Pearl 360","£174.97",[("Type","Rotating seat"),("Age","3 months to 4 years"),("Note","Base sold separately")])],
 PN,["3 seats to compare","Every UK shop’s price","Check it fits your car"],"Finish on babysorted.com","#fff",NAVY,PINK,ROSE,title_fs=60)
shot_fb(ROOT+"/out/g_fbc",css("#fff",NAVY,NAVY,"#fff"),c)
d=fb_compare("BOXING DAY · STEP 1","Same product, different price",
 [(G("d_etta.png"),220,"CuddleCo Etta Nursing Chair, Sea Salt Stripe","£349",[("Lowest at","CuddleCo"),("Another shop","£499"),("Gap","£150")]),
  (G("d_venus.png"),230,"Ickle Bubba Venus Max Double Stroller","£249",[("Lowest at","Ickle Bubba"),("Another shop","£349"),("Gap","£100")]),
  (G("d_wardrobe.png"),230,"Tutti Bambini Origin Wardrobe, Cashmere","£360",[("Lowest at","Tutti Bambini"),("Another shop","£450"),("Gap","£90")])],
 PN+". Prices can change.",["3 of 6 price gaps","The other 3 gaps","4 checks before you buy in the sales"],"See all 6 on babysorted.com",NAVY,"#fff","#fff",ROSE,title_fs=60)
shot_fb(ROOT+"/out/h_fbc",css(NAVY,"#fff",ROSE,NAVY),d)
