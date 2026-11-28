"""E-posta serisi şablonları. Çıktı: <out>/NN-ad.html  (değişkenler: {{ad}} {{devam_linki}} {{abonelik_iptal_linki}} {{gorsel}})"""
import sys, os
OUT = sys.argv[1] if len(sys.argv) > 1 else "mail-out"; os.makedirs(OUT, exist_ok=True)
R = "#B5121B"

def shell(title, pre, body, cta, utm):
    return f"""<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title></head>
<body style="margin:0;padding:0;background:#EFE8DC;">
<div style="display:none;max-height:0;overflow:hidden;opacity:0">{pre}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#EFE8DC;"><tr><td align="center" style="padding:24px 12px;">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px;background:#FBF7F0;border-radius:14px;overflow:hidden;font-family:Georgia,'Times New Roman',serif;color:#16181D;">
<tr><td align="center" style="padding:26px 24px 10px;"><img src="{{{{gorsel}}}}/logo.png" width="170" alt="E-Yayınevi" style="display:block;border:0;width:170px;height:auto;"></td></tr>
{body}
<tr><td align="center" style="padding:28px 24px 8px;">
 <table role="presentation" cellpadding="0" cellspacing="0"><tr><td align="center" bgcolor="{R}" style="border-radius:10px;">
  <a href="{{{{devam_linki}}}}&utm_content={utm}" style="display:inline-block;padding:16px 38px;font-family:Arial,sans-serif;font-size:18px;font-weight:bold;color:#ffffff;text-decoration:none;">{cta} →</a>
 </td></tr></table></td></tr>
<tr><td align="center" style="padding:10px 36px 26px;font-size:15px;line-height:1.6;color:#4a4038;">Bir sorun mu var? Bu e-postayı yanıtla, ekibimiz sana hemen dönsün.</td></tr>
<tr><td style="padding:18px 36px 26px;border-top:1px solid #E6DDCD;font-family:Arial,sans-serif;font-size:12px;line-height:1.6;color:#8a7f72;" align="center">
 E-Yayınevi · <a href="https://www.eyayinevi.com" style="color:#8a7f72;">eyayinevi.com</a> · <a href="https://www.instagram.com/eyayinevi" style="color:#8a7f72;">@eyayinevi</a><br>
 Bu e-postayı eyayinevi.com'a üye olduğun için aldın. <a href="{{{{abonelik_iptal_linki}}}}" style="color:#8a7f72;">E-posta almak istemiyorum</a>
</td></tr></table></td></tr></table></body></html>"""

def p(t, pad="12px 36px 4px", size=18):
    return f'<tr><td style="padding:{pad};font-size:{size}px;line-height:1.6;">{t}</td></tr>'
def h(t):
    return f'<tr><td align="center" style="padding:22px 24px 4px;font-size:28px;font-weight:bold;line-height:1.2;">{t}</td></tr>'
def img(f, alt):
    return f'<tr><td style="padding:18px 24px 6px;"><a href="{{{{devam_linki}}}}"><img src="{{{{gorsel}}}}/{f}" width="552" alt="{alt}" style="display:block;border:0;width:100%;height:auto;border-radius:10px;"></a></td></tr>'
def kutu(items):
    li = "<br>".join("✓ " + i for i in items)
    return f'<tr><td style="padding:14px 36px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F1E9DC;border-radius:10px;"><tr><td style="padding:18px 20px;font-size:15px;line-height:1.7;">{li}</td></tr></table></td></tr>'
def kapaklar(items, cols=3):
    rows = ""
    for i in range(0, len(items), cols):
        cells = "".join(f'<td width="{100//cols}%" valign="top" align="center" style="padding:8px 6px;"><img src="{{{{gorsel}}}}/c-{s}.jpg" width="160" alt="{t}" style="display:block;border:0;width:100%;max-width:160px;height:auto;border-radius:4px;"><p style="margin:8px 0 0;font-size:14px;line-height:1.4;"><b>{t}</b>{"<br><span style=color:#6a5f53>" + d + "</span>" if d else ""}</p></td>' for s, t, d in items[i:i+cols])
        rows += f"<tr>{cells}</tr>"
    return f'<tr><td style="padding:10px 24px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0">{rows}</table></td></tr>'
def adimlar(items):
    rows = "".join(f'<tr><td width="56" valign="top" style="font-size:40px;font-weight:bold;color:{R};line-height:1;padding:6px 0;">{n}</td><td style="font-size:16px;line-height:1.55;padding:6px 0 14px;"><b>{t}</b><br>{d}</td></tr>' for n, (t, d) in enumerate(items, 1))
    return f'<tr><td style="padding:14px 40px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0">{rows}</table></td></tr>'

M = {}
M["02-muteferrika-ai"] = ("Müteferrika AI ile tanış", "Kapak, karakter ve sayfalar hikâyene göre çizilsin.", "Hikâyemi çizdir", [
  p("Merhaba {{ad}},<br><br>Kitap yazmak bir şey, onu resimlemek bambaşka bir iş. Bu yüzden <b>Müteferrika AI</b>'ı geliştirdik: hikâyeni okur, kahramanlarını tanır, kapağını ve sayfalarını senin hikâyene göre çizer."),
  img("h-ai.jpg", "Müteferrika AI senin için çalışsın"),
  h('Senin yerine <span style="color:#B5121B;">ne yapar?</span>'),
  adimlar([("Hikâyeni okur", "Kahramanları, mekânları ve hikâyenin havasını çıkarır."),
           ("Kapağı tasarlar", "Kitabının ilk izlenimi, hikâyenin ruhuna uygun."),
           ("Sayfaları çizer", "Kahramanın her sayfada aynı yüzle, aynı karakterle görünür."),
           ("Son söz senin", "Beğenmediğin sayfayı yeniden çizdirir, her sayfayı sen onaylarsın.")]),
])
M["03-80-tarz"] = ("80 çizim tarzı, tek kitap: seninki", "Suluboyadan karakaleme, kitabın sana benzesin.", "Tarzımı seçeyim", [
  p("Merhaba {{ad}},<br><br>Aynı hikâye suluboyayla bambaşka, karakalemle bambaşka anlatılır. E-Yayınevi'nde kitabın için <b>80 farklı çizim tarzı</b> arasından seçim yapabilirsin."),
  img("h-tarz.jpg", "Aynı masal, 80 tarz"),
  h('Birkaç <span style="color:#B5121B;">örnek</span>'),
  kapaklar([("suluboya-masal", "Suluboya masal", ""), ("karakalem", "Karakalem", ""), ("ebru", "Ebru", ""),
            ("neon-bilimkurgu", "Neon bilimkurgu", ""), ("kece-masal", "Keçe masal", ""), ("yagli-boya", "Yağlı boya", "")]),
  p("Hangisinin sana uyduğundan emin değil misin? Birkaç tarzı dene, sayfalarını karşılaştır, sonra karar ver.", "12px 36px 0", 16),
])
M["04-kimler-icin"] = ("Her hikâye bir kitabı hak eder", "Çocuğuna masal, dedene anı kitabı, kendine roman.", "Kitabıma başlayayım", [
  p("Merhaba {{ad}},<br><br>E-Yayınevi'nde her gün farklı hikâyeler kitaba dönüşüyor. Belki senin aklındaki de bunlardan biri:"),
  img("h-kim.jpg", "Dizeler defterde değil, rafta yaşar"),
  kapaklar([("suluboya-masal", "Çocuk masalı", "Çocuğun kahraman olsun"), ("karakalem", "Anı kitabı", "Ailenin hikâyesi kalıcı olsun"),
            ("ebru", "Şiir kitabı", "Dizelerin rafta yaşasın"), ("sinematik", "Roman", "Çekmecedeki dosya kitap olsun"),
            ("tebesir-tahtasi", "Okul kitabı", "Sınıfın ortak eseri"), ("noir-roman", "Polisiye", "Katili sadece sen bil")]),
])
M["05-editor-baski"] = ("Yalnız değilsin: editörlerimiz yanında", "Editörlük, dizgi ve baskı tek yerde.", "Kitabıma devam edeyim", [
  p("Merhaba {{ad}},<br><br>Kitap çıkarmanın en zor kısmı genelde yazmak değil, sonrasıdır: düzelti, sayfa düzeni, kapak, baskı… E-Yayınevi'nde bunların hepsi tek yerde."),
  img("h-editor.jpg", "Romanın çekmecede mi?"),
  h('Senin için <span style="color:#B5121B;">neler yapıyoruz?</span>'),
  kutu(["Özel editörlerimiz metnini okur, düzeltir", "Tasarımcılarımız kapak ve sayfa düzenini yapar", "Dizgi ve baskı hazırlığı bizden", "Her sayfayı baskıdan önce sen onaylarsın", "Basılı kitap ya da e-kitap, istediğin gibi"]),
  p("Kitabınla ilgili bir danışmana sormak istediğin bir şey mi var? Bu e-postayı yanıtla, ekibimiz seninle iletişime geçsin.", "18px 36px 0", 16),
])
M["06-e-kitap"] = ("Kitabını e-kitap olarak da sat", "Yükle, yayınla, sat. Mağaza da senin.", "E-kitabımı yükleyeyim", [
  p("Merhaba {{ad}},<br><br>Biliyor muydun? E-Yayınevi'nde kitabını <b>e-kitap</b> olarak yayınlayıp satabilirsin. Kargo yok, stok yok; okurun telefonundan, tabletinden hemen okusun."),
  img("h-ekitap.jpg", "Kitabın artık cebinde de"),
  adimlar([("Yükle", "Dosyan hazırsa kitabın da hazır. Kapağını Müteferrika AI çizsin."),
           ("Yayınla", "Okurun telefonda, tablette, bilgisayarda okusun."),
           ("Sat", "Yazar sensin, mağaza da senin.")]),
])
M["07-hediye"] = ("Bu yılbaşı kimsede olmayan bir hediye", "Sevdiğin birinin hikâyesini kitap yap.", "Hediye kitabımı hazırlayayım", [
  p("Merhaba {{ad}},<br><br>Yılbaşında herkes bir şey alacak; ama kimse <b>kendi hikâyesinin yazdığı bir kitap</b> almayacak. Bu yıl farklı bir hediye düşün:"),
  img("h-hediye.jpg", "Bu akşamki masal, yarın bir kitap"),
  kutu(["Çocuğun için: adının geçtiği, kahramanı olduğu bir masal", "Annene, babana: aile anılarından bir kitap", "Sevgiline: birlikte yazdığınız hikâye", "Öğretmenine: sınıfın ortak kitabı"]),
  p("Yılbaşına yetişmesi için kitabına şimdiden başlamanı öneririz.", "18px 36px 0", 16),
])
M["08-son-hatirlatma"] = ("{{ad}}, kitabın yarım kaldı", "Kaldığın yerden devam etmek bir dakika sürer.", "Kaldığım yerden devam et", [
  p("Merhaba {{ad}},<br><br>Bir süredir görüşemedik. Hikâyen hâlâ seni bekliyor; kaldığın yerden devam etmek sadece bir dakika."),
  img("h-son.jpg", "4 adımda kitap"),
  p("Takıldığın bir yer mi oldu? Fiyat, baskı, tarz seçimi… Ne merak ediyorsan bu e-postayı yanıtla. Editörlerimizden biri sana kişisel olarak dönsün.", "18px 36px 0", 17),
])

if __name__ == "__main__":
    for k, (title, pre, cta, parts) in M.items():
        open(os.path.join(OUT, k + ".html"), "w").write(shell(title, pre, "\n".join(parts), cta, k))
    print("ok", len(M))
