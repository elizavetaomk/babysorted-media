# Trial Reels for Thu 17 and Fri 18 Dec 2026 (13:00 and 17:00), oldest post without a Reel first:
# Thu 13:00 #89 Long drives with a newborn (15 Dec 20:00), Thu 17:00 #90 Crying baby (16 Dec 09:00),
# Fri 13:00 #16 Bouncers (16 Dec 20:00), Fri 17:00 #23 Bottle teats (17 Dec 09:00). Price slides skipped. Facts as in each post's template.
# Render slides first: python3 reel_slides.py <template> r89_reel / r90_reel / ra_reel / rb_reel
from reel_from_slides import *
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/out"
J=[("r89",[1,2,3,4,5,6,9],"Sleeping upright for too long can affect a newborn’s breathing.","#FFFFFF","#051F45"),
   ("r90",[1,2,3,4,8,9,10],"Crying often builds from about 2 weeks and eases by about 3 months.","#DDF5E3","#051F45"),
   ("ra",[1,2,3,4,5,6,10],"7 in 10 parents in a Lullaby Trust survey let babies sleep in a bouncer.","#F1D3DF","#051F45"),
   ("rb",[1,2,3,5,7,8,10],"Tip the bottle up and the milk flows too fast. Keep it almost flat.","#051F45","#FFFFFF")]
for k,idx,hook,bg,fg in J:
    R=f"{OUT}/{k}_reel"; os.makedirs(f"{OUT}/{k}",exist_ok=True)
    fr=make_reel(f"{OUT}/{k}/reel.mp4",[f"{R}/slide_{i}.png" for i in idx],hook,bg,fg,[2.2]+[3]*(len(idx)-2)+[2.6])
    Image.open(fr[0]).convert("RGB").save(f"{OUT}/{k}/reel_cover.jpg",quality=90)
