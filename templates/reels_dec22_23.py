# Trial Reels for Tue 22 - Wed 23 Dec 2026 (13:00 and 17:00), oldest post without a Reel first:
# Tue 13:00 #95 Potty training (20 Dec 20:00), Tue 17:00 #96 Baby walkers (21 Dec 09:00),
# Wed 13:00 Hospital bag (21 Dec 20:00), Wed 17:00 Christmas with a new baby (22 Dec 09:00). Price slides skipped.
# Facts and sources as in each post's template. Render slides first:
# python3 reel_slides.py potty_ripple_navy.py re_reel / walker_trail_pink.py rf_reel / hospital_bag_navy.py ra_reel / advent_doors_pink.py rb_reel
from reel_from_slides import *
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/out"
J=[("re",[1,2,3,4,5,7,8,10],"Almost all children can be potty trained between 18 months and 2½.","#051F45","#FFFFFF"),
   ("rf",[1,2,3,4,5,6,8,10],"Baby walkers don’t teach babies to walk, say NHS physios.","#F1D3DF","#051F45"),
   ("ra",[1,2,3,4,6,7,8,10],"The NHS hospital bag list, plus the car seat for the drive home.","#051F45","#FFFFFF"),
   ("rb",[1,2,3,5,6,7,9,10],"Anyone with a cold sore shouldn’t kiss a newborn, says the NHS.","#F1D3DF","#051F45")]
for k,idx,hook,bg,fg in J:
    R=f"{OUT}/{k}_reel"; os.makedirs(f"{OUT}/{k}",exist_ok=True)
    fr=make_reel(f"{OUT}/{k}/reel.mp4",[f"{R}/slide_{i}.png" for i in idx],hook,bg,fg,[2.2]+[3]*(len(idx)-2)+[2.6])
    Image.open(fr[0]).convert("RGB").save(f"{OUT}/{k}/reel_cover.jpg",quality=90)
