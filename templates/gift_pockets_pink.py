# Pink "bag pocket" layout reused as gift pockets for #26 (new topic, proposed 7 Dec) Baby gifts that really get used (Sat 12 Dec 2026, 09:00).
# Labelled facts: gov.uk "Accepting returns and giving refunds: online and distance sales" (customers can cancel within 14 days of
# receiving the item, then have another 14 days to return it; personalised or custom-made items only need a refund if faulty).
# Everything else is ordinary buying advice, no label.
from dec12_lib import *
CSS=css(PINK,NAVY,NAVY,"#fff")
MU=b("g_muff.png",700); PO=b("g_poncho.png",800); BK=b("g_book.png",900); BX=b("g_box.png",1000)
PH=13
cover=hero_cover(baby(PH,1080,800,.42,.42,1.0),tags("Buying guide","Baby Gifts",NAVY,"#fff",PINK),"Baby gifts that really get used","Six rules before you wrap it.",
  f'<img src="{PO}" style="height:290px;max-width:290px;object-fit:contain;{SH}">',1,card="#fff",title_fs=74)
s=[pocket(1,word("Ask first","before prams and car seats",150),"Ask before the big buys","Prams, car seats and cots are usually chosen after lots of research. Ask first, or offer to chip in.",tab="GIFT 1"),
 pocket(2,pimg(MU,470,560),"Shop for six months ahead","New babies get piles of newborn clothes. Next-stage gifts, like a footmuff for winter walks, get far more use.",tab="GIFT 2"),
 pocket(3,pimg(PO,440,560),"Bath time, every day","A hooded poncho or towel is used every single day, long after the newborn stage.",tab="GIFT 3"),
 pocket(4,pimg(BK,440,560),"Flaps and mirrors win","Lift-the-flap books with a mirror get read again and again. Pick sturdy board books for little hands.",tab="GIFT 4"),
 pocket(5,word("Name on it?","no change-of-mind returns",130),"Personalised? Check twice","Personalised or custom-made items bought online only have to be refunded if they’re faulty. Check names and spelling.",GOV,tab="GIFT 5"),
 pocket(6,pimg(BX,380,760),"Add a gift receipt","Bought online? You usually have 14 days from delivery to cancel, then 14 more to send it back. A gift receipt lets parents swap.",GOV,tab="GIFT 6")]
last=hero_last(baby(PH,1080,760,.42,.42,1.0),"Gift list sorted? Compare prices","Compare baby gift prices from UK shops in one place.","#fff")
pin=pin_hero(baby(PH,1000,660,.42,.4,1.0),pin_tags("Buying guide","Baby Gifts"),"Baby gifts that get used",
 ["Ask before the big buys","Shop for six months ahead","A poncho gets daily use","Flap books with a mirror","Personalised: check twice","Add a gift receipt"],
 MU,330,"#fff",NAVY,PINK,NAVY,"Source for returns: gov.uk.","Compare baby gift prices at babysorted.com",line=PINK,photo_h=660,title_fs=60)
render(ROOT+"/out/b",[cover]+s+[last],pin,CSS,NAVY,css("#fff",NAVY,NAVY,"#fff"))
