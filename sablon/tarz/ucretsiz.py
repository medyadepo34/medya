"""'Kitabını ücretsiz yayınlıyoruz' paylaşımları.
python3 ucretsiz.py          -> 2026-12/ucretsiz/u1-1..4.jpg, u2-1..4.jpg (1080x1350) + v-*.png (1080x1920 video kareleri)
"""
import os, sys
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); A = f"file://{D}/../assets"; C = f"file://{D}/covers"
OUT = os.path.abspath(os.path.join(D, "../../2026-12/ucretsiz")); os.makedirs(OUT, exist_ok=True)
INK = "#16181D"; RED = "#B5121B"; YEL = "#F6C945"; CRE = "#FBF5E9"

def page(body, bg, w=1080, h=1350, wm=True, light=False):
    wmimg = "" if not wm else f"<div style='position:absolute;top:50px;left:0;right:0;text-align:center;z-index:10'><img src='{A}/wordmark.png' style='height:46px;{'background:#FBF5E9;padding:12px 20px;border-radius:8px;box-sizing:content-box' if light else ''}'></div>"
    return f"""<html><head><meta charset=utf-8><style>
@font-face{{font-family:B;src:url('{A}/baloo-800.woff2')}}@font-face{{font-family:B;src:url('{A}/baloo-800-ext.woff2');unicode-range:U+0100-024F,U+0130-0131,U+015E-015F,U+011E-011F}}
@font-face{{font-family:B7;src:url('{A}/baloo-700.woff2')}}@font-face{{font-family:B7;src:url('{A}/baloo-700-ext.woff2');unicode-range:U+0100-024F,U+0130-0131,U+015E-015F,U+011E-011F}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{w}px;height:{h}px;position:relative;overflow:hidden;background:{bg};color:{INK};font-family:'Liberation Sans',sans-serif}}
.b{{font-family:B,'Liberation Sans',sans-serif;line-height:.95;letter-spacing:-1px}}
.b7{{font-family:B7,'Liberation Sans',sans-serif}}
.hl{{background:linear-gradient(transparent 58%,{YEL} 58%,{YEL} 92%,transparent 92%);padding:0 8px}}
.pill{{display:inline-block;background:{INK};color:#fff;border-radius:40px;padding:12px 30px;font-weight:700}}
.card{{background:#fff;border-radius:26px;box-shadow:0 18px 40px rgba(0,0,0,.12)}}
.bk{{display:inline-block;filter:drop-shadow(0 22px 22px rgba(0,0,0,.3))}} .bk img{{display:block;border-radius:3px 7px 7px 3px}}
.ft{{position:absolute;bottom:46px;left:0;right:0;text-align:center;font-size:26px;font-weight:700;opacity:.7}}
</style></head><body>{wmimg}{body}</body></html>"""

def bk(slug, h, rot=0):
    return f"<span class=bk style='transform:rotate({rot}deg)'><img src='{C}/kapak-{slug}.jpg' style='height:{h}px'></span>"

def stamp(t="ÜCRETSİZ", size=54, rot=-8):
    return f"<span style='display:inline-block;transform:rotate({rot}deg);border:6px solid {RED};color:{RED};border-radius:14px;padding:4px 22px;font-family:B,sans-serif;font-size:{size}px;letter-spacing:2px'>{t}</span>"

S = {}
# ---------- SET 1: sarı zemin, büyük vaat ----------
S["u1-1"] = page(f"""
<div style='position:absolute;top:170px;left:70px;right:70px'>
 <div class=b7 style='font-size:40px'>Yazarlar dikkat ✍️</div>
 <div class=b style='font-size:132px;margin-top:18px'>Kitabını<br><span style='color:{RED}'>ücretsiz</span><br>yayınlıyoruz.</div>
 <div style='font-size:38px;margin-top:30px;font-weight:700'>E-kitap olarak · editör onayıyla</div>
</div>
<div style='position:absolute;right:60px;bottom:120px'>{bk("sinematik", 430, 7)}</div>
<div style='position:absolute;right:300px;bottom:150px'>{bk("suluboya-masal", 360, -6)}</div>
<div style='position:absolute;left:70px;bottom:120px'>{stamp()}</div>
<div class=ft>Kaydır →</div>""", YEL)

S["u1-2"] = page(f"""
<div style='position:absolute;top:160px;left:70px;right:70px'>
 <div class=b style='font-size:96px'>Nasıl <span class=hl>çalışıyor?</span></div>
</div>
<div style='position:absolute;top:340px;left:70px;right:70px;display:flex;flex-direction:column;gap:26px'>
 {''.join(f"<div class=card style='display:flex;align-items:center;gap:30px;padding:28px 34px'><div class=b style='font-size:78px;color:{RED};width:70px'>{n}</div><div><div class=b7 style='font-size:44px;line-height:1.1'>{t}</div><div style='font-size:28px;color:#555;margin-top:6px'>{d}</div></div></div>" for n,t,d in [
  (1,"Kitabını yükle","Word, PDF ya da metin; dosyan hazırsa yeter."),
  (2,"Kapağını tasarla","Müteferrika AI ile 80 tarzdan birini seç."),
  (3,"Editör onaylasın","Ekibimiz kontrol eder, yayına hazırlar."),
  (4,"Yayında ve satışta","Okurların e-kitabını eyayinevi.com'dan alır.")])}
</div>
<div class=ft>Kaydır →</div>""", CRE)

S["u1-3"] = page(f"""
<div style='position:absolute;top:160px;left:70px;right:70px'>
 <div class=b style='font-size:92px'>Neler <span class=hl>ücretsiz?</span></div>
</div>
<div style='position:absolute;top:340px;left:70px;right:70px;display:flex;gap:28px'>
 <div class=card style='flex:1;padding:40px 34px;border:5px solid {INK}'>
  <div class=b style='font-size:50px;color:{RED}'>Ücretsiz</div>
  <div style='font-size:32px;line-height:1.9;margin-top:18px;font-weight:700'>✓ E-kitap yayını<br>✓ Satış sayfan<br>✓ Editör kontrolü<br>✓ Okura ulaşma</div>
 </div>
 <div class=card style='flex:1;padding:40px 34px;background:#F2EEE6;box-shadow:none'>
  <div class=b style='font-size:50px'>İstersen ekle</div>
  <div style='font-size:32px;line-height:1.9;margin-top:18px;color:#444'>+ Basılı kitap<br>+ Özel editörlük<br>+ Özel kapak tasarımı<br>+ Hediye baskı</div>
 </div>
</div>
<div style='position:absolute;left:70px;right:70px;top:1000px;font-size:30px;color:#555;text-align:center'>Ek hizmetler ücretlidir; sen seçmezsen hiçbir ücret ödemezsin.</div>
<div class=ft>Kaydır →</div>""", CRE)

S["u1-4"] = page(f"""
<div style='position:absolute;top:200px;left:0;right:0;text-align:center;color:#fff'>
 <div class=b style='font-size:118px'>Çekmecede<br>kalmasın.</div>
 <div style='font-size:44px;margin-top:30px;font-weight:700;opacity:.9'>Kitabını yükle, okurlarına ulaş.</div>
</div>
<div style='position:absolute;left:0;right:0;top:720px;display:flex;justify-content:center;gap:30px;align-items:flex-end'>
 {bk("karakalem", 300, -5)}{bk("noir-roman", 360)}{bk("ebru", 300, 5)}
</div>
<div style='position:absolute;left:0;right:0;top:1150px;text-align:center'><span style='background:{YEL};color:{INK};font-family:B,sans-serif;font-size:50px;padding:16px 46px;border-radius:16px'>eyayinevi.com</span></div>
""", INK, light=True)

# ---------- SET 2: krem + kırmızı, önce/sonra ----------
S["u2-1"] = page(f"""
<div style='position:absolute;top:165px;left:0;right:0;text-align:center'>
 <div class=b style='font-size:110px'>Yazar olmak<br>artık <span style='color:{RED}'>ücretsiz.</span></div>
 <div style='font-size:38px;margin-top:26px;color:#444;font-weight:700'>Kitabını e-kitap olarak biz yayınlıyoruz.</div>
</div>
<div style='position:absolute;left:0;right:0;top:700px;display:flex;justify-content:center;align-items:center;gap:40px'>
 <div style='width:300px;height:400px;background:#fff;border-radius:10px;padding:30px;transform:rotate(-5deg);box-shadow:0 22px 30px rgba(0,0,0,.18);overflow:hidden'>
  <div style='font-size:24px;font-weight:700;margin-bottom:16px'>roman_taslak.docx</div>
  {''.join(f"<div style='height:9px;background:#ddd5c6;border-radius:4px;margin-bottom:14px;width:{x}%'></div>" for x in (90,100,85,96,70,100,92,60,98,88,75,94,80))}
 </div>
 <div class=b style='font-size:120px;color:{RED}'>→</div>
 {bk("edebi-minimal", 420, 4)}
</div>
<div class=ft>Kaydır →</div>""", CRE)

S["u2-2"] = page(f"""
<div style='position:absolute;inset:0;background:{RED}'></div>
<div style='position:absolute;top:170px;left:70px;right:70px;color:#fff'>
 <div class=b style='font-size:100px'>Matbaa yok.<br>Stok yok.<br><span style='color:{YEL}'>Ücret yok.</span></div>
 <div style='font-size:40px;margin-top:34px;line-height:1.4;font-weight:700'>E-kitabın editör onayından sonra<br>eyayinevi.com'da yayına girer.</div>
</div>
<div style='position:absolute;right:70px;bottom:130px'>{bk("modern-soyut", 400, -5)}</div>
<div class=ft style='color:#fff'>Kaydır →</div>""", RED, light=True)

S["u2-3"] = page(f"""
<div style='position:absolute;top:165px;left:70px;right:70px'>
 <div class=b style='font-size:92px'>Kimler <span class=hl>yükleyebilir?</span></div>
</div>
<div style='position:absolute;top:350px;left:60px;right:60px;display:grid;grid-template-columns:1fr 1fr;gap:24px'>
 {''.join(f"<div class=card style='padding:30px;text-align:center'><img src='{C}/kapak-{s}.jpg' style='height:250px;border-radius:4px;box-shadow:0 10px 18px rgba(0,0,0,.2)'><div class=b7 style='font-size:36px;margin-top:16px'>{t}</div></div>" for s,t in [("noir-roman","Romancılar"),("ebru","Şairler"),("suluboya-masal","Masal yazan anneler"),("karakalem","Anılarını yazanlar")])}
</div>
<div class=ft>Kaydır →</div>""", CRE)

S["u2-4"] = page(f"""
<div style='position:absolute;top:220px;left:0;right:0;text-align:center'>
 {stamp("ÜCRETSİZ", 64, -5)}
 <div class=b style='font-size:112px;margin-top:40px'>Kitabını yükle,<br><span style='color:{RED}'>yayına alalım.</span></div>
 <div style='font-size:38px;margin-top:30px;color:#444'>Basılı kopya istersen, o da bizde.</div>
</div>
<div style='position:absolute;left:0;right:0;top:1040px;text-align:center'><span class=pill style='font-size:46px;padding:20px 50px'>eyayinevi.com · Hikâyeni yükle</span></div>
""", YEL)

# ---------- VIDEO kareleri 9:16 ----------
def vf(body, bg, light=False):
    return page(body, bg, 1080, 1920, True, light)
S["v-1"] = vf(f"""<div style='position:absolute;top:520px;left:70px;right:70px;text-align:center'>
 <div class=b7 style='font-size:56px'>Kitap yazdın ama</div>
 <div class=b style='font-size:150px;margin-top:20px'>yayınevi<br>bulamadın mı?</div></div>""", YEL)
S["v-2"] = vf(f"""<div style='position:absolute;top:480px;left:70px;right:70px;text-align:center'>
 {stamp("ÜCRETSİZ", 80, -6)}
 <div class=b style='font-size:140px;margin-top:50px'>Biz <span style='color:{RED}'>yayınlıyoruz.</span></div>
 <div style='font-size:52px;margin-top:40px;font-weight:700'>E-kitap olarak · editör onayıyla</div></div>""", CRE)
S["v-3"] = vf(f"""<div style='position:absolute;top:330px;left:80px;right:80px'>
 <div class=b style='font-size:110px;text-align:center'>4 adım:</div>
 <div style='display:flex;flex-direction:column;gap:30px;margin-top:60px'>
 {''.join(f"<div class=card style='display:flex;align-items:center;gap:34px;padding:34px 40px'><div class=b style='font-size:96px;color:{RED};width:80px'>{n}</div><div class=b7 style='font-size:58px;line-height:1.05'>{t}</div></div>" for n,t in [(1,"Kitabını yükle"),(2,"Kapağını tasarla"),(3,"Editör onaylasın"),(4,"Yayında, satışta")])}
 </div></div>""", CRE)
S["v-4"] = vf(f"""<div style='position:absolute;inset:0;background:{RED}'></div>
<div style='position:absolute;top:470px;left:70px;right:70px;color:#fff;text-align:center'>
 <div class=b style='font-size:140px'>Matbaa yok.<br>Stok yok.<br><span style='color:{YEL}'>Ücret yok.</span></div>
 <div style='font-size:48px;margin-top:50px;font-weight:700'>Basılı kopya istersen, o da bizde.</div></div>""", RED, light=True)
S["v-5"] = vf(f"""<div style='position:absolute;top:420px;left:0;right:0;text-align:center;color:#fff'>
 <div class=b style='font-size:150px'>Çekmecede<br>kalmasın.</div></div>
<div style='position:absolute;left:0;right:0;top:900px;display:flex;justify-content:center;gap:30px;align-items:flex-end'>{bk("karakalem", 380, -5)}{bk("noir-roman", 460)}{bk("ebru", 380, 5)}</div>
<div style='position:absolute;left:0;right:0;top:1500px;text-align:center'><span style='background:{YEL};color:{INK};font-family:B,sans-serif;font-size:64px;padding:20px 56px;border-radius:18px'>eyayinevi.com</span></div>""", INK, light=True)

if __name__ == "__main__":
    tmp = os.path.join(D, "out"); os.makedirs(tmp, exist_ok=True)
    names = sys.argv[1:] or list(S)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for n in names:
            v = n.startswith("v-")
            pg = b.new_page(viewport={"width": 1080, "height": 1920 if v else 1350})
            f = os.path.join(tmp, n + ".html"); open(f, "w").write(S[n])
            pg.goto("file://" + f); pg.wait_for_timeout(600)
            pg.screenshot(path=os.path.join(OUT, n + (".png" if v else ".jpg")), **({} if v else {"type": "jpeg", "quality": 90}))
            pg.close()
        b.close()
    print("ok", len(names))
