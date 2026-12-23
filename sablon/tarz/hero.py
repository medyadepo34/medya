"""Grid'de tekrar olmasın diye her temaya farklı kapak kartı (1080x1350): bulanık kapak arka planı + büyük kitap + başlık.
python3 hero.py [tema ...] -> <AY>/tarz/hero-<tema>.jpg"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tarz import C, A
from satis_v import V
from satis import ROOT
from playwright.sync_api import sync_playwright
OUT = os.path.join(ROOT, os.environ.get("AY", "2026-12"), "tarz"); os.makedirs(OUT, exist_ok=True)

H = {
 "roman": ("Romanın", "çekmecede kalmasın."),
 "cocuk": ("Masalın,", "çocuğunun kitabı olsun."),
 "ani": ("Ailenin hikâyesi", "kaybolmasın."),
 "siir": ("Dizelerin", "bir kitapta buluşsun."),
 "ogretmen": ("Sınıfının hikâyeleri", "kitap olsun."),
 "fantastik": ("Kurduğun dünya", "bir kitapta yaşasın."),
 "polisiye": ("Katil kim?", "Cevabı kitabında."),
 "bilimkurgu": ("Yıl 2187.", "Geleceğin bir kitap."),
 "gezi": ("Yol defterin", "kitap olsun."),
 "hayvan": ("Orman masalın", "kitap olsun."),
 "tarih": ("Tarihî romanın", "raflarda yerini alsın."),
 "sirket": ("Şirketinizin hikâyesi", "kitap olsun."),
 "genc": ("Gençlik romanın", "raflarda."),
 "uyku": ("Bu gece masalı", "kitabından oku."),
 "hediye": ("Bu yılbaşı", "hediyen bir kitap olsun."),
 "mizah": ("Güldüren hikâyelerin", "kitap olsun."),
 "yeniyil": ("2027'de", "kitabın çıksın."),
 "emekli": ("Meslek anıların", "kitap olsun."),
}


def page(t):
    s = V[t][6]; a, b = H[t]
    img = f"{C}/kapak-{s}.jpg"
    return f"""<html><head><meta charset=utf-8><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Georgia,'Times New Roman',serif;background:#111}}
.bg{{position:absolute;inset:-60px;background:url('{img}') center/cover;filter:blur(38px) brightness(.55) saturate(1.2)}}
.t{{position:absolute;top:96px;left:70px;right:70px;text-align:center;color:#fff}}
.t .a{{font-size:84px;font-weight:700;line-height:1.02;text-shadow:0 4px 24px rgba(0,0,0,.45)}}
.t .b{{font-size:58px;font-style:italic;margin-top:10px;color:#ffe6c7;text-shadow:0 4px 24px rgba(0,0,0,.45)}}
.bk{{position:absolute;top:400px;left:0;right:0;text-align:center}}
.bk img{{height:740px;max-width:880px;border-radius:4px 10px 10px 4px;box-shadow:0 40px 70px rgba(0,0,0,.55)}}
.f{{position:absolute;bottom:52px;left:0;right:0;text-align:center}}
.f span{{display:inline-block;background:#b5121b;color:#fff;font-size:34px;font-weight:700;padding:16px 40px;border-radius:10px;font-family:Arial,sans-serif}}
.wm{{position:absolute;top:30px;left:0;right:0;text-align:center}} .wm img{{height:40px;background:#fbf5e9;padding:8px 16px;border-radius:8px}}
</style></head><body><div class=bg></div>
<div class=wm><img src='{A}/wordmark.png'></div>
<div class=t><div class=a>{a}</div><div class=b>{b}</div></div>
<div class=bk><img src='{img}'></div>
<div class=f><span>eyayinevi.com · Hikâyeni yükle</span></div>
</body></html>"""


if __name__ == "__main__":
    ts = sys.argv[1:] or list(H)
    tmp = os.path.join(os.path.dirname(__file__), "out"); os.makedirs(tmp, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for t in ts:
            f = os.path.join(tmp, f"hero-{t}.html"); open(f, "w").write(page(t))
            pg.goto("file://" + f); pg.wait_for_timeout(500)
            pg.screenshot(path=os.path.join(OUT, f"hero-{t}.jpg"), type="jpeg", quality=90)
        b.close()
    print("ok", ts)
