# Trial Reels for Thu 31 Dec 2026 - Fri 1 Jan 2027 (13:00 and 17:00), oldest post without a Reel first:
# Thu 13:00 Bedside crib safety (30 Dec 20:00), Thu 17:00 Price check bedside cribs (31 Dec 09:00),
# Fri 13:00 Nappy rash tips (31 Dec 20:00), Fri 17:00 Price check changing bags (1 Jan 09:00).
# Price-check Reels keep the coupons (they are the content). Facts and sources as in each template.
# Render slides first: python3 reel_slides.py bedside_moon_mint.py re_reel / pc_cribs_navy.py rf_reel / nappy_tabs_white.py rg_reel / pc_bags_navy.py rh_reel
from reel_from_slides import *
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/out"
J=[("re",[1,2,3,4,5,6,7,9],"Most bedside crib injuries come from putting it together wrong, says The Lullaby Trust.","#DDF5E3","#051F45"),
   ("rf",[1,2,3,4,5,6,7,8],"Same bedside crib, up to £29.57 apart between UK shops.","#051F45","#FFFFFF"),
   ("rg",[1,2,3,4,6,7,8,9],"Fragranced baby wipes can cause nappy rash, says the NHS.","#FFFFFF","#051F45"),
   ("rh",[1,2,3,4,5,6,7,8],"Same changing bag, up to £46 apart between UK shops.","#051F45","#FFFFFF")]
for k,idx,hook,bg,fg in J:
    R=f"{OUT}/{k}_reel"; os.makedirs(f"{OUT}/{k}",exist_ok=True)
    fr=make_reel(f"{OUT}/{k}/reel.mp4",[f"{R}/slide_{i}.png" for i in idx],hook,bg,fg,[2.2]+[3]*(len(idx)-2)+[2.6])
    Image.open(fr[0]).convert("RGB").save(f"{OUT}/{k}/reel_cover.jpg",quality=90)
