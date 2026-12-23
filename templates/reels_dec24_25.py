# Trial Reels for Thu 24 - Fri 25 Dec 2026 (13:00 and 17:00), oldest post without a Reel first:
# Thu 13:00 Swaddling (22 Dec 20:00), Thu 17:00 Pushchair shop tests (23 Dec 09:00),
# Fri 13:00 Second-hand cot (23 Dec 20:00), Fri 17:00 New toys at Christmas (24 Dec 09:00). Price slides skipped.
# Facts and sources as in each post's template. Render slides first:
# python3 reel_slides.py swaddle_rules_white.py rc_reel / shop_test_mint.py rd_reel / cot_tags_pink.py re_reel / toy_gifts_navy.py rf_reel
from reel_from_slides import *
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/out"
J=[("rc",[1,2,3,4,5,6,7,10],"Rolling, not age, is the sign to stop swaddling arms-in, says The Lullaby Trust.","#FFFFFF","#051F45"),
   ("rd",[1,2,3,5,6,7,8,10],"Don’t let staff fold the pushchair. Do it yourself, one-handed.","#DDF5E3","#051F45"),
   ("re",[1,2,3,4,5,6,7,10],"The Lullaby Trust generally advises a new mattress for each baby.","#F1D3DF","#051F45"),
   ("rf",[1,2,3,4,5,7,8,10],"Swallowed a button battery? Go straight to A&E, even with no symptoms.","#051F45","#FFFFFF")]
for k,idx,hook,bg,fg in J:
    R=f"{OUT}/{k}_reel"; os.makedirs(f"{OUT}/{k}",exist_ok=True)
    fr=make_reel(f"{OUT}/{k}/reel.mp4",[f"{R}/slide_{i}.png" for i in idx],hook,bg,fg,[2.2]+[3]*(len(idx)-2)+[2.6])
    Image.open(fr[0]).convert("RGB").save(f"{OUT}/{k}/reel_cover.jpg",quality=90)
