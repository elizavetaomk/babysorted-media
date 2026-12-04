# Pink "label check" layout (4 Dec 2026): pink bg, white product panel with a tilted navy approval stamp, navy "CHECK n OF 7" pill.
# Used for: #67 Car seat safety ratings explained. Labelled facts: gov.uk Child car seats: the rules (approved seats only; E in a circle
# and R129 / ECE R44 label; height-based vs weight-based Groups 0-3; height-based seats rear facing until over 15 months),
# RoSPA childcarseats.org.uk (i-Size includes a side impact test; Isofix seats will not fit in every car with Isofix points; check the
# vehicle list; UK seats not marked with an expiry date; replace a seat involved in a collision). "Approval is a pass or fail" slide: ours, no label.
from dec05_lib import *
CSS=css(PINK,NAVY,NAVY,"#fff")
CT=b("cloudt.png",900); DF=b("dualfix.png",900); KF=b("kidfix.png",900); CO=b("cosmo.png",700); SN=b("snug.png",700)
PH=72; GOV="Source: gov.uk"; ROS="Source: RoSPA, the UK accident prevention charity"
cover=hero_cover(baby(PH,1080,800,.42,.5,1.05),tags("Tips","Car Seats"),"Car seat safety ratings explained","What the labels and scores really tell you.",
  f'<img src="{CT}" style="height:330px;{SH}">',1,card=PINK,title_fs=74,pill="Swipe for the 7 checks")
s=[a_slide(1,7,pimg(CT,470),"Find the approval label","Only approved seats can be used in the UK. Look for a capital E in a circle and R129, or ECE R44 on older seats.","E",GOV),
 a_slide(2,7,pimg(KF,480),"R129 goes by height","R129 (i-Size) seats fit by your child’s height in cm. Older R44 seats go by weight, in Groups 0 to 3.","cm",GOV),
 a_slide(3,7,pimg(CO,440),"Side impact is tested","R129 approval includes a side-impact test. Older R44 approval didn’t ask for one.","R129",ROS),
 a_slide(4,7,pimg(DF,470),"Rear facing past 15 months","Height-based seats must stay rear facing until your child is over 15 months old.","15m+",GOV),
 a_slide(5,7,pimg(SN,430),"Not every seat fits every car","Even ISOFIX seats won’t fit every car with ISOFIX points. Check the seat maker’s car fit list before you buy.","FIT?",ROS),
 a_slide(6,7,word("Pass","is the legal minimum",210),"Ratings go beyond the label","Approval is a pass or fail. Some seats do better in independent crash tests, so read the results too. Then check the fit.","TEST"),
 a_slide(7,7,word("No date","on UK car seats",170),"No expiry date to check","UK car seats aren’t marked with an expiry date. Replace any seat that has been in a crash.","CRASH",ROS)]
last=hero_last(baby(PH,1080,760,.42,.5,1.05),"Label checked? Now compare","Compare car seat prices from UK shops in one place.","#fff")
pin=pin_hero(baby(PH,1000,660,.42,.5,1.05),pin_tags("Tips","Car Seats"),"Car seat labels: 6 checks",
 ["E in a circle plus R129","R129 by height, R44 by weight","R129 tests side impact","Rear facing past 15 months","Check the car fit list","Replace any seat after a crash"],
 CT,280,"#fff",NAVY,PINK,NAVY,"Sources: gov.uk; RoSPA, the UK accident prevention charity.","Compare car seat prices at babysorted.com",line=PINK,photo_h=660,title_fs=58)
render(ROOT+"/out/a",[cover]+s+[last],pin,CSS,NAVY)
