# Re-render a post's slides for a Reel: same template, but no "Swipe before you buy" pill and no slide dots.
# Usage: python3 reel_slides.py <template.py> <out_dir_name>   (needs BABY_DIR and the cut/ files, like the template itself)
import sys, runpy, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slide_lib, extras
slide_lib.foot = lambda i, n, fg: f'<div class="foot"><div class="brand">BabySorted</div><div style="font-weight:800;font-size:30px">babysorted.com</div></div>'
_hc = extras.hero_cover
def hero_cover_nopill(*a, **k):
    html = _hc(*a, **k); pill = k.get("pill", "Swipe before you buy")
    start = html.find(pill)
    if start < 0: return html
    s = html.rfind("<div", 0, start); e = html.find("</div>", start) + 6
    return html[:s] + html[e:]
extras.hero_cover = hero_cover_nopill
_render = slide_lib.render
target = sys.argv[2]
def render_redirect(out, *a, **k):
    return _render(os.path.join(os.path.dirname(out), target), *a, **k)
slide_lib.render = render_redirect
extras.render = render_redirect
runpy.run_path(sys.argv[1], run_name="__main__")
