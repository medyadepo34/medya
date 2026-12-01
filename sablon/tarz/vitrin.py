"""'Senin kitabın' vitrin reklamı: ön + arka kapak, rakip tarzında ürün vitrini (1080x1350).
python3 vitrin.py -> 2026-12/vitrin/vt-<ad>.jpg"""
import os, sys
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); A = f"file://{D}/../assets"; C = f"file://{D}/covers"
OUT = os.path.abspath(os.path.join(D, "../../2026-12/vitrin")); os.makedirs(OUT, exist_ok=True)

def page(bg, slug, back_bg, back_ink, blurb, ust, sol, sag, kare):
    fw = 470 if kare else 400; fh = 470 if kare else 600
    return f"""<html><head><meta charset=utf-8><style>
@font-face{{font-family:B;src:url('{A}/baloo-800.woff2')}}@font-face{{font-family:B;src:url('{A}/baloo-800-ext.woff2');unicode-range:U+0100-024F,U+0130-0131,U+015E-015F,U+011E-011F}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{bg};font-family:'Liberation Sans',sans-serif;color:#fff}}
.b{{font-family:B,sans-serif;line-height:.95}}
.bk{{position:absolute;border-radius:3px 8px 8px 3px;overflow:hidden;box-shadow:0 34px 50px rgba(0,0,0,.38),inset 6px 0 0 rgba(0,0,0,.18)}}
.bk:before{{content:"";position:absolute;left:0;top:0;bottom:0;width:14px;background:linear-gradient(90deg,rgba(0,0,0,.28),rgba(255,255,255,.08),transparent);z-index:2}}
.badge{{position:absolute;text-align:center}}
.badge b{{display:block;font-family:B,sans-serif;font-size:84px;line-height:.9}}
.badge span{{font-family:B,sans-serif;font-size:40px}}
</style></head><body>
<div class=b style='position:absolute;top:150px;left:0;right:0;text-align:center;font-size:{150 if len(ust)<8 else 120}px'>{ust}</div>
<div class=b style='position:absolute;top:{300 if len(ust)<8 else 285}px;left:0;right:0;text-align:center;font-size:46px;opacity:.9'>Hikâyeni yükle, kitabın böyle olsun.</div>
<div class=bk style='left:{115 if kare else 150}px;top:470px;width:{fw}px;height:{fh}px;transform:rotate(-4deg);z-index:3'><img src='{C}/kapak-{slug}.jpg' style='width:100%;height:100%;object-fit:cover;display:block'></div>
<div class=bk style='left:{560 if kare else 540}px;top:{600 if kare else 560}px;width:{fw-20 if kare else fw-20}px;height:{fh-20}px;transform:rotate(3deg);background:{back_bg};color:{back_ink};padding:{60 if kare else 70}px 46px {60 if kare else 70}px {110 if kare else 46}px;z-index:2'>
 <div style='font-size:22px;line-height:1.55;font-weight:700'>{blurb}</div>
 <div style='position:absolute;left:46px;right:46px;bottom:{50 if kare else 60}px;font-size:20px;opacity:.85'>Örnek kitap<br>Kapak ve çizimler: <b>Müteferrika AI</b></div>
</div>
<div class=badge style='right:70px;top:{430 if kare else 400}px'><b>{sag[0]}</b><span>{sag[1]}</span></div>
<div class=badge style='left:60px;top:1100px'><b>{sol[0]}</b><span>{sol[1]}</span></div>
<div style='position:absolute;bottom:60px;left:0;right:0;text-align:center'><img src='{A}/wordmark.png' style='height:58px;background:#FBF5E9;padding:14px 24px;border-radius:10px;box-sizing:content-box'><div class=b style='font-size:34px;margin-top:14px;opacity:.9'>eyayinevi.com</div></div>
</body></html>"""

S = {
 "cocuk": page("#5B8A9A", "suluboya-masal", "#2F5A6B", "#fff",
   "Bulutları toplayan küçük bir kızın, gökyüzünü renklendirme macerası…<br><br>Her akşam anlattığın masal artık rafta, çocuğunun kitaplığında.",
   "Yeni", ("4", "Adımda kitap"), ("80", "Çizim tarzı"), True),
 "roman": page("#2B2D33", "sinematik", "#E9E2D6", "#222",
   "Yıllardır çekmecede bekleyen hikâye, sonunda bir kapağa kavuştu.<br><br>Senin cümlelerin, senin kapağın, senin kitabın.",
   "Romanın", ("4", "Adımda kitap"), ("80", "Çizim tarzı"), False),
 "ani": page("#8C6A4F", "karakalem", "#F3ECE0", "#2b2b2b",
   "Dedenin anlattıkları, annenin defteri, ailenin fotoğrafları…<br><br>Kaybolmasın diye bir kitapta topladık.",
   "Aile kitabı", ("4", "Adımda kitap"), ("80", "Çizim tarzı"), False),
}

if __name__ == "__main__":
    tmp = os.path.join(D, "out"); os.makedirs(tmp, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for n, h in S.items():
            f = os.path.join(tmp, f"vt-{n}.html"); open(f, "w").write(h)
            pg.goto("file://" + f); pg.wait_for_timeout(600)
            pg.screenshot(path=os.path.join(OUT, f"vt-{n}.jpg"), type="jpeg", quality=90)
        b.close()
    print("ok")
