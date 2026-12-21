"""Tek bakista anlasilan resimli reklam gorseli. python3 tekgorsel.py -> 2026-12/reklam/tek-<ad>-<916|45>.jpg"""
import os, sys, subprocess
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); A=f"file://{D}/../assets"; C=f"file://{D}/covers"
OUT=os.path.abspath(f"{D}/../../2026-12/reklam"); os.makedirs(OUT,exist_ok=True)
F="".join(f"@font-face{{font-family:{n};src:url('{A}/baloo-{w}.woff2')}}@font-face{{font-family:{n};src:url('{A}/baloo-{w}-ext.woff2');unicode-range:U+0100-024F}}" for n,w in(("B8",800),("B7",700)))
IC={"Editörlük":"<path d='M10 54l4-16L42 10l12 12-28 28zM36 16l12 12'/>","Çizim ve kapak":"<path d='M32 8C17 8 7 18 7 31s10 25 22 25c6 0 4-6 3-9-1-5 3-7 8-7h7c7 0 10-5 10-11C57 17 46 8 32 8z'/><circle cx=20 cy=28 r=3 /><circle cx=30 cy=19 r=3 /><circle cx=43 cy=23 r=3 />","Dizgi":"<path d='M32 16C24 10 14 10 6 12v38c8-2 18-2 26 4 8-6 18-6 26-4V12c-8-2-18-2-26 4zM32 16v38'/>","Baskı":"<path d='M18 24V8h28v16M18 46H8V24h48v22H46M18 38h28v18H18z'/>"}
S={
"gece":dict(g=('#0b1b3c','#16446c'),img="uyku-vakti",sky="linear-gradient(#0b1b3c,#122a55 60%,#1a3059)",cut=280,head=318,yer=735,sc=1.3,x=.44,alt='#16264a',c1="#ffe9a8",c2="#ffffff",band="#f7c948",bt="#16264a",a="Çocuğuna anlattığın",b="masal",c="kitap olsun!",stars=1,shadow="0 6px 26px rgba(0,0,0,.45)",stroke=""),
"gunduz":dict(g=('#5b9bd8','#c0dbe6'),img="suluboya-masal",sky="linear-gradient(#5b9bd8,#8fbfe8 55%,#a9cdea)",cut=268,head=280,yer=785,sc=1.2,x=.53,alt='#b5121b',c1="#ffffff",c2="#b5121b",band="#ffd23f",bt="#23314f",a="Hayalindeki",b="masal",c="kitap olsun!",stars=0,shadow="none",stroke="-webkit-text-stroke:18px #fff;paint-order:stroke fill;"),
}
def html(s,W,H):
    tall=H>1500; sc=s['sc'] if tall else max(1.2,W/900); w=900*sc
    top=190 if tall else 34; bas=715 if tall else 452; hill=int(bas+((s['yer'] if tall else min(s['yer'],756 if W<1200 else s['head']+385))-s['head'])*sc); imtop=bas-s['head']*sc; L=min(0,max(W-w,W/2-s['x']*w))
    cut=s["cut"]*sc
    import random; random.seed(4)
    st="".join(f"<circle cx={random.randint(0,W)} cy={random.randint(0,int(imtop+cut+60))} r={random.choice([1.5,2,2,3,4])} fill='#fff' opacity={random.choice([.6,.8,.95])} class=st style='animation-delay:-{random.random()*3:.2f}s'/>" for _ in range(90)) if s["stars"] else ""
    moon=f"<circle cx={W-120} cy={top+30} r=62 fill='#f6ecc9'/><circle cx={W-140} cy={top+18} r=11 fill='#e3d6a8'/><circle cx={W-104} cy={top+52} r=16 fill='#e3d6a8'/><g class=kay><path d='M0 0L-190 -70' stroke='#fff' stroke-width=5 stroke-linecap=round opacity=.55 /><circle r=6 fill='#fff'/></g>" if s["stars"] else "".join(f"<g class=bul><g transform='translate({x} {y}) scale({k})' fill='#fff' opacity=.92><ellipse cx=0 cy=0 rx=120 ry=36 /><circle cx=-45 cy=-26 r=42 /><circle cx=22 cy=-38 r=55 /><circle cx=72 cy=-14 r=34 /></g></g>" for x,y,k in((70,top+60,.8),(W-60,top+190,.9)))
    z=(0,215,118) if tall else (0,158,84)
    ic="".join(f"<div><svg viewBox='0 0 64 64' width=70 height=70 fill=none stroke='#b5121b' stroke-width=4.4 stroke-linejoin=round stroke-linecap=round>{p}</svg><span>{n}</span></div>" for n,p in IC.items())
    alt=f"<path d='M0 385C200 345 420 405 640 377S960 355 {W} 390V{H-hill}H0z' fill='{s["alt"]}'/>" if tall else ""
    str2="" if s["stars"] else s["stroke"]
    return f"""<html><head><meta charset=utf-8><style>{F}*{{margin:0;padding:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:linear-gradient({s['g'][0]},{s['g'][1]} {imtop+cut+40}px);font-family:B7}}
.im{{position:absolute;left:{L}px;top:{imtop}px;width:{w}px;-webkit-mask-image:linear-gradient(transparent {cut}px,#000 {cut+75}px)}}
.t{{position:absolute;top:{top}px;left:0;right:0;text-align:center;font-family:B8;line-height:.98;text-shadow:{s['shadow']}}}.t *{{{str2}}}
.ic{{position:absolute;top:{hill+(62 if tall else 42)}px;left:50px;right:50px;display:flex;justify-content:space-between;text-align:center}}.ic div{{width:235px}}.im{{transform-origin:45% 95%;animation:yak 13s 0s both linear}}@keyframes yak{{to{{transform:scale(1.022)}}}}
.st{{animation:pir 3s infinite ease-in-out}}@keyframes pir{{50%{{opacity:.12}}}}
.bul{{animation:suz 13s 0s both linear}}@keyframes suz{{to{{transform:translateX(70px)}}}}
.kay{{offset-path:path('M150 60L620 235');offset-rotate:0deg;animation:kay 1s 1.4s both ease-in}}@keyframes kay{{0%{{offset-distance:0%;opacity:0}}25%{{opacity:1}}80%{{opacity:.8}}100%{{offset-distance:100%;opacity:0}}}}
.sat{{position:absolute;top:{hill+(202 if tall else 178)}px;left:0;right:0;text-align:center}}.sat p{{font-size:32px;line-height:1;color:#5d5548;margin-bottom:14px}}
.sat div{{display:flex;justify-content:center;gap:14px}}.sat b{{font:700 33px/1 'Liberation Sans',sans-serif;background:#fff;border:3px solid #eadfc8;border-radius:16px;padding:15px 19px;color:#23262e}}
.son{{position:absolute;top:1735px;left:0;right:0;text-align:center;font-family:B8;font-size:64px;color:#fff}}
.ic span{{display:block;font-size:34px;line-height:1.1;color:#23262e;margin-top:6px}}
</style></head><body><svg style='position:absolute;inset:0' width={W} height={H}>{st}{moon}</svg><img class=im src='{C}/kapak-{s['img']}.jpg'>
<div class=t><img src='{A}/wordmark.png' style='height:52px;background:#fbf5e9;padding:12px 22px;border-radius:12px;box-sizing:content-box;margin-bottom:{20 if tall else 8}px'>
<div style='font-size:{84 if tall else 60}px;color:{s['c2'] if s['stars'] else '#23314f'}'>{s['a']}</div><div style='font-size:{z[1]}px;line-height:.86;color:{s['c1'] if s['stars'] else s['c2']}'>{s['b']}</div>
<div style='display:inline-block;margin-top:{14 if tall else 6}px;font-size:{z[2]}px;-webkit-text-stroke:0;text-shadow:none;background:{s['band']};color:{s['bt']};padding:14px 46px 4px;border-radius:26px;transform:rotate(-2deg)'>{s['c']}</div></div>
<svg style='position:absolute;left:0;top:{hill}px' width={W} height={H-hill}><path d='M0 46C190 -14 380 4 560 26S900 60 {W} 10V{H-hill}H0z' fill='#fbf5e9'/>{alt}</svg>
<div class=ic>{ic}</div><div class=sat><p>Kitabın bu sitelerde satışa çıksın</p><div>{''.join(f'<b>{x}</b>' for x in ('idefix','Amazon','Trendyol','Hepsiburada','n11'))}</div></div>{'<div class=son>Mesaj at, konuşalım.</div>' if tall else ''}</body></html>"""
T=f"{D}/out"; os.makedirs(T,exist_ok=True); FPS,SN=30,13
def video(b,n,s,H=1920,W=1080):
    pg=b.new_page(viewport={"width":W,"height":H},device_scale_factor=1080/W); f=f"{T}/tek.html"; open(f,"w").write(html(s,W,H)); pg.goto("file://"+f); pg.wait_for_timeout(600)
    o=f"{T}/tek-{n}{'' if H>1500 else '-45' if W==1080 else '-11'}.mp4"
    q=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-c:v","mjpeg","-framerate",str(FPS),"-i","-","-vf","scale=out_range=tv,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","18",T+"/tmp.mp4"],stdin=subprocess.PIPE)
    for i in range(FPS*SN):
        pg.evaluate("t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t})",i*1000/FPS); q.stdin.write(pg.screenshot(type="jpeg",quality=92))
    q.stdin.close(); assert q.wait()==0; os.replace(T+"/tmp.mp4",o); pg.close()
if __name__=="__main__":
    with sync_playwright() as p:
        b=p.chromium.launch()
        for n,s in S.items():
            if len(sys.argv)>1:
                if n in sys.argv[2:]: video(b,n,s,*{"video45":(1350,),"video11":(1350,1350)}.get(sys.argv[1],(1920,)))
                continue
            for t,(W,H) in {"916":(1080,1920),"45":(1080,1350)}.items():
                pg=b.new_page(viewport={"width":W,"height":H}); f=f"{T}/tek.html"; open(f,"w").write(html(s,W,H)); pg.goto("file://"+f); pg.wait_for_timeout(500)
                pg.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=0})")
                pg.screenshot(path=f"{OUT}/tek-{n}-{t}.jpg",type="jpeg",quality=93); pg.close()
