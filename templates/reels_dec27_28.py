# Trial Reels for Sun 27 - Mon 28 Dec 2026 (13:00 and 17:00), oldest post without a Reel first (Boxing Day deals skipped: dated sale):
# Sun 13:00 Car seat after a crash (26 Dec 20:00), Sun 17:00 Price check car seats (27 Dec 09:00),
# Mon 13:00 High chair at 6 months (27 Dec 20:00), Mon 17:00 Price check high chairs (28 Dec 09:00).
# Price-check Reels keep the coupons (they are the content); info Reels skip the price slide. Facts and sources as in each template.
# Render slides first: python3 reel_slides.py crash_lights_white.py rg_reel / pc_carseats_navy.py ri_reel / hc_ready_mint.py rj_reel / pc_highchairs_navy.py rk_reel
from reel_from_slides import *
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/out"
J=[("rg",[1,2,3,4,5,6,8,10],"A car seat can look fine after a crash and still be weakened, says RoSPA.","#FFFFFF","#051F45"),
   ("ri",[1,2,3,4,5,6,7,9],"Same car seat, up to £100 apart between UK shops.","#051F45","#FFFFFF"),
   ("rj",[1,2,4,5,6,7,8,10],"Chewing fists isn’t a sign your baby is ready for solids, says the NHS.","#DDF5E3","#051F45"),
   ("rk",[1,2,3,4,5,6,7,9],"Same high chair, up to £44.50 apart between UK shops.","#051F45","#FFFFFF")]
for k,idx,hook,bg,fg in J:
    R=f"{OUT}/{k}_reel"; os.makedirs(f"{OUT}/{k}",exist_ok=True)
    fr=make_reel(f"{OUT}/{k}/reel.mp4",[f"{R}/slide_{i}.png" for i in idx],hook,bg,fg,[2.2]+[3]*(len(idx)-2)+[2.6])
    Image.open(fr[0]).convert("RGB").save(f"{OUT}/{k}/reel_cover.jpg",quality=90)
