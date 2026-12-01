"""'Yeni çıkan kitap' vitrin görselleri (gerçek müşteri kitapları, ön+arka). 1080x1350 + 1080x1920 hikâye.
python3 yeni.py -> 2026-12/yeni/yeni-<ad>.jpg, yeni-<ad>-story.jpg"""
import os
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); A = f"file://{D}/../assets"
Y = os.path.abspath(os.path.join(D, "../../2026-12/yeni"))

def page(k, bg, h=1350, alt=""):
    top = 150 if h == 1350 else 330
    bk = 470 if h == 1350 else 760
    return f"""<html><head><meta charset=utf-8><style>
@font-face{{font-family:B;src:url('{A}/baloo-800.woff2')}}@font-face{{font-family:B;src:url('{A}/baloo-800-ext.woff2');unicode-range:U+0100-024F,U+0130-0131,U+015E-015F,U+011E-011F}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:{h}px;position:relative;overflow:hidden;background:{bg};color:#fff;font-family:B,sans-serif}}
.bk{{position:absolute;width:500px;height:500px;border-radius:3px 8px 8px 3px;overflow:hidden;box-shadow:0 34px 50px rgba(0,0,0,.35)}}
.bk img{{width:100%;height:100%;display:block}}
.bk:before{{content:"";position:absolute;left:0;top:0;bottom:0;width:14px;background:linear-gradient(90deg,rgba(0,0,0,.25),rgba(255,255,255,.1),transparent)}}
</style></head><body>
<div style='position:absolute;top:{top}px;left:0;right:0;text-align:center;font-size:160px;line-height:.9'>Yeni</div>
<div style='position:absolute;top:{top+165}px;left:0;right:0;text-align:center;font-size:40px;opacity:.92'>E-Yayınevi'nde hazırlandı</div>
<div class=bk style='left:80px;top:{bk}px;transform:rotate(-4deg);z-index:2'><img src='file://{Y}/{k}-on.jpg'></div>
<div class=bk style='left:520px;top:{bk+90}px;transform:rotate(3deg);width:470px;height:470px'><img src='file://{Y}/{k}-arka.jpg'></div>
<div style='position:absolute;left:0;right:0;bottom:{60 if h==1350 else 260}px;text-align:center'>
 <div style='font-size:44px;margin-bottom:22px'>Sıradaki kitap senin olsun.</div>
 <img src='{A}/wordmark.png' style='height:56px;background:#FBF5E9;padding:14px 24px;border-radius:10px;box-sizing:content-box'>
</div></body></html>"""

S = {"sallan": "#4F9BD1", "kusluk": "#D9773B"}
if __name__ == "__main__":
    tmp = os.path.join(D, "out"); os.makedirs(tmp, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for k, bg in S.items():
            for h, suf in ((1350, ""), (1920, "-story")):
                pg = b.new_page(viewport={"width": 1080, "height": h})
                f = os.path.join(tmp, f"yeni-{k}{suf}.html"); open(f, "w").write(page(k, bg, h))
                pg.goto("file://" + f); pg.wait_for_timeout(600)
                pg.screenshot(path=os.path.join(Y, f"yeni-{k}{suf}.jpg"), type="jpeg", quality=90); pg.close()
        b.close()
    print("ok")
