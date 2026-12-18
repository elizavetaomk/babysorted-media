# Trial Reels for Sat 19 - Mon 21 Dec 2026 (13:00 and 17:00), oldest post without a Reel first. The 16 Dec batch was not approved, so
# its posts moved: #16 Bouncers Fri 18 Dec 20:00, #23 Teats Sat 19 Dec 09:00, #13 Toddler bed Sat 19 Dec 20:00, #18 Play Sun 20 Dec 09:00.
# Sat 13:00 #89 Long drives (15 Dec 20:00), Sat 17:00 #90 Crying baby (16 Dec 09:00), Sun 13:00 #16 Bouncers, Sun 17:00 #23 Teats,
# Mon 13:00 #13 Toddler bed, Mon 17:00 #18 Play. Price slides skipped. Facts and sources as in each post's template.
# Render slides first: python3 reel_slides.py <template> r89_reel / r90_reel / ra_reel / rb_reel / rc_reel / rd_reel
from reel_from_slides import *
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/out"
J=[("r89",[1,2,3,4,5,6,9],"Sleeping upright for too long can affect a newborn’s breathing.","#FFFFFF","#051F45"),
   ("r90",[1,2,3,4,8,9,10],"Crying often builds from about 2 weeks and eases by about 3 months.","#DDF5E3","#051F45"),
   ("ra",[1,2,3,4,5,6,10],"7 in 10 parents in a Lullaby Trust survey let babies sleep in a bouncer.","#F1D3DF","#051F45"),
   ("rb",[1,2,3,5,7,8,10],"Tip the bottle up and the milk flows too fast. Keep it almost flat.","#051F45","#FFFFFF"),
   ("rc",[1,2,3,5,6,7,8,10],"Climbing out of the cot? That’s the sign it’s time for a bed.","#FFFFFF","#051F45"),
   ("rd",[1,2,3,4,5,6,7,10],"Your baby learns more from you than from any toy.","#DDF5E3","#051F45")]
for k,idx,hook,bg,fg in J:
    R=f"{OUT}/{k}_reel"; os.makedirs(f"{OUT}/{k}",exist_ok=True)
    fr=make_reel(f"{OUT}/{k}/reel.mp4",[f"{R}/slide_{i}.png" for i in idx],hook,bg,fg,[2.2]+[3]*(len(idx)-2)+[2.6])
    Image.open(fr[0]).convert("RGB").save(f"{OUT}/{k}/reel_cover.jpg",quality=90)
