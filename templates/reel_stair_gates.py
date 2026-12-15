# Pilot Reel (15 Dec 2026) from #87 Pressure-fit or screw-fit stair gate? (posted 14 Dec). Facts as in gate_steps_navy.py.
from reel_from_slides import *
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/out/a_reel"
O=os.path.dirname(R)+"/a"
idx=[1,2,3,4,5,7,8,10]
make_reel(O+"/reel.mp4",[f"{R}/slide_{i}.png" for i in idx],"Top of the stairs? A pressure-fit gate is the wrong one.","#051F45","#FFFFFF",[2.2,3,3,3,3,3,3,2.6])
