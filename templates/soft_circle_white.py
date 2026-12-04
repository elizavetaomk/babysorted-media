# White "soft circle" layout (4 Dec 2026): white bg, big pink circle behind the product, deeper-pink "RULE n" pill, navy text.
# Used for: Parenting Tips #79 Dummies: when and how. Labelled facts: The Lullaby Trust "Dummies" (some research suggests a dummy during
# sleep can lower the risk of SIDS; offer it for every sleep, day or night; wait until breastfeeding is well established, usually around
# 4 weeks; don't force it; no need to put it back if it falls out during sleep; don't use a neck cord or dummy attachments; use an
# orthodontic dummy; gently stop between 6 and 12 months), NHS "Looking after your baby's teeth" (don't dip a dummy in anything sweet,
# such as sugar or jam), NHS "Help your baby learn to talk" (from 6 to 12 months only offer a dummy for sleep; hard to learn to talk with
# a dummy in; aim to stop completely by 12 months). No medical advice: worries go to the health visitor or GP.
from dec05_lib import *
CSS=css("#fff",NAVY,ROSE,NAVY)
BS=b("bibs_sage.png",700); BV=b("bibs_van.png",700); FR=b("frigg.png",800); BA=b("bibs_anat.png",800); BB=b("bibs_blush.png",700)
PH=11; LUL="Source: The Lullaby Trust, the UK safer baby sleep charity"; NHS="Source: NHS"
cover=hero_cover(baby(PH,1080,800,.5,.33,1.0),tags("Parenting Tips","Nursing &amp; Feeding",ROSE,NAVY,PINK),"Dummies: when and how","Clear answers, no judging.",
  f'<img src="{FR}" style="height:200px;max-width:290px;object-fit:contain;{SH}">',1,card="#fff",title_fs=78,pill="Swipe for the 7 rules")
s=[d_slide(1,pimg(BS,330),"If you use one, every sleep","Some research suggests a dummy at sleep time may lower the risk of SIDS. If you use one, offer it for every sleep, day and night.",LUL),
 d_slide(2,pimg(BV,330),"Breastfeeding? Wait a little","Wait until breastfeeding is well established, usually when your baby is around 4 weeks old.",LUL),
 d_slide(3,pimg(BA,300),"Never force it","Don’t force your baby to take a dummy. If it falls out during sleep, there’s no need to put it back in.",LUL),
 d_slide(4,word("Nothing<br>sweet","not sugar, not jam",110),"No dipping","Never dip a dummy in anything sweet, such as sugar or jam. Keep it plain.",NHS),
 d_slide(5,word("No cords","at sleep time",160),"Skip cords and attachments","Don’t use a neck cord or dummy attachments. They can be dangerous.",LUL),
 d_slide(6,pimg(BB,340),"Out to talk","It’s hard to learn to talk with a dummy in. From 6 months, offer it only for sleep.",NHS),
 d_slide(7,word("6 to 12","months",210),"Time to stop","Gently stop between 6 and 12 months. Worried about it? Ask your health visitor.","Sources: The Lullaby Trust, the UK safer baby sleep charity; NHS")]
last=hero_last(baby(PH,1080,760,.5,.33,1.0),"Ready? Compare prices first","Compare dummy prices from UK shops in one place.",PINK)
pin=pin_hero(baby(PH,1000,660,.5,.3,1.0),pin_tags("Parenting Tips","Nursing &amp; Feeding").replace("background:#fff;color:#051F45",f"background:{PINK};color:#051F45"),"Dummies: 6 clear rules",
 ["Every sleep, day and night","Breastfeeding? Let it settle first","Never force it","Nothing sweet on it","No neck cords or attachments","Stop between 6 and 12 months"],
 FR,170,"#fff",NAVY,ROSE,NAVY,"Sources: The Lullaby Trust, the UK safer baby sleep charity; NHS.","Compare dummy prices at babysorted.com",line=PINK,photo_h=660,title_fs=58)
render(ROOT+"/out/d",[cover]+s+[last],pin,CSS,NAVY)
