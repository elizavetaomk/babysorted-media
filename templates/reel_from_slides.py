# Instagram Reel from a post's carousel slides (owner's decision, 15 Dec 2026: Instagram reach comes from Reels, carousels reach 2-5 people).
# 1080x1920, 30 fps, H.264, no audio (music can be added in the Instagram app). Each 4:5 slide sits full width in the middle; the band
# above it carries one hook line for the whole Reel (Instagram's own UI covers the very top and the bottom ~300 px, so text stays in
# the safe area). Slides crossfade. Usage: make_reel(out_mp4, [slide paths], hook, bg, fg, durations)
import os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
FONT_BOLD=None
for p in ["/usr/share/fonts/truetype/inter/Inter-ExtraBold.ttf","/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",
          "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
    if os.path.exists(p): FONT_BOLD=p; break
def _wrap(d,text,font,maxw):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def frame(slide,hook,bg,fg,out):
    W,H=1080,1920; im=Image.new("RGB",(W,H),bg); d=ImageDraw.Draw(im)
    s=Image.open(slide).convert("RGB").resize((1080,1350)); im.paste(s,(0,330))
    size=64
    while True:
        f=ImageFont.truetype(FONT_BOLD,size); lines=_wrap(d,hook,f,960)
        if len(lines)<=2 or size<=44: break
        size-=4
    lh=int(size*1.15); y=320-len(lines)*lh-14
    for i,l in enumerate(lines): d.text((60,y+i*lh),l,font=f,fill=fg)
    im.save(out)
def make_reel(out,slides,hook,bg,fg,durs,fade=0.4):
    tmp=tempfile.mkdtemp(); frames=[]
    for i,s in enumerate(slides):
        p=f"{tmp}/f{i}.png"; frame(s,hook,bg,fg,p); frames.append(p)
    cmd=["ffmpeg","-y","-loglevel","error"]
    for p,dur in zip(frames,durs): cmd+=["-loop","1","-t",str(dur),"-i",p]
    fc=""; prev="[0:v]"; t=0
    for i in range(1,len(frames)):
        t+=durs[i-1]-fade
        fc+=f"{prev}[{i}:v]xfade=transition=fade:duration={fade}:offset={t:.2f}[v{i}];"; prev=f"[v{i}]"
    fc+=f"{prev}format=yuv420p,fps=30[out]"
    cmd+=["-filter_complex",fc,"-map","[out]","-c:v","libx264","-preset","veryfast","-crf","20","-movflags","+faststart",out]
    subprocess.run(cmd,check=True); return frames
