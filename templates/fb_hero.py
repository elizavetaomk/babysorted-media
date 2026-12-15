# Facebook 4:5 hero image (owner's request, 15 Dec 2026): Facebook shows carousels as a cramped grid, so main posts go to Facebook
# as ONE 1080x1350 image: big baby photo on top (same child as the post), a short title and all the key points, product small beside
# the list, compare-prices line at the bottom. No "swipe" pill, no slide dots. Built on pin_hero (extras.py).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from extras import *
import dec10_lib as L10
from playwright.sync_api import sync_playwright
def fb_hero(photo,tags,title,items,prod,prod_h,bg,fg,num_bg,num_fg,source,cta,line=None,photo_h=630,title_fs=60):
    return pin_hero(photo,tags,title,items,prod,prod_h,bg,fg,num_bg,num_fg,source,cta,line=line,photo_h=photo_h,title_fs=title_fs).replace('width:1000px','width:1080px',1)
def shot_fb(out,CSS,body):
    os.makedirs(out,exist_ok=True)
    with sync_playwright() as p:
        br=p.chromium.launch(); pg=br.new_page(viewport=dict(width=1080,height=1350),device_scale_factor=1)
        pg.set_content(f"<html><head><style>{CSS}</style></head><body>{body}</body></html>"); pg.wait_for_timeout(350)
        pg.screenshot(path=f"{out}/fb.png"); br.close()
