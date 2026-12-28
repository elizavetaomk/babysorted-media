# Trial Reels for Tue 29 - Wed 30 Dec 2026 (13:00 and 17:00), oldest post without a Reel first:
# Tue 13:00 Pram in the January sales (28 Dec 20:00), Tue 17:00 Price check pushchairs (29 Dec 09:00),
# Wed 13:00 Nursery furniture sets (29 Dec 20:00), Wed 17:00 Price check nursery furniture (30 Dec 09:00).
# Price-check Reels keep the coupons (they are the content). Facts and sources as in each template.
# Render slides first: python3 reel_slides.py sale_tags_white.py ra_reel / pc_pushchairs_navy.py rb_reel / set_tape_pink.py rc_reel / pc_furniture_navy.py rd_reel
from reel_from_slides import *
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/out"
J=[("ra",[1,2,3,4,5,6,8,9],"Sale items have the same refund rights as full price, says GOV.UK.","#FFFFFF","#051F45"),
   ("rb",[1,2,3,4,5,6,7,9],"Same pushchair, up to £400 apart between UK shops.","#051F45","#FFFFFF"),
   ("rc",[1,2,3,4,6,7,9],"Most nursery furniture sets don’t include a mattress.","#F1D3DF","#051F45"),
   ("rd",[1,2,3,4,5,6,7,9],"Same nursery set, up to £216.99 apart between UK shops.","#051F45","#FFFFFF")]
for k,idx,hook,bg,fg in J:
    R=f"{OUT}/{k}_reel"; os.makedirs(f"{OUT}/{k}",exist_ok=True)
    fr=make_reel(f"{OUT}/{k}/reel.mp4",[f"{R}/slide_{i}.png" for i in idx],hook,bg,fg,[2.2]+[3]*(len(idx)-2)+[2.6])
    Image.open(fr[0]).convert("RGB").save(f"{OUT}/{k}/reel_cover.jpg",quality=90)
