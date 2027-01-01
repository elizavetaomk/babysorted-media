"""BabySorted article covers — 8 templates (01, 04, 07-12) from the Editorial Design Brief v1.0.
Master 1600x900. Each template = function(fields) -> HTML body. Text auto-shrinks to fit its box.
Usage: python3 -I covers/covers.py <out_dir> <specs.json> [--webp]   (needs covers/poses, covers/products, covers/fonts)
See covers/README.md for the templates, fields and rules.
"""
import base64, json, os, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1600, 900
SX, SY = 96, 54  # ~6% safe zone

# ---- colour tokens (brief section 02) ----
NAVY = "#051F45"; GREY = "#5F6B7A"; LGREY = "#E5E7EB"; PINK = "#F9D1D9"
BABY_BLUE = "#C5E5FF"; BLUE_BUBBLE = "#A3D5FF"; PERIWINKLE = "#B9C5FF"
PINK_MARSH = "#FFC5E5"; BERRY = "#F6A6D5"; LILAC = "#E6D5FF"
LAVENDER = "#D0B8FF"; CREAM = "#FFFCF6"; MILK = "#FFFFFF"
TOKENS = dict(navy=NAVY, grey=GREY, light_grey=LGREY, pink=PINK, baby_blue=BABY_BLUE, blue_bubble=BLUE_BUBBLE,
              periwinkle=PERIWINKLE, pink_marshmallow=PINK_MARSH, berry_candy=BERRY, lilac_cloud=LILAC,
              lavender_candy=LAVENDER, fresh_cream=CREAM, pure_milk=MILK)
def c(v): return TOKENS.get(v, v)
def br(t): return t.replace("\n", "<br>")

# ---- mascot poses (original PNGs, cut from the approved sheet; never redrawn) ----
POSES = {p.split("_", 1)[1][:-4]: p for p in sorted(os.listdir(f"{HERE}/poses"))}
def pose(name, clean=False):
    """clean=True trims the soft light glow around the fur edge (needed on dark backgrounds). Edge only, the character is unchanged."""
    if not clean:
        return "data:image/png;base64," + base64.b64encode(open(f"{HERE}/poses/{POSES[name]}", "rb").read()).decode()
    import io
    from PIL import Image
    im = Image.open(f"{HERE}/poses/{POSES[name]}").convert("RGBA")
    a = im.getchannel("A").point(lambda v: 0 if v < 90 else min(255, int((v - 90) * 255 / 150)))
    im.putalpha(a); buf = io.BytesIO(); im.save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()

def mbox(name, x, y, w, h, pos="center bottom", clean=False):
    """Mascot placed in a fixed box; any pose scales proportionally to fit (no distortion)."""
    return (f'<img class="m" src="{pose(name, clean)}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;'
            f'object-fit:contain;object-position:{pos}">')

def photo(name):
    """Real catalog product photo, background removed (products/<name>.png)."""
    return "data:image/png;base64," + base64.b64encode(open(f"{HERE}/products/{name}.png", "rb").read()).decode()

PSH = "filter:drop-shadow(0 14px 18px rgba(5,31,69,.14))"  # light, not heavy
def pbox(name, x, y, w, h, pos="center bottom"):
    return (f'<img class="m" src="{photo(name)}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;'
            f'object-fit:contain;object-position:{pos};{PSH}">')

def font_face():
    out = ""
    for w in (500, 600, 700):
        b = base64.b64encode(open(f"{HERE}/fonts/fredoka-latin-{w}-normal.woff2", "rb").read()).decode()
        out += f"@font-face{{font-family:Fredoka;font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2')}}"
    return out
FONTS = font_face()

CSS = f"""{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;position:relative;overflow:hidden;font-family:Fredoka;color:{NAVY}}}
.abs{{position:absolute}}
.h{{font-weight:700;line-height:.98;letter-spacing:-.01em}}
.s{{font-weight:600;line-height:1.1}}
.cap{{font-weight:500}}
.fit{{overflow:visible}}
.fit-box{{text-wrap:wrap}}
.logo{{position:absolute;font-family:Arial,'Liberation Sans',sans-serif;font-weight:700;font-size:30px;color:{NAVY};letter-spacing:-.01em}}
.m{{position:absolute;display:block}}
.box{{position:absolute;display:flex}}
"""

SHOW_LOGO = False
def logo(x=SX, y=None, bottom=SY):
    if not SHOW_LOGO: return ""
    pos = f"left:{x}px;" + (f"top:{y}px;" if y is not None else f"bottom:{bottom}px;")
    return f'<div class="logo" style="{pos}">BabySorted</div>'

def star(x, y, s, col, rot=0):
    return (f'<svg class="abs" style="left:{x}px;top:{y}px;transform:rotate({rot}deg)" width="{s}" height="{s}" viewBox="0 0 20 20">'
            f'<path d="M10 0C10.8 6 14 9.2 20 10C14 10.8 10.8 14 10 20C9.2 14 6 10.8 0 10C6 9.2 9.2 6 10 0Z" fill="{col}"/></svg>')

# ----------------------------------------------------------------------------------------------
# 01 Big Little Type — no mascot. Two lines, scale contrast, opposite small tilts, soft underline.
def t01(f):
    bg = c(f.get("bg", "lilac_cloud")); acc = c(f.get("accent", "berry_candy"))
    sub = f.get("sub")
    return f'''<body style="background:{bg}">
<div class="box" style="left:{SX}px;right:{SX}px;top:150px;height:620px;flex-direction:column;align-items:center;justify-content:center">
  <div class="h fit" data-max="128" style="font-size:128px;transform:rotate(-3deg);white-space:nowrap;max-width:1300px">{f["small"]}</div>
  <div style="position:relative;margin-top:18px;transform:rotate(2deg)">
    <div class="h fit" data-max="200" style="font-size:200px;white-space:nowrap;max-width:1380px;text-transform:uppercase;position:relative;z-index:1">{f["big"]}</div>
    <svg class="abs" style="left:8%;width:84%;bottom:-34px;height:48px;z-index:0" viewBox="0 0 400 40" preserveAspectRatio="none">
      <path d="M6 10 Q200 52 394 10" stroke="{acc}" stroke-width="13" fill="none" stroke-linecap="round"/></svg>
  </div>
  {f'<div class="s fit" data-max="50" style="font-size:50px;margin-top:64px;color:{NAVY};opacity:.8;white-space:nowrap;max-width:1200px">{sub}</div>' if sub else ''}
</div>{logo()}</body>'''

# 04 The Big Comparison — no mascot. Two equal halves, big words, central vs, soft colour border. Optional product photo per half.
def t04(f):
    l = c(f.get("left_bg", "baby_blue")); r = c(f.get("right_bg", "pink"))
    ph = f.get("left_photo") and f.get("right_photo")
    def half(side, word, note, pic):
        x = "left:0" if side == "l" else "right:0"
        pad = f"padding:0 150px 0 {SX}px;" if side == "l" else f"padding:0 {SX}px 0 150px;"
        wmax = 120 if ph else 190
        img = (f'<img src="{photo(pic)}" style="height:520px;max-width:520px;object-fit:contain;margin-bottom:22px;{PSH}">' if ph else "")
        return f'''<div class="box" style="{x};top:0;width:800px;height:{H}px;flex-direction:column;align-items:center;justify-content:{'flex-end' if ph else 'center'};{pad}{'padding-bottom:'+str(SY+10)+'px;' if ph else ''}">
  {img}
  <div class="h fit" data-group="w" data-max="{wmax}" style="font-size:{wmax}px;white-space:nowrap;max-width:560px;text-align:center">{word}</div>
  {f'<div class="s fit" data-group="n" data-max="50" style="font-size:50px;margin-top:{14 if ph else 26}px;opacity:.75;white-space:nowrap;max-width:560px">{note}</div>' if note else ''}
</div>'''
    vs_top = H/2 - 78 if not ph else 330
    return f'''<body style="background:linear-gradient(90deg,{l} 0%,{l} 40%,{r} 60%,{r} 100%)">
{half("l", f["left"], f.get("left_note"), f.get("left_photo"))}{half("r", f["right"], f.get("right_note"), f.get("right_photo"))}
{f'<div class="box" style="left:0;right:0;top:{SY+20}px;justify-content:center"><div class="s" style="font-size:60px;opacity:.7">{f["kicker"]}</div></div>' if f.get("kicker") and not ph else ''}
<div class="box" style="left:{W/2-78}px;top:{vs_top}px;width:156px;height:156px;border-radius:50%;background:{MILK};align-items:center;justify-content:center">
  <div class="h" style="font-size:70px;margin-top:-6px">vs</div></div>
</body>'''

# 07 Peekaboo — peeking pose behind a big line; text overlaps the lower part of the mascot.
def t07(f):
    bg = c(f.get("bg", "pink"))
    sub = f.get("sub")
    return f'''<body style="background:{bg}">
{mbox(f.get('pose','peekaboo'), W/2-300, SY-4, 600, 470)}
<div class="box" style="left:{SX}px;right:{SX}px;top:448px;flex-direction:column;align-items:center">
  <div class="h fit" data-max="190" style="font-size:190px;white-space:nowrap;max-width:1408px;text-transform:uppercase;position:relative;z-index:2">{f["title"]}</div>
  {f'<div class="s fit" data-max="54" style="font-size:54px;margin-top:22px;opacity:.8;white-space:nowrap;max-width:1200px">{sub}</div>' if sub else ''}
</div>{logo()}</body>'''

# 08 Little Questions — big rounded speech cloud left, mascot bottom right. The question leads.
def t08(f):
    bg = c(f.get("bg", "lilac_cloud")); cloud = c(f.get("cloud", "pure_milk"))
    label = f.get("label")
    return f'''<body style="background:{bg}">
<div class="box" style="left:{SX}px;top:{SY+30}px;width:1040px;height:560px;background:{cloud};border-radius:150px;flex-direction:column;justify-content:center;padding:60px 90px">
  {f'<div class="s" style="font-size:64px;opacity:.7;margin-bottom:14px">{label}</div>' if label else ''}
  <div class="h fit-box" data-max="150" style="font-size:150px;line-height:1.02;max-height:420px">{br(f["question"])}</div>
</div>
<svg class="abs" style="left:1040px;top:470px" width="170" height="150" viewBox="0 0 170 150"><path d="M0 10 Q60 30 160 140 Q90 120 0 120 Z" fill="{cloud}"/></svg>
{mbox(f.get('pose','question'), 1170, H-SY+20-540, 390, 540, "right bottom")}
{logo()}</body>'''

# 09 Mascot's Picks — one tight group: very big number, recommending pose, caption pill tying them together. Mascot only (photo variant dropped).
def t09(f):
    bg = c(f.get("bg", "pink_marshmallow")); pill = c(f.get("pill", "pure_milk"))
    n = f["number"]; fs = 660 if len(n) < 2 else 560
    right = f'<img src="{pose(f.get("pose","wow_wink"))}" style="height:640px;margin-left:-40px;margin-bottom:-20px;position:relative;z-index:2">'
    return f'''<body style="background:{bg}">
<div class="box" style="left:0;right:0;top:{SY-30}px;height:700px;align-items:flex-end;justify-content:center">
  <div class="h" style="font-size:{fs}px;line-height:.82;letter-spacing:-.04em;position:relative;z-index:1">{n}</div>
  {right}
</div>
<div class="box" style="left:0;right:0;bottom:{SY+10}px;justify-content:center">
  <div style="background:{pill};border-radius:80px;padding:26px 66px;position:relative;z-index:3">
    <div class="h fit" data-max="104" style="font-size:104px;white-space:nowrap;max-width:1200px;line-height:1">{f["caption"]}</div></div></div>
</body>'''

# 10 The Character Portrait — big mascot portrait left on a soft round backing, title right.
def t10(f):
    bg = c(f.get("bg", "baby_blue")); disc = c(f.get("disc", "fresh_cream"))
    sub = f.get("sub")
    return f'''<body style="background:{bg}">
<div class="abs" style="left:70px;top:{H/2-330}px;width:660px;height:660px;border-radius:50%;background:{disc}"></div>
{mbox(f.get('pose','sleeping'), 100, H/2-310, 600, 640, "center center")}
<div class="box" style="left:800px;right:{SX}px;top:{SY}px;bottom:{SY+60}px;flex-direction:column;justify-content:center">
  {f'<div class="s" style="font-size:64px;opacity:.7;margin-bottom:10px">{f["kicker"]}</div>' if f.get("kicker") else ''}
  <div class="s fit" data-max="100" style="font-size:100px;white-space:nowrap;max-width:704px">{f["small"]}</div>
  <div class="h fit" data-max="{f.get('big_max', 170)}" style="font-size:170px;white-space:nowrap;max-width:704px">{f["big"]}</div>
  {f'<div class="cap fit" data-max="46" style="font-size:46px;margin-top:28px;opacity:.75;white-space:nowrap;max-width:704px">{sub}</div>' if sub else ''}
</div>{logo(x=800)}</body>'''

# 11 Help Me Choose — two equal colour fields, mascot between them at the bottom.
def t11(f):
    bg = c(f.get("bg", "fresh_cream")); l = c(f.get("left_bg", "baby_blue")); r = c(f.get("right_bg", "pink"))
    q = f.get("question")
    kt = 70 if f.get("kicker") else 0
    def field(x, col, word, note):
        return f'''<div class="box" style="left:{x}px;top:{SY+30+kt}px;width:640px;height:{470-kt//2}px;background:{col};border-radius:110px;flex-direction:column;align-items:center;justify-content:center;padding-bottom:30px">
  <div class="h fit" data-group="w" data-max="140" style="font-size:140px;white-space:nowrap;max-width:540px">{word}</div>
  {f'<div class="s fit" data-group="n" data-max="46" style="font-size:46px;margin-top:18px;opacity:.75;white-space:nowrap;max-width:520px">{note}</div>' if note else ''}</div>'''
    return f'''<body style="background:{bg}">
{field(SX+10, l, f["left"], f.get("left_note"))}{field(W-SX-10-640, r, f["right"], f.get("right_note"))}
<div class="h abs" style="left:0;right:0;top:{SY+215+kt}px;text-align:center;font-size:56px">vs</div>
{f'<div class="box" style="left:0;right:0;top:{SY-6}px;justify-content:center"><div class="s" style="font-size:60px;opacity:.7">{f["kicker"]}</div></div>' if f.get("kicker") else ''}
{mbox(f.get('pose','magnifier'), W/2-230, H-SY+14-420, 460, 420)}
{f'<div class="s fit abs" data-max="60" style="right:{SX}px;bottom:{SY}px;font-size:60px;white-space:nowrap;max-width:440px;text-align:right">{q}</div>' if q else ''}
{logo()}</body>'''

# 12 Little Wonders — central soft cloud, title on top, WOW pose below, a few small stars.
def t12(f):
    bg = c(f.get("bg", "lavender_candy")); cloud = c(f.get("cloud", "fresh_cream")); st = c(f.get("stars", "pure_milk"))
    return f'''<body style="background:{bg}">
<div class="abs" style="left:230px;right:230px;top:{SY}px;bottom:{SY}px;background:{cloud};border-radius:300px"></div>
{star(150,140,40,st)}{star(1380,210,30,st,15)}{star(1420,640,44,st)}{star(170,690,26,st,10)}
<div class="box" style="left:330px;right:330px;top:{SY+34}px;height:330px;flex-direction:column;align-items:center;justify-content:center">
  {f'<div class="s" style="font-size:60px;opacity:.7;margin-bottom:8px">{f["kicker"]}</div>' if f.get("kicker") else ''}
  <div class="h fit-box" data-max="{120 if f.get('kicker') else 140}" style="font-size:140px;text-align:center;max-height:{250 if f.get('kicker') else 290}px;line-height:1.02">{br(f["title"])}</div></div>
{mbox(f.get('pose','wow_surprise'), W/2-320, H-SY-6-440, 640, 440)}
{logo()}</body>'''


# 13 Three Little Steps — title on top, three rising steps that each carry a real step word, mascot beside them. How-to guides.
def t13(f):
    bg = c(f.get("bg", "baby_blue")); cols = [c(x) for x in f.get("colors", ["pure_milk", "periwinkle", "lavender_candy"])]
    hs = [330, 450, 570]; w = 300; gap = 20
    steps = "".join(f'''<div class="box" style="left:{SX + i*(w+gap)}px;bottom:0;width:{w}px;height:{h}px;background:{col};border-radius:60px 60px 0 0;flex-direction:column;align-items:center;padding-top:34px">
  <div class="h" style="font-size:120px;line-height:1">{i+1}</div>
  <div class="s fit" data-group="st" data-max="72" style="font-size:72px;margin-top:8px;white-space:nowrap;max-width:270px">{word}</div></div>'''
                    for i, (h, col, word) in enumerate(zip(hs, cols, f["steps"])))
    sub = f.get("sub")
    return f'''<body style="background:{bg}">
<div class="box" style="left:{SX}px;right:{SX}px;top:{SY}px;flex-direction:column">
  {f'<div class="s" style="font-size:60px;opacity:.7;margin-bottom:4px">{f["kicker"]}</div>' if f.get("kicker") else ''}
  <div class="h fit" data-max="130" style="font-size:130px;white-space:nowrap;max-width:1408px">{f["title"]}</div>
  {f'<div class="s fit" data-max="52" style="font-size:52px;margin-top:12px;opacity:.75;white-space:nowrap;max-width:1000px">{sub}</div>' if sub else ''}
</div>{steps}
{mbox(f.get('pose','sit_front'), SX + 3*(w+gap) + 10, H-SY-500+30, W - SX - 3*(w+gap) - 10 - SX + 40, 500)}</body>'''

# 14 Under £X — budget guides. Category line + price on a soft block. With a photo: product on a soft disc, mascot at the disc edge.
def t14(f):
    bg = c(f.get("bg", "pink_marshmallow")); blk = c(f.get("block", "pure_milk"))
    ph = f.get("photo")
    text = f'''<div class="h fit" data-max="{120 if ph else 130}" style="font-size:130px;white-space:nowrap;max-width:{640 if ph else 880}px">{f["what"]}</div>
  <div class="box" style="position:relative;margin-top:26px;background:{blk};border-radius:80px;padding:14px 54px 24px;align-items:baseline;gap:24px;transform:rotate(-2deg)">
    <div class="s" style="font-size:{76 if ph else 90}px">{f.get("word","under")}</div>
    <div class="h fit" data-max="{150 if ph else 180}" style="font-size:180px;line-height:1;white-space:nowrap;max-width:{460 if ph else 560}px;letter-spacing:-.03em">{f["price"]}</div>
  </div>'''
    if ph:
        disc = c(f.get("disc", "pure_milk" if f.get("block", "pure_milk") != "pure_milk" else "fresh_cream"))
        return f'''<body style="background:{bg}">
<div class="abs" style="left:800px;top:{H/2-370}px;width:740px;height:740px;border-radius:50%;background:{blk}"></div>
{pbox(ph, 880, H/2-320, 600, 620, "center center")}
{mbox(f.get('pose','shopping'), 560, H-SY-430+20, 440, 430, "center bottom")}
<div class="box" style="left:{SX}px;width:700px;top:{SY+60}px;height:420px;flex-direction:column;justify-content:center;align-items:flex-start">
  {text}</div></body>'''
    return f'''<body style="background:{bg}">
<div class="box" style="left:{SX}px;width:900px;top:{SY}px;bottom:{SY}px;flex-direction:column;justify-content:center;align-items:flex-start">
  {text}</div>
{mbox(f.get('pose','shopping'), 960, H-SY-740+20, 620, 740, "center bottom")}</body>'''

# 15 Age Line — no mascot. Title on top, a soft line with 3–4 big age stops. "When to" guides.
def t15(f):
    bg = c(f.get("bg", "lilac_cloud")); acc = c(f.get("accent", "lavender_candy")); dot = c(f.get("dot", "pure_milk"))
    stops = f["stops"]; n = len(stops); span = W - 2*SX - 200; xs = [SX + 100 + span*i/(n-1) for i in range(n)]
    items = "".join(f'''<div class="abs" style="left:{x-60}px;top:470px;width:120px;height:120px;border-radius:50%;background:{dot};border:14px solid {acc}"></div>
<div class="box" style="left:{x-200}px;width:400px;top:610px;flex-direction:column;align-items:center">
  <div class="h" style="font-size:130px;line-height:1">{a}</div><div class="cap" style="font-size:46px;opacity:.75">{u}</div></div>''' for x, (a, u) in zip(xs, stops))
    return f'''<body style="background:{bg}">
<div class="box" style="left:{SX}px;right:{SX}px;top:{SY+20}px;height:360px;justify-content:center;align-items:center">
  <div class="h fit-box" data-max="150" style="font-size:150px;text-align:center;max-height:340px;line-height:1.02">{br(f["title"])}</div></div>
<div class="abs" style="left:{xs[0]}px;width:{xs[-1]-xs[0]}px;top:518px;height:24px;border-radius:12px;background:{acc}"></div>
{items}</body>'''

# 16 Big Stat — research proof. A soft card with a huge number, mascot at the laptop beside it.
def t16(f):
    bg = c(f.get("bg", "fresh_cream")); card = c(f.get("card", "baby_blue"))
    sub = f.get("sub")
    return f'''<body style="background:{bg}">
<div class="box" style="left:{SX}px;top:{SY+90}px;width:680px;height:{H-2*SY-180}px;background:{card};border-radius:120px;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-2deg)">
  <div class="h fit" data-max="250" style="font-size:250px;line-height:.9;white-space:nowrap;max-width:580px;letter-spacing:-.03em">{f["number"]}</div>
  <div class="s fit" data-max="84" style="font-size:84px;margin-top:16px;white-space:nowrap;max-width:580px">{f["label"]}</div></div>
<div class="box" style="left:850px;right:{SX-20}px;top:{SY-10}px;height:230px;align-items:center">
  <div class="h fit-box" data-max="110" style="font-size:110px;line-height:1.02;max-height:225px">{br(f["title"])}</div></div>
{mbox(f.get('pose','laptop'), 820, H-620+16, 720, 620, "center bottom")}</body>'''

# 17 Highlight Word — tips. Big headline with one *word* on a soft pill, magnifier pose looking at it.
def t17(f):
    bg = c(f.get("bg", "pink")); hl = c(f.get("highlight", "pure_milk"))
    import re
    t = re.sub(r"\*(.+?)\*", lambda m: f'<span style="background:{hl};border-radius:.32em;padding:0 .2em .06em;display:inline-block;transform:rotate(-2deg)">{m.group(1)}</span>', br(f["title"]))
    sub = f.get("sub")
    return f'''<body style="background:{bg}">
<div class="box" style="left:{SX}px;width:920px;top:{SY}px;bottom:{SY}px;flex-direction:column;justify-content:center">
  {f'<div class="s" style="font-size:64px;opacity:.7;margin-bottom:14px">{f["kicker"]}</div>' if f.get("kicker") else ''}
  <div class="h fit-box" data-max="160" style="font-size:160px;line-height:1.08;max-height:600px">{t}</div>
  {f'<div class="s fit" data-max="52" style="font-size:52px;margin-top:30px;opacity:.75;white-space:nowrap;max-width:940px">{sub}</div>' if sub else ''}
</div>
{mbox(f.get('pose','magnifier'), 1030, H-SY-760+24, 540, 760, "center bottom")}</body>'''

# 18 Top & Bottom — no mascot. Two stacked colour bands with a soft gradient, one big word each, small joiner.
def t18(f):
    a = c(f.get("top_bg", "baby_blue")); b = c(f.get("bottom_bg", "lavender_candy")); j = c(f.get("joiner_bg", "pure_milk"))
    return f'''<body style="background:linear-gradient(180deg,{a} 0%,{a} 40%,{b} 60%,{b} 100%)">
<div class="box" style="left:{SX}px;right:{SX}px;top:0;height:450px;align-items:center;justify-content:center;padding-bottom:40px">
  <div class="h fit" data-group="w" data-max="210" style="font-size:210px;white-space:nowrap;max-width:1300px;transform:rotate(-2deg)">{f["top"]}</div></div>
<div class="box" style="left:{SX}px;right:{SX}px;top:450px;height:450px;align-items:center;justify-content:center;padding-top:40px">
  <div class="h fit" data-group="w" data-max="210" style="font-size:210px;white-space:nowrap;max-width:1300px;transform:rotate(2deg)">{f["bottom"]}</div></div>
<div class="box" style="left:{W/2-70}px;top:{H/2-70}px;width:140px;height:140px;border-radius:50%;background:{j};align-items:center;justify-content:center">
  <div class="h" style="font-size:72px;margin-top:-4px">{f.get("joiner","&")}</div></div></body>'''

# 19 Hero Product — one product photo on a soft disc as the picture for the topic (never labelled "best" or named), title + label left, mascot at the disc edge.
def is_wide(name):
    from PIL import Image
    w, h = Image.open(f"{HERE}/products/{name}.png").size
    return w / h > 1.4

def photo19(name):
    """Tall products fill the disc. Wide products (e.g. monitors) sit centred in the disc, a bit smaller, and the mascot moves left so it never covers them."""
    if is_wide(name):
        return pbox(name, 910, H/2-170, 520, 340, "center center")
    return pbox(name, 940, H/2-300, 560, 590, "center center")

def t19(f):
    bg = c(f.get("bg", "lilac_cloud")); disc = c(f.get("disc", "pure_milk")); pill = c(f.get("pill", "navy"))
    pill_fg = MILK if f.get("pill", "navy") == "navy" else NAVY
    kick = f.get("kicker")
    return f'''<body style="background:{bg}">
<div class="abs" style="left:800px;top:{H/2-370}px;width:740px;height:740px;border-radius:50%;background:{disc}"></div>
{photo19(f["photo"])}
{mbox(f.get('pose','wow_wink'), 480 if is_wide(f["photo"]) else 600, H-SY-(480 if is_wide(f["photo"]) else 500)+20, 420, 480 if is_wide(f["photo"]) else 500, "center bottom", clean=f.get("disc") in ("navy", NAVY, "grey"))}
<div class="box" style="left:{SX}px;width:600px;top:{SY if is_wide(f["photo"]) else SY+40}px;height:{380 if is_wide(f["photo"]) else 440}px;flex-direction:column;justify-content:center;align-items:flex-start">
  {f'<div class="s fit" data-max="64" style="font-size:64px;opacity:.75;white-space:nowrap;max-width:640px">{kick}</div>' if kick else ''}
  <div class="h fit-box" data-max="120" style="font-size:120px;line-height:1.02;max-height:260px;margin-top:6px">{br(f["title"])}</div>
  {f'<div style="margin-top:26px;background:{pill};color:{pill_fg};border-radius:60px;padding:16px 40px"><div class="s fit" data-max="56" style="font-size:56px;white-space:nowrap;max-width:560px">{f["label"]}</div></div>' if f.get("label") else ''}
</div></body>'''

TEMPLATES = {"01": t01, "04": t04, "07": t07, "08": t08, "09": t09, "10": t10, "11": t11, "12": t12,
             "13": t13, "14": t14, "15": t15, "16": t16, "17": t17, "18": t18, "19": t19}

FIT_JS = r"""() => {
  const warn = [];
  // single-line: shrink font until it fits max-width
  document.querySelectorAll('.fit').forEach(e => {
    let fs = parseFloat(e.dataset.max); e.style.fontSize = fs + 'px';
    const mw = parseFloat(getComputedStyle(e).maxWidth);
    while (e.scrollWidth > mw && fs > 20) { fs -= 2; e.style.fontSize = fs + 'px'; }
    e.style.width = 'auto';
  });
  // paired words (vs layouts) share one size
  const g = {}; document.querySelectorAll('[data-group]').forEach(e => { const k = e.dataset.group; g[k] = Math.min(g[k] || 999, parseFloat(e.style.fontSize)); });
  document.querySelectorAll('[data-group]').forEach(e => e.style.fontSize = g[e.dataset.group] + 'px');
  // multi-line box: shrink until height fits and no word is wider than the box
  const wrapWords = el => { [...el.childNodes].forEach(n => {
      if (n.nodeType === 3) { const frag = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach(p => { if (!p) return; if (/^\s+$/.test(p)) frag.append(p); else { const sp = document.createElement('span'); sp.className = 'w'; sp.textContent = p; frag.append(sp); } });
        n.replaceWith(frag); }
      else if (n.nodeType === 1 && n.tagName === 'SPAN' && !n.classList.contains('w')) { n.classList.add('w'); } }); };
  const loneWord = (el, fs) => { const ws = [...el.querySelectorAll('.w')].filter(w => !w.parentElement.closest('.w') || w.parentElement === el);
    const top = [...el.querySelectorAll(':scope > .w')];
    if (top.length < 3) return false; const lines = [];
    top.forEach(w => { const t = w.getBoundingClientRect().top; let l = lines.find(x => Math.abs(x.t - t) < fs * .45); if (!l) { l = {t, n: 0}; lines.push(l); } l.n++; });
    return lines.length > 1 && lines.some(l => l.n === 1); };
  document.querySelectorAll('.fit-box').forEach(e => {
    wrapWords(e);
    let fs = parseFloat(e.dataset.max); e.style.fontSize = fs + 'px';
    const mh = parseFloat(getComputedStyle(e).maxHeight);
    while ((e.scrollHeight > mh + 2 || e.scrollWidth > e.clientWidth + 1 || loneWord(e, fs)) && fs > 40) { fs -= 2; e.style.fontSize = fs + 'px'; }
    if (loneWord(e, fs)) warn.push('LONE WORD ' + e.textContent.trim().slice(0,30));
  });
  document.querySelectorAll('.fit,.fit-box,.logo').forEach(e => {
    const r = e.getBoundingClientRect();
    if (r.left < 40 || r.right > 1560 || r.top < 0 || r.bottom > 900) warn.push('OUT ' + e.textContent.trim().slice(0,30));
    if (parseFloat(e.style.fontSize) < parseFloat(e.dataset.max || 0) * 0.6) warn.push('SMALL ' + e.textContent.trim().slice(0,30) + ' ' + e.style.fontSize);
  });
  return warn;
}"""

def render(specs, out, webp=False):
    os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport=dict(width=W, height=H))
        for s in specs:
            body = TEMPLATES[s["template"]](s)
            pg.set_content(f"<html><head><style>{CSS}</style></head>{body}</html>")
            pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(150)
            w = pg.evaluate(FIT_JS)
            if w: print(s["id"], w)
            pg.screenshot(path=f"{out}/{s['id']}.png")
            if webp:
                from PIL import Image
                Image.open(f"{out}/{s['id']}.png").save(f"{out}/{s['id']}.webp", "WEBP", quality=88)
        br.close()

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    out = args[0] if args else "out"
    specs = json.load(open(args[1] if len(args) > 1 else f"{HERE}/examples/all_examples.json"))
    render(specs, out, webp="--webp" in sys.argv)
