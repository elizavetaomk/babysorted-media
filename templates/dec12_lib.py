# Shared helpers for the 11-14 Dec 2026 batch. Reuses inner-slide layouts from dec05_lib (shape card, soft circle, two routes)
# and dec10_lib (screen check, arch, bag pocket). Baby photos come from BABY_DIR (private library), never from this repo.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
import dec05_lib as L5, dec10_lib as L10
from extras import *
DATE="11 Dec 2026"
pimg=L10.pimg; word=L10.word; src_line=L10.src_line; tags=L10.tags; shot_pin=L10.shot_pin
RS="Source: RoSPA, the UK accident prevention charity"
LT="Source: The Lullaby Trust, the UK safer baby sleep charity"
NHS="Source: NHS"; GOV="Source: gov.uk"
def two(a,b,h=360,mw=420): return f'{pimg(a,h,mw)}{pimg(b,h,mw)}'

# Navy "shape card" (dec05 C): pink product panel left, deeper-pink number panel right
def shape(num,lab,vis,title,body,src="",price=""):
    fs=170 if len(num)<=2 else (120 if len(num)==3 else 96)
    return L5.c_slide(num,lab,vis,title,body,src,price).replace('font-size:170px',f'font-size:{fs}px',1)
# White "soft circle" (dec05 D)
circle=L5.d_slide
# Deeper-pink "two routes" (dec05 F) with our own chips
def routes(k,vis,title,body,src="",chips=("Taxi","Plane","Hire car")):
    old=L5.ROUTES[:]; L5.ROUTES[:]=list(chips)
    try: return L5.f_slide(k,vis,title,body,src)
    finally: L5.ROUTES[:]=old
# Navy "screen check" (dec10 A)
screen=L10.a_slide
# Mint "arch" (dec10 B) with a white arch instead of pink, so pink products don't vanish
def arch(n,vis,title,body,src="",small="",kick=""):
    return L10.b_slide(n,vis,title,body,src,small,kick).replace(f"background:{PINK};border-radius:390px","background:#fff;border-radius:390px",1)
# Pink "bag pocket" (dec10 C), here as a gift pocket
pocket=L10.c_slide
