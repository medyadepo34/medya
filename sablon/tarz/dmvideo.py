"""DM reklam videosu (9:16, 30fps), sahne sahne. python3 dmvideo.py kare | video
Ayni govde, iki farkli acilis: cekmece / hediye -> 2026-12/video/dm-<ad>.mp4"""
import os, sys, subprocess
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); A=f"file://{D}/../assets"; C=f"file://{D}/covers"
R=os.path.abspath(f"{D}/../.."); OUT=f"{R}/2026-12/video"; T=f"{D}/out/dm"; os.makedirs(T,exist_ok=True); os.makedirs(OUT,exist_ok=True)
FPS=30
CSS="""*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:'Liberation Serif',serif;background:#1b1410;color:#fff}
.bg{position:absolute;inset:-90px;background-size:cover;background-position:center;filter:blur(46px) brightness(.42) saturate(1.15);animation:drift 5s 0s both linear}
.wm{position:absolute;top:150px;left:0;right:0;text-align:center;z-index:9}.wm img{height:46px;background:#fbf5e9;padding:11px 20px;border-radius:9px;box-sizing:content-box}
.h{position:absolute;top:300px;left:60px;right:60px;text-align:center;z-index:8}
.h div{font-size:104px;font-weight:700;line-height:1.08;text-shadow:0 6px 30px rgba(0,0,0,.55)}
.h .i{font-style:italic;color:#ffdfae}
.c{position:absolute;left:0;right:0;display:flex;justify-content:center}
.bk{border-radius:4px 12px 12px 4px;box-shadow:0 50px 80px rgba(0,0,0,.6);display:block}
.pp{background:#fdfaf2;color:#2b2620;box-shadow:0 40px 60px rgba(0,0,0,.5);padding:58px 50px}
.pp b{font-size:54px;font-style:italic;display:block;margin-bottom:34px}.pp i{display:block;height:9px;background:#cfc5b2;border-radius:5px;margin-bottom:25px}
@keyframes drift{from{transform:scale(1)}to{transform:scale(1.12)}}
@keyframes up{from{transform:translateY(70px);opacity:0}to{transform:none;opacity:1}}
@keyframes close{from{transform:translateY(0)}to{transform:translateY(330px)}}
@keyframes lid{from{transform:none;opacity:1}to{transform:translateY(-560px) rotate(-14deg);opacity:0}}
@keyframes rise{from{transform:translateY(400px)}to{transform:translateY(0)}}
@keyframes out{from{transform:perspective(1800px) rotateY(0)}to{transform:perspective(1800px) rotateY(-90deg)}}
@keyframes in{from{transform:perspective(1800px) rotateY(90deg)}to{transform:perspective(1800px) rotateY(0)}}
@keyframes grow{from{transform:scale(1)}to{transform:scale(1.06)}}
@keyframes blink{from,to{opacity:1}}
@keyframes slide{from{transform:translateX(0)}to{transform:translateX(-2050px)}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.05)}}
"""
E="cubic-bezier(.2,.8,.25,1)"
def an(n,d,t,e=E): return f"animation:{n} {d}s {t}s both {e}"
WM=f"<div class=wm><img src='{A}/wordmark.png'></div>"
def bg(s): return f"<div class=bg style=\"background-image:url('{C}/kapak-{s}.jpg')\"></div>"
def head(a,b,t1=.1,t2=.7): return f"<div class=h><div style='{an('up',.5,t1)}'>{a}</div><div class=i style='{an('up',.5,t2)}'>{b}</div></div>"
def paper(t,w=560,h=760): return f"<div class=pp style='width:{w}px;height:{h}px'><b>{t}</b>"+"".join(f"<i style='width:{x}%'></i>" for x in (94,100,88,97,72,100,91,96,64,98,86,93,55))+"</div>"
def donus(t,s,sq):  # sayfa -> kitap
    w,h=(700,700) if sq else (560,840)
    return bg(s)+WM+head("Sen yaz.","Biz kitap yapalım.",.1,1.0)+f"""
<div class=c style='top:{660 if not sq else 700}px;{an('grow',2.2,1.4,'linear')}'><div style='position:relative;width:{w}px;height:{h}px'>
<div style='position:absolute;inset:0;display:flex;justify-content:center;{an('out',.35,.95,'ease-in')}'>{paper(t,560,h)}</div>
<div style='position:absolute;inset:0;{an('in',.5,1.3)}'><img class=bk src='{C}/kapak-{s}.jpg' style='width:{w}px;height:{h}px'></div></div></div>"""
cek=bg('karakalem')+WM+head("Yazdığın hikâye","hâlâ çekmecede mi?")+f"""
<div class=c style='top:690px;{an('close',1.3,1.5,'cubic-bezier(.5,0,.3,1)')}'>{paper('Babamın Elleri',620,760)}</div>
<div style='position:absolute;left:0;right:0;top:1190px;bottom:0;background:linear-gradient(#7a4c2c,#5b361d)'>
<div style='position:absolute;top:0;left:0;right:0;height:26px;background:#94613b'></div>
<div style='position:absolute;top:90px;left:90px;right:90px;bottom:110px;border:7px solid #4a2b16;border-radius:10px'></div>
<div style='position:absolute;top:270px;left:430px;width:220px;height:44px;border-radius:22px;background:linear-gradient(#f1d08a,#a8782e);box-shadow:0 16px 18px rgba(0,0,0,.45)'></div></div>"""
hed=bg('iskandinav-masali')+WM+head("Öyle bir hediye ki,","dünyada bir tane.")+f"""
<div class=c style='top:640px;{an('rise',.9,1.55)}'><img class=bk src='{C}/kapak-iskandinav-masali.jpg' style='width:540px'></div>
<div style='position:absolute;left:170px;width:740px;top:1090px;height:520px;background:linear-gradient(90deg,#a81219,#c9202a 40%,#8f0d14);border-radius:8px;box-shadow:0 40px 60px rgba(0,0,0,.5)'><div style='position:absolute;left:320px;width:100px;top:0;bottom:0;background:#f3d9a0'></div></div>
<div style='position:absolute;left:140px;width:800px;top:980px;height:130px;{an('lid',.7,1.35,'ease-in')}'><div style='position:absolute;inset:0;background:linear-gradient(90deg,#bb1820,#dd2f39 40%,#a01119);border-radius:10px;box-shadow:0 14px 20px rgba(0,0,0,.35)'></div><div style='position:absolute;left:350px;width:100px;top:0;bottom:0;background:#f8e3b4'></div>
<svg style='position:absolute;left:230px;top:-130px' width=340 height=140 viewBox='0 0 340 140'><path d='M170 130C90 130 20 90 40 40S140 40 170 130C200 40 280 -10 300 40S250 130 170 130Z' fill='#f8e3b4'/><path d='M170 130C120 118 75 88 82 62S140 74 170 130C200 74 250 36 258 62S220 118 170 130Z' fill='#d8b872'/></svg></div>"""
ROW=["suluboya-masal","noir-roman","sevimli-hayvanlar","sinematik","ebru","seyahat-suluboya","klasik-masal","neon-bilimkurgu","romantik-suluboya","minyatur","kece-masal","yagli-boya"]
def row(l,top,h,sty): return f"<div style='position:absolute;top:{top}px;left:40px;display:flex;gap:34px;{sty}'>"+"".join(f"<img class=bk src='{C}/kapak-{s}.jpg' style='height:{h}px;box-shadow:0 24px 36px rgba(60,40,20,.35)'>" for s in l)+"</div>"
tarz=f"<div style='position:absolute;inset:0;background:#f4eee3'></div>"+WM+"<div class=h style='color:#16181d'>"+f"<div style='text-shadow:none;{an('up',.5,.1)}'>80 çizim tarzı.</div><div class=i style='text-shadow:none;color:#b5121b;{an('up',.5,.6)}'>Seninkini sen seç.</div></div>"+row(ROW,660,430,an('slide',3.2,0,'linear'))+row(ROW[::-1],1140,430,an('slide',3.2,0,'linear')+";animation-direction:reverse")
def bub(t,me,at): return f"<div style='align-self:{'flex-end' if me else 'flex-start'};max-width:760px;background:{'#b5121b' if me else '#fff'};color:{'#fff' if me else '#16181d'};font:400 50px/1.3 \"Liberation Sans\",sans-serif;padding:30px 42px;border-radius:46px;box-shadow:0 14px 26px rgba(0,0,0,.25);{an('up',.4,at)}'>{t}</div>"
son=bg('sinematik')+WM+head("Bize mesaj at,","kitabını konuşalım.",.1,.5)+f"""
<div style='position:absolute;top:630px;left:80px;right:80px;display:flex;flex-direction:column;gap:32px'>{bub('Merhaba, bir hikâyem var. Kitap olur mu?',1,1.0)}{bub('Olur! Hikâyeni anlat, birlikte başlayalım.',0,1.9)}</div>
<div class=c style='top:1130px;{an('up',.5,2.6)}'><div style='background:#fbf5e9;color:#b5121b;font-size:72px;font-weight:700;padding:30px 76px;border-radius:20px;animation:pulse 1s 3.1s infinite'>Mesajını bekliyoruz</div></div>"""
S={"cekmece1":(cek,3.0),"cekmece2":(donus('Babamın Elleri','karakalem',0),3.2),"hediye1":(hed,3.0),"hediye2":(donus('Onun Hikâyesi','iskandinav-masali',1),3.2),"tarz":(tarz,3.0),"son":(son,4.6)}
V={"cekmece":["cekmece1","cekmece2","tarz","son"],"hediye":["hediye1","hediye2","tarz","son"]}
def run(cmd): subprocess.run(cmd,check=True)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
    def seek(t): pg.evaluate("t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t})",t*1000)
    for k,(h,d) in S.items():
        if len(sys.argv)>2 and k not in sys.argv[2:]: continue
        f=f"{T}/{k}.html"; open(f,"w").write(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{h}</body></html>"); pg.goto("file://"+f); pg.wait_for_timeout(600)
        if sys.argv[1]=="kare":
            for j,t in enumerate((1.3,d-.2)): seek(t); pg.screenshot(path=f"{T}/k-{k}-{j}.jpg",type="jpeg",quality=88)
            continue
        q=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-c:v","mjpeg","-framerate",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-vf","scale=out_range=tv,format=yuv420p","-r",str(FPS),f"{T}/tmp-{k}.mp4"],stdin=subprocess.PIPE)
        for i in range(round(d*FPS)): seek(i/FPS); q.stdin.write(pg.screenshot(type="jpeg",quality=92))
        q.stdin.close(); assert q.wait()==0; os.replace(f"{T}/tmp-{k}.mp4",f"{T}/{k}.mp4")
    b.close()
if sys.argv[1]!="kare":
    for n,l in V.items():
        open(f"{T}/{n}.txt","w").write("".join(f"file '{T}/{x}.mp4'\n" for x in l)); d=sum(S[x][1] for x in l)
        run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"{T}/{n}.txt","-stream_loop","-1","-i",f"{R}/2026-12/tiktok/tt-{'roman' if n=='cekmece' else 'cocuk'}.mp4","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-af",f"afade=t=out:st={d-1}:d=1","-t",str(d),"-movflags","+faststart",f"{OUT}/dm-{n}.mp4"])
