# Trial Reels for Sat 2 - Mon 4 Jan 2027 (13:00 and 17:00), oldest post without a Reel first:
# Sat 13:00 Pushchair winter care (1 Jan 20:00), Sat 17:00 Price check footmuffs (2 Jan 09:00),
# Sun 13:00 Gagging or choking (2 Jan 20:00), Sun 17:00 Price check high chairs (3 Jan 09:00),
# Mon 13:00 Nursery wardrobe (3 Jan 20:00; price slide left out), Mon 17:00 Price check nursery furniture (4 Jan 09:00).
# Price-check Reels keep the coupons (they are the content). Facts and sources as in each template.
# Render slides first: python3 reel_slides.py <template> ri_reel / rj_reel / rk_reel / rl_reel / rm_reel / rn_reel
from reel_from_slides import *
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/out"
J=[("ri",[1,2,3,4,5,6,8,9],"Pushchair makers say road salt and grit can damage the frame and wheels.","#F1D3DF","#051F45"),
   ("rj",[1,2,3,4,5,6,7,8],"Same footmuff, up to £49.01 apart between UK shops.","#051F45","#FFFFFF"),
   ("rk",[1,2,4,5,6,7,8,10],"Gagging is loud. Choking is often quiet, says the NHS.","#DDF5E3","#051F45"),
   ("rl",[1,2,3,4,5,6,7,8],"Same high chair, up to £50 apart between UK shops.","#051F45","#FFFFFF"),
   ("rm",[1,2,3,4,5,6,7,9],"Heavy furniture should be attached to the wall, says GOV.UK.","#FFFFFF","#051F45"),
   ("rn",[1,2,3,4,5,6,7,8],"Same nursery furniture, up to £162 apart between UK shops.","#051F45","#FFFFFF")]
for k,idx,hook,bg,fg in J:
    R=f"{OUT}/{k}_reel"; os.makedirs(f"{OUT}/{k}",exist_ok=True)
    fr=make_reel(f"{OUT}/{k}/reel.mp4",[f"{R}/slide_{i}.png" for i in idx],hook,bg,fg,[2.2]+[3]*(len(idx)-2)+[2.6])
    Image.open(fr[0]).convert("RGB").save(f"{OUT}/{k}/reel_cover.jpg",quality=90)
