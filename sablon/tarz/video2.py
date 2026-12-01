"""Hareketli satış videosu (9:16, 30fps). CSS animasyonları Web Animations API ile kare kare yakalanır.
python3 video2.py <cikti_adi>   -> 2026-12/video/<ad>.mp4 (sessiz) + <ad>-kapak.jpg"""
import os, sys, subprocess, shutil
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); A = f"file://{D}/../assets"; C = f"file://{D}/covers"
OUT = os.path.abspath(os.path.join(D, "../../2026-12/video")); os.makedirs(OUT, exist_ok=True)
INK = "#16181D"; RED = "#B5121B"; YEL = "#F6C945"; CRE = "#FBF5E9"
FPS = 30; DUR = 15.0

GRID = ["suluboya-masal","noir-roman","ebru","neon-bilimkurgu","karakalem","kece-masal","yagli-boya","manga-dram",
        "art-deco","gotik","seyahat-suluboya","minyatur"]

def cov(s, h, extra=""):
    return f"<img src='{C}/kapak-{s}.jpg' style='height:{h}px;border-radius:4px 9px 9px 4px;box-shadow:0 26px 40px rgba(0,0,0,.35);{extra}'>"

HTML = f"""<html><head><meta charset=utf-8><style>
@font-face{{font-family:B;src:url('{A}/baloo-800.woff2')}}@font-face{{font-family:B;src:url('{A}/baloo-800-ext.woff2');unicode-range:U+0100-024F,U+0130-0131,U+015E-015F,U+011E-011F}}
@font-face{{font-family:B7;src:url('{A}/baloo-700.woff2')}}@font-face{{font-family:B7;src:url('{A}/baloo-700-ext.woff2');unicode-range:U+0100-024F,U+0130-0131,U+015E-015F,U+011E-011F}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:'Liberation Sans',sans-serif;color:{INK};background:{INK}}}
.sc{{position:absolute;inset:0;opacity:0;overflow:hidden}}
.b{{font-family:B,sans-serif;line-height:.95;letter-spacing:-1px}} .b7{{font-family:B7,sans-serif}}
.wm{{position:absolute;top:70px;left:0;right:0;text-align:center;z-index:5}} .wm img{{height:54px}}
.wml img{{background:{CRE};padding:12px 22px;border-radius:9px;box-sizing:content-box}}
@keyframes show{{0%{{opacity:0}}4%{{opacity:1}}96%{{opacity:1}}100%{{opacity:0}}}}
@keyframes pop{{0%{{transform:scale(.3);opacity:0}}60%{{transform:scale(1.08);opacity:1}}100%{{transform:scale(1);opacity:1}}}}
@keyframes up{{0%{{transform:translateY(120px);opacity:0}}100%{{transform:translateY(0);opacity:1}}}}
@keyframes left{{0%{{transform:translateX(-700px) rotate(-12deg);opacity:0}}100%{{transform:translateX(0) rotate(-5deg);opacity:1}}}}
@keyframes flip{{0%{{transform:perspective(1400px) rotateY(90deg) scale(.7);opacity:0}}100%{{transform:perspective(1400px) rotateY(0) scale(1);opacity:1}}}}
@keyframes zoom{{0%{{transform:scale(1)}}100%{{transform:scale(1.12)}}}}
@keyframes spark{{0%{{transform:scale(0) rotate(0);opacity:0}}50%{{opacity:1}}100%{{transform:scale(1.6) rotate(120deg);opacity:0}}}}
@keyframes tile{{0%{{transform:scale(0) rotate(-20deg);opacity:0}}100%{{transform:scale(1) rotate(0);opacity:1}}}}
@keyframes check{{0%{{transform:scale(0)}}70%{{transform:scale(1.3)}}100%{{transform:scale(1)}}}}
@keyframes drop{{0%{{transform:translateY(-900px) rotate(var(--r));}}75%{{transform:translateY(20px) rotate(var(--r))}}100%{{transform:translateY(0) rotate(var(--r))}}}}
@keyframes pulse{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.07)}}}}
@keyframes bar{{0%{{width:0}}100%{{width:100%}}}}
.an{{animation-fill-mode:both;animation-timing-function:cubic-bezier(.2,.9,.3,1.2)}}
</style></head><body>

<!-- 1: kanca 0-2.4 -->
<div class=sc style='background:{YEL};animation:show 2.4s 0s both linear'>
 <div class=wm><img src='{A}/wordmark.png'></div>
 <div style='position:absolute;top:560px;left:0;right:0;text-align:center'>
  <div class='b an' style='font-size:150px;animation:pop .6s .1s both'>Hikâyen</div>
  <div class='b an' style='font-size:150px;animation:pop .6s .45s both'>var mı?</div>
  <div class='b an' style='font-size:118px;color:{RED};margin-top:60px;animation:up .6s 1.1s both'>Kitap olsun.</div>
 </div>
</div>

<!-- 2: yükle → AI → kapak 2.4-5.2 -->
<div class=sc style='background:{CRE};animation:show 2.8s 2.4s both linear'>
 <div class=wm><img src='{A}/wordmark.png'></div>
 <div class='b an' style='position:absolute;top:230px;left:0;right:0;text-align:center;font-size:110px;animation:up .5s 2.5s both'><span style='color:{RED}'>1.</span> Yükle</div>
 <div class=an style='position:absolute;top:620px;left:110px;width:380px;height:520px;background:#fff;border-radius:14px;padding:40px 34px;box-shadow:0 30px 44px rgba(0,0,0,.18);animation:left .6s 2.6s both'>
  <div style='font-size:30px;font-weight:700;margin-bottom:24px'>hikayem.docx</div>
  {''.join(f"<div style='height:12px;background:#ddd5c6;border-radius:6px;margin-bottom:20px;width:{x}%'></div>" for x in (92,100,84,97,70,100,90,64,96,86,78,93))}
 </div>
 <div class=an style='position:absolute;top:820px;left:520px;font-size:110px;color:{RED};animation:pop .4s 3.2s both'>→</div>
 <div class=an style='position:absolute;top:640px;right:70px;animation:flip .7s 3.6s both'>{cov("suluboya-masal", 470)}</div>
 <div class=an style='position:absolute;top:520px;right:330px;font-size:120px;animation:spark 1s 3.5s both'>✨</div>
 <div class='b7 an' style='position:absolute;top:1300px;left:0;right:0;text-align:center;font-size:62px;animation:up .5s 3.9s both'>Müteferrika AI kapağını çizsin</div>
</div>

<!-- 3: 80 tarz 5.2-8.0 -->
<div class=sc style='background:{INK};animation:show 2.8s 5.2s both linear'>
 <div class='wm wml'><img src='{A}/wordmark.png'></div>
 <div class='b an' style='position:absolute;top:220px;left:0;right:0;text-align:center;font-size:110px;color:#fff;animation:up .5s 5.3s both'><span style='color:{YEL}'>2.</span> Tarzını seç</div>
 <div style='position:absolute;top:470px;left:60px;right:60px;display:grid;grid-template-columns:repeat(4,1fr);gap:22px'>
  {''.join(f"<div class=an style='animation:tile .45s {5.4+i*0.07:.2f}s both'><img src='{C}/kapak-{s}.jpg' style='width:100%;border-radius:4px;display:block'></div>" for i,s in enumerate(GRID))}
 </div>
 <div class='b an' style='position:absolute;top:1640px;left:0;right:0;text-align:center;font-size:96px;color:{YEL};animation:pop .5s 6.7s both'>80 çizim tarzı</div>
</div>

<!-- 4: onayla 8.0-10.6 -->
<div class=sc style='background:{CRE};animation:show 2.6s 8.0s both linear'>
 <div class=wm><img src='{A}/wordmark.png'></div>
 <div class='b an' style='position:absolute;top:220px;left:0;right:0;text-align:center;font-size:104px;animation:up .5s 8.1s both'><span style='color:{RED}'>3.</span> Her sayfayı<br>sen onayla</div>
 <div style='position:absolute;top:720px;left:0;right:0;display:flex;justify-content:center;gap:34px'>
  {''.join(f"<div class=an style='position:relative;animation:up .5s {8.3+i*0.25:.2f}s both'>{cov(s, 300)}<div class=an style='position:absolute;right:-20px;top:-20px;width:110px;height:110px;border-radius:50%;background:#2e9d5b;color:#fff;font-size:70px;display:flex;align-items:center;justify-content:center;font-weight:700;animation:check .4s {8.9+i*0.3:.2f}s both'>✓</div></div>" for i,s in enumerate(["kece-masal","suluboya-masal","sevimli-hayvanlar"]))}
 </div>
 <div class='b7 an' style='position:absolute;top:1300px;left:80px;right:80px;text-align:center;font-size:56px;line-height:1.3;animation:up .5s 9.6s both'>Editörlük, dizgi ve baskı bizden.</div>
</div>

<!-- 5: kitabın elinde 10.6-12.8 -->
<div class=sc style='background:{RED};animation:show 2.2s 10.6s both linear'>
 <div class='wm wml'><img src='{A}/wordmark.png'></div>
 <div class='b an' style='position:absolute;top:240px;left:0;right:0;text-align:center;font-size:120px;color:#fff;animation:up .5s 10.7s both'><span style='color:{YEL}'>4.</span> Kitabın<br>elinde.</div>
 <div style='position:absolute;top:760px;left:0;right:0;display:flex;justify-content:center;align-items:flex-end;gap:10px'>
  {''.join(f"<div class=an style='--r:{r}deg;animation:drop .7s {10.8+i*0.15:.2f}s both'>{cov(s, h)}</div>" for i,(s,h,r) in enumerate([("noir-roman",470,-6),("sinematik",560,0),("romantik-suluboya",470,6)]))}
 </div>
</div>

<!-- 6: CTA 12.8-15 -->
<div class=sc style='background:{INK};animation:show 2.4s 12.8s both linear;animation-name:showlast'>
 <div style='position:absolute;top:560px;left:0;right:0;text-align:center'>
  <img class=an src='{A}/wordmark.png' style='height:90px;background:{CRE};padding:18px 30px;border-radius:12px;box-sizing:content-box;animation:pop .6s 12.9s both'>
  <div class='b an' style='font-size:112px;color:#fff;margin-top:90px;animation:up .5s 13.2s both'>Hikâyen senin,<br><span style='color:{YEL}'>kitabın da.</span></div>
  <div class=an style='margin-top:110px;animation:pop .5s 13.6s both'><span class=b style='display:inline-block;background:{YEL};color:{INK};font-size:76px;padding:26px 60px;border-radius:22px;animation:pulse 1s 14.1s infinite'>eyayinevi.com</span></div>
 </div>
</div>
<style>@keyframes showlast{{0%{{opacity:0}}6%{{opacity:1}}100%{{opacity:1}}}}</style>
</body></html>"""

def main(name):
    tmp = os.path.join(D, "out", name); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    hf = os.path.join(tmp, "v.html"); open(hf, "w").write(HTML)
    n = int(DUR * FPS)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto("file://" + hf); pg.wait_for_timeout(1500)
        pg.evaluate("document.getAnimations().forEach(a=>a.pause())")
        for i in range(n):
            t = i * 1000 / FPS
            pg.evaluate(f"document.getAnimations().forEach(a=>{{a.currentTime={t}}})")
            pg.screenshot(path=f"{tmp}/f{i:04d}.png")
        b.close()
    out = f"{OUT}/{name}.mp4"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i",f"{tmp}/f%04d.png","-c:v","libx264","-preset","slow","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",out], check=True)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{tmp}/f0045.png","-q:v","2",f"{OUT}/{name}-kapak.jpg"], check=True)
    shutil.rmtree(tmp)
    print(out)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "satis-v2")
