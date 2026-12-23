# White "warning light" layout (23 Dec 2026): white bg, product or keyword on a pink panel, navy CHECK n pill, a round dashboard light
# (deeper-pink "!" = warning, mint tick = may be OK, navy "!" = act), navy text.
# Used for: Car seat after a crash: replace it? (Tips · Car Seats), Thu 24 Dec 2026, 20:00. Product-led cover. Photo 82 on the last slide and FB.
# Facts: RoSPA childcarseats.org.uk "Replacing a child seat after a crash" (should be replaced even if there is no visible damage; may have
# been weakened so it won't give the same protection; may not need replacing if a very low speed impact with no or very little external
# damage to the car, or no child in the seat; very difficult to judge how severe an impact needs to be; some manufacturers say when a seat
# should be replaced; include the replacement cost in any insurance claim, a letter for insurers may help; if in any doubt, replace it).
# Prices read from the BabySorted catalog 23 Dec 2026: Britax Römer Dualfix M Plus 360 Spin Space Black £169; Maxi-Cosi CabrioFix i-Size Essential Black £129.95.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec23_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
CSS=css("#fff",NAVY,NAVY,"#fff")+f".t2{{background:{PINK};box-shadow:none}}"
SEAT=b("c_seat.png",900); CAB=b("c_cabrio.png",800)
PH=82
big=lambda a,c,fs=150: word(a,c,fs)
cover=product_cover(SEAT,560,tags("Tips","Car Seats",NAVY,"#fff",PINK),"A car seat can look fine after a crash and still be weakened",
  "When to replace it, from RoSPA, the UK accident prevention charity.","#fff",PINK,title_fs=64)
s=[light_slide(1,"act",pimg(SEAT,480,700),"Replace it, even if it looks fine","After a crash, RoSPA says a child car seat should be replaced, even with no visible damage.",ROS),
 light_slide(2,"warn",big("Hidden","damage",170),"Damage can be hidden","The seat may be weakened, so it won’t protect your child in the same way next time.",ROS),
 light_slide(3,"warn",big("Bump?","hard to judge",160),"A small bump is hard to judge","It’s very difficult to tell how hard an impact needs to be to damage a car seat.",ROS),
 light_slide(4,"ok",big("Maybe","not needed",160),"When it may not need replacing","A very low-speed bump with little or no damage to the car, or no child in the seat at the time.",ROS,"In any doubt, replace it."),
 light_slide(5,"warn",big("Manual","what the maker says",150),"Read the maker’s advice","Some car seat makers say when their seat should be replaced. Check the manual or their website.",ROS),
 light_slide(6,"ok",big("Claim","the cost too",160),"Add it to the insurance claim","Include the cost of a new seat in any insurance claim. RoSPA has a letter for insurers that may help.",ROS),
 light_slide(7,"act",big("Doubt?","replace it",160),"In any doubt, replace it","RoSPA’s advice: better safe than sorry.",ROS)]
s.append(two_prices(PINK,[(SEAT,320,"£169","Britax Römer Dualfix M Plus 360, Space Black"),(CAB,320,"£129.95","Maxi-Cosi CabrioFix i-Size, Essential Black")],
  "REPLACING ONE?","Two seats to compare","Pick the seat that fits your child’s height now, and check it fits your car before you buy."))
last=hero_last(baby(PH,1080,760,.55,.42,1.05),"Seat sorted?","Compare car seat prices from UK shops in one place.",PINK)
render(ROOT+"/out/g",[cover]+s+[last],"",CSS,NAVY)
pp=pin_product("CAR SEAT AFTER A CRASH UK","Car seat after a crash: replace it?",SEAT,500,"£169",f"Price on BabySorted, {DATE}",
  ["Replace it, even if it looks fine","Damage can be hidden","Add it to the insurance claim"],
  "+4 more checks, incl. when it may be OK","Compare car seat prices at babysorted.com",
  "Source: RoSPA, the UK accident prevention charity.","#fff",NAVY,PINK,NAVY,"#fff",title_fs=74)
shot_pin(ROOT+"/out/g_pp",css("#fff",NAVY,NAVY,"#fff"),pp)
ff=fb_hero(baby(PH,1080,630,.55,.42,1.05),pin_tags("Tips","Car Seats"),"After a crash: 6 car seat checks",
 ["Replace it, even if it looks fine","Damage can be hidden","Small bumps are hard to judge","Read the maker’s advice","Add it to the insurance claim","In any doubt, replace it"],
 SEAT,220,"#fff",NAVY,PINK,NAVY,"Source: RoSPA, the UK accident prevention charity.","Compare car seat prices at babysorted.com",line=PINK,title_fs=54)
shot_fb(ROOT+"/out/g",css("#fff",NAVY,NAVY,"#fff"),ff)
