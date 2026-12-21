# White "do / don't" layout (21 Dec 2026): white bg, product or keyword on a pink panel, navy RULE n tab, a mint DO / deeper-pink DON'T /
# navy STOP badge, navy text. Used for: Swaddling: 7 safer swaddling rules (Tips · Kids Furniture), Tue 22 Dec 2026, 20:00. Photo 4 (feet in a thin
# muslin wrap; the library marks it for sleep-neutral topics, flagged to the owner).
# Facts: The Lullaby Trust "Swaddling" (thin muslin or thin cot sheet, no blankets; not above the shoulders; gently but securely; looser
# around the hips, too tight can cause developmental dysplasia of the hip; safest position on the back, never front or side; once a baby
# shows signs of rolling, stop swaddling with arms inside; check chest or back of the neck; not overdressed underneath, no hats indoors;
# 16-20C; no extra bedding over a swaddled baby; lower tog; never swaddle a baby with an infection or fever; follow each product's guidance).
# Prices read from the BabySorted catalog 21 Dec 2026: Love To Dream Swaddle Up Newborn 1.0 TOG Dark Olive £30; aden + anais Essentials
# cotton muslin 2 pack £18.66.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec21_lib import *
from pin_product import pin_product
from fb_hero import fb_hero, shot_fb
CSS=css("#fff",NAVY,NAVY,"#fff")+f".t2{{background:{PINK};box-shadow:none}}"
SW=b("c_swaddle.png",900); MU=b("c_muslin.png",700)
PH=4
big=lambda a,c,fs=150: word(a,c,fs)
cover=hero_cover(baby(PH,1080,800,.55,.5,1.1),tags("Tips","Kids Furniture",NAVY,"#fff",PINK),"Baby starting to roll? Stop swaddling arms-in",
  "Rolling, not age, is the sign. 7 safer swaddling rules from The Lullaby Trust.",
  f'<img src="{SW}" style="height:250px;max-width:280px;object-fit:contain;{SH}">',1,card="#fff",fg=NAVY,pill_bg=NAVY,pill_fg="#fff",title_fs=66)
s=[dodont_slide(1,"do",pimg(MU,500,500),"Thin fabric only","Use a thin muslin or a thin cot sheet. Never a blanket: your baby could overheat.",LT),
 dodont_slide(2,"dont",big("Shoulders","stay out of the wrap",140),"Not above the shoulders","Wrapping higher makes it easier for loose fabric to cover your baby’s face.",LT),
 dodont_slide(3,"do",pimg(SW,520,600),"Loose at the hips","Gentle but secure, with room for the legs to bend up and out. Too tight can cause hip problems.",LT,"The hip problem is called developmental dysplasia of the hip."),
 dodont_slide(4,"do",big("Back","to sleep, every time"),"Always on their back","Swaddled or not, the back is the safest position. Never put a swaddled baby down on their front or side.",LT),
 dodont_slide(5,"stop",big("Rolling?","arms out now",140),"Signs of rolling? Arms out","Once your baby shows signs of rolling, stop swaddling with their arms inside. There’s no set age.",LT),
 dodont_slide(6,"dont",big("No hat","and no extra bedding",140),"Don’t let them overheat","No hat indoors, no extra bedding on top, light layers underneath. Feel the chest or back of the neck.",LT,"16–20°C is a comfortable room for a sleeping baby."),
 dodont_slide(7,"dont",big("Fever?","no swaddle tonight",140),"Not when they’re unwell","Don’t swaddle a baby who has an infection or a fever.",LT)]
def pk(src,h,price,name): return f'<div style="flex:1;background:#fff;border-radius:36px;padding:24px 14px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;text-align:center;height:540px"><img src="{src}" style="height:{h}px;max-width:100%;object-fit:contain;{SH}"><div class="h" style="font-size:42px;margin-top:12px">{price}</div><div style="font-size:22px;font-weight:600;opacity:.75;line-height:1.25">{name}</div></div>'
s.append(f'''<div style="position:absolute;left:60px;right:60px;top:60px;height:620px;background:{PINK};border-radius:44px;display:flex;gap:22px;padding:40px;align-items:center">{pk(SW,330,"£30","Love To Dream Swaddle Up, newborn, 1.0 TOG")}{pk(MU,330,"£18.66","aden + anais cotton muslins, 2 pack")}</div>
<div style="position:absolute;left:70px;right:70px;top:730px"><div class="kick">TWO WAYS TO SWADDLE</div><div class="h" style="font-size:62px;margin-top:6px">Zip-up swaddle or muslin</div><div class="b" style="margin-top:14px;font-size:35px">A zip-up swaddle takes the folding out of it. A muslin costs less but takes practice to wrap. Follow each product’s size and weight guide.</div></div>
<div style="position:absolute;left:70px;right:70px;top:1188px;font-size:23px;font-weight:700;opacity:.7">Prices on BabySorted, {DATE}</div>''')
last=hero_last(baby(PH,1080,760,.55,.5,1.1),"Swaddle sorted?","Compare swaddle and sleeping bag prices from UK shops in one place.",PINK)
render(ROOT+"/out/c",[cover]+s+[last],"",CSS,NAVY)
pp=pin_product("SAFE SWADDLING UK","How to swaddle a baby safely: 7 rules",SW,500,"£30",f"Price on BabySorted, {DATE}",
  ["Thin fabric, never a blanket","Loose at the hips","Signs of rolling? Arms out"],
  "+4 more rules, incl. when not to swaddle","Compare swaddle prices at babysorted.com",
  "Source: The Lullaby Trust, the UK safer baby sleep charity.","#fff",NAVY,PINK,NAVY,"#fff",title_fs=72)
shot_pin(ROOT+"/out/c_pp",css("#fff",NAVY,NAVY,"#fff"),pp)
ff=fb_hero(baby(PH,1080,630,.55,.5,1.1),pin_tags("Tips","Kids Furniture"),"Swaddling: 6 safer rules",
 ["Thin fabric, never a blanket","Not above the shoulders","Loose at the hips","Always on their back","Signs of rolling? Arms out","Not when they have a fever"],
 SW,300,"#fff",NAVY,PINK,NAVY,"Source: The Lullaby Trust, the UK safer baby sleep charity.","Compare swaddle prices at babysorted.com",line=PINK,title_fs=58)
shot_fb(ROOT+"/out/c",css("#fff",NAVY,NAVY,"#fff"),ff)
