# Lunchtime pins for Tue 22 and Wed 23 Dec 2026 (13:00), photo-led (pin_hero, control group of the Pinterest test).
# L1 Tue 22 Dec: Christmas drives, the coat rule (topic of #47 Winter car seat safety). Facts and sources as in coat_rule_mint.py:
#   NHS (MKUH car seat leaflet: coats and snowsuits off before the harness; 1-2 fingers; pinch test; blanket over the harness, never under);
#   The Lullaby Trust (hats off in a warm car; check chest or back of the neck). Photo 27. Product: Silver Cross Glide Plus 360 (no price shown).
# L2 Wed 23 Dec: reading to your baby (topic of Parenting Tips #70). Facts and sources as in story_pages_navy.py: NHS "Baby and toddler
#   play ideas" and Best Start in Life "First sounds" (never too early; face to face; fabric books 0-6 months; name what they look at;
#   repeat songs and rhymes; free Bookstart Baby pack in the first year, usually from the health visitor; libraries). Photo 46.
#   Product: Baby's First Stories 3-6 months (no price shown).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dec21_lib import *
SEAT=b("l1_seat.png",800); BOOK=b("l2_book.jpg",700)
l1=pin_hero(baby(27,1000,680,.5,.3,1.0),pin_tags("Tips","Car Seats"),"Christmas drives: 6 coat checks",
  ["Coats off before the straps","1 or 2 fingers under the harness","Pinch test at the shoulder","Blanket on top, never under","Hats off in a warm car","Sweaty neck? Take a layer off"],
  SEAT,200,"#fff",NAVY,PINK,NAVY,"Sources: NHS; The Lullaby Trust, the UK safer baby sleep charity.","Compare car seat prices at babysorted.com",line=PINK,photo_h=680,title_fs=58)
shot_pin(ROOT+"/out/l1",css("#fff",NAVY,NAVY,"#fff"),l1)
l2=pin_hero(baby(46,1000,680,.6,.4,1.0),pin_tags("Parenting Tips","Play &amp; Development"),"Reading to your baby: 6 NHS tips",
  ["It’s never too early","Face to face, talk it through","0–6 months: books to touch","Name what they look at","Same rhymes, again and again","Free Bookstart Baby pack"],
  BOOK,230,PINK,NAVY,NAVY,"#fff","Source: NHS.","Compare baby book prices at babysorted.com",line="#fff",photo_h=680,title_fs=58)
shot_pin(ROOT+"/out/l2",css(PINK,NAVY,NAVY,"#fff"),l2)
