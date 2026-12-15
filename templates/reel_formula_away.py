# Reel (Wed 16 Dec 2026, 17:00) from #88 Formula feeds away from home (posted 15 Dec 09:00). Facts as in feed_dial_pink.py (NHS).
from reel_from_slides import *
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/out/b_reel"; O=os.path.dirname(R)+"/b"
make_reel(O+"/reel.mp4",[f"{R}/slide_{i}.png" for i in [1,2,3,5,6,7,8,9]],"A formula feed made at home lasts 2 hours without an ice pack.","#F1D3DF","#051F45",[2.2,3,3,3,3,3,3,2.6])
