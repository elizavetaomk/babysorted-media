# Product-led pins for C (Long drives with a newborn, Tue 15 Dec 20:00) and D (Crying baby, Wed 16 Dec 09:00): first pins of the test.
# Prices read from the BabySorted catalog 15 Dec 2026: Avionaut Pixel 3 Infant Carrier £239 (Winstanleys Pramworld), M&P White Noise Machine Melba £25.
from pin_product import *
PX=b("cs_pixel.png",900); WN=b("wn_melba.png",900)
c=pin_product("NEWBORN CAR SEAT SAFETY","Long drives with a newborn: 6 checks",PX,520,"£239","Price on BabySorted, 15 Dec 2026",
  ["Keep newborn trips short","Stop often, take baby out","Head slumped? Stop, sit them up"],
  "+3 more checks before your Christmas drive","Compare car seat prices at babysorted.com",
  "Source: The Lullaby Trust, the UK safer baby sleep charity.",PINK,NAVY,"#fff",NAVY,"#fff")
L10.shot_pin(ROOT+"/out/c_pp",css(PINK,NAVY,NAVY,"#fff"),c)
d=pin_product("SOOTHING A CRYING BABY","Crying baby? 6 calm ideas that help",WN,470,"£25","Price on BabySorted, 15 Dec 2026",
  ["Check hunger, nappy, temperature","Gentle background noise","Hold, sway, walk or sing"],
  "+3 more ideas, and a free UK helpline","Compare white noise machine prices at babysorted.com",
  "Source: NHS.",MINT,NAVY,"#fff",NAVY,"#fff")
L10.shot_pin(ROOT+"/out/d_pp",css(MINT,NAVY,NAVY,"#fff"),d)
