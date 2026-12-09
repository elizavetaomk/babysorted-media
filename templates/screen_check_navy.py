# Navy "screen check" layout (9 Dec 2026): navy bg, white monitor-screen panel with a deeper-pink frame, mint live dot + CHECK n OF 7, white text.
# Used for: #73 Baby monitors: what to check before you buy. Labelled facts: The Lullaby Trust "Baby monitors" (stay in the same room as
# your baby for the first six months; no research shows monitors help prevent SIDS; look for "medical device" / MD on the packaging, many
# reassurance monitors aren't; stop skin-contact monitors at six months or when the baby can roll, reach and grasp; keep the control unit
# out of reach; a monitor never replaces supervision). gov.uk "Regulations: consumer connectable product security" (from 29 April 2024:
# universal default and easily guessable passwords banned; makers must publish minimum security update periods). NCSC (gov.uk) "Smart
# devices: using them safely in your home" (three random words, turn on 2-step verification, automatic updates, avoid devices whose
# support period ends soon). Audio / video / Wi-Fi, battery, range, night vision: ordinary buying advice, no label.
from dec10_lib import *
CSS=css(NAVY,"#fff",MINT,NAVY)
LE=b("mon_leap.png",900); AU=b("mon_audio.png",900); WI=b("mon_wifi.png",800); VT=b("mon_vtech.png",900); CA=b("mon_cam.png",500)
PH=39; LUL="Source: The Lullaby Trust, the UK safer baby sleep charity"; GOV="Source: gov.uk"
cover=hero_cover(baby(PH,1080,800,.56,.36,1.55),tags("Buying guide","Baby Monitors",MINT,NAVY),"Baby monitors: what to check first","Audio, video or app? Start with your home.",
  f'<img src="{LE}" style="width:290px;object-fit:contain;{SH}">',1,card=NAVY,fg="#fff",pill_bg=MINT,pill_fg=NAVY,title_fs=72)
T=7
s=[a_slide(1,T,pimg(AU,380,760),"Start with your home","The Lullaby Trust advises keeping your baby in the same room as you for the first 6 months. You may only need a monitor for naps and evenings.",LUL),
 a_slide(2,T,pimg(LE,380,860),"Audio, video or Wi-Fi app?","Audio is the simplest. A video monitor with its own screen works without the internet. A Wi-Fi camera streams to your phone, so it needs your Wi-Fi and the maker’s app."),
 a_slide(3,T,pimg(WI,430,760),"Wi-Fi camera? Check the date","Since April 2024, UK law bans easy default passwords on smart devices. Makers must also say how long they’ll send security updates. Check that date before you buy.",GOV),
 a_slide(4,T,word("3 words","for a strong password",170),"Then lock it down","Use three random words as the password, turn on 2-step verification if the app has it, and switch on automatic updates.",GOV),
 a_slide(5,T,word("MD","look for it on the box",230),"Breathing monitors: know the limits","There’s no research showing they prevent SIDS. If you still want one, look for “medical device” on the box. Many aren’t.",LUL),
 a_slide(6,T,word("6 months","or rolling, reaching, grabbing",150),"Sock or sensor? Know when to stop","Stop skin-contact monitors at 6 months, or once your baby can roll, reach and grasp. Keep the control unit out of reach.",LUL),
 a_slide(7,T,pimg(VT,360,860),"Test the boring bits","Will the parent unit last the night? Does the signal reach the garden and the top floor? Is the night picture clear in the dark?")]
last=hero_last(baby(PH,1080,760,.56,.36,1.55),"Ready? Compare prices first","Compare baby monitor prices from UK shops in one place.",MINT,fg="#fff")
pin=pin_hero(baby(PH,1000,660,.56,.36,1.55),pin_tags("Buying guide","Baby Monitors").replace("background:#051F45;color:#fff",f"background:{MINT};color:#051F45"),"Baby monitor? 6 checks first",
 ["Start with your home","Audio, video or Wi-Fi app?","Wi-Fi: check the update date","Set your own strong password","Breathing monitor? Look for MD","Skin sensors: stop at 6 months"],
 CA,300,NAVY,"#fff",MINT,NAVY,"Sources: The Lullaby Trust, the UK safer baby sleep charity; gov.uk.","Compare baby monitor prices at babysorted.com",line="rgba(255,255,255,.25)",photo_h=660,title_fs=58)
render(ROOT+"/out/a",[cover]+s+[last],pin,CSS,"#fff")
