"""Builds the RideGoPH Pabili launch graphics (1080x1350) as HTML, then renders PNGs with Playwright."""
import pathlib, sys

D = pathlib.Path(__file__).parent
SRC = (D / "src").as_uri()

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@600;700;800;900&display=swap');
*{box-sizing:border-box;margin:0;padding:0}
body{background:#222}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Poppins,Inter,sans-serif;color:#fff;
   background:radial-gradient(circle at 15% 0%,#FF4B57 0%,#E0284F 42%,#A3122E 100%)}
.s.green{background:radial-gradient(circle at 15% 0%,#22C673 0%,#0F9D58 45%,#07683A 100%)}
.s.dark{background:radial-gradient(circle at 50% 42%,#5C0E1C 0%,#1C0609 55%,#0C0304 100%)}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.09) 2px,transparent 2px);background-size:36px 36px}
.brand{position:absolute;left:64px;top:56px;display:flex;align-items:center;gap:18px;font-weight:800;font-size:34px;letter-spacing:.3px}
.brand img{width:76px;height:76px;border-radius:20px;box-shadow:0 6px 20px rgba(0,0,0,.25)}
.brand small{display:block;font-weight:600;font-size:20px;opacity:.85;letter-spacing:3px}
.pill{position:absolute;right:64px;top:72px;background:#FFD84D;color:#7A0A1F;font-weight:800;font-size:24px;padding:12px 26px;border-radius:999px;letter-spacing:2px}
.green .pill{color:#064D2B}
.h{font-weight:900;line-height:1.02;letter-spacing:-1.5px}
.y{color:#FFD84D}
.sub{font-weight:600;font-size:36px;line-height:1.3;opacity:.95}
.phone{position:absolute;border-radius:48px;overflow:hidden;border:12px solid #fff;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.35)}
.phone img{width:100%;height:100%;object-fit:cover;object-position:top}
.foot{position:absolute;left:64px;right:64px;bottom:56px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:26px;opacity:.9}
.card{background:#fff;color:#1A1A1A;border-radius:32px;box-shadow:0 14px 40px rgba(0,0,0,.2)}
.chk{display:flex;gap:18px;align-items:flex-start;font-weight:700;font-size:34px;line-height:1.25;margin-bottom:26px}
.chk b{flex:none;width:52px;height:52px;border-radius:50%;background:#FFD84D;color:#7A0A1F;display:flex;align-items:center;justify-content:center;font-size:30px}
.green .chk b{color:#064D2B}
"""

def brand(pill="COMING SOON"):
    p = f'<div class="pill">{pill}</div>' if pill else ""
    return f'<div class="dots"></div><div class="brand"><img src="{SRC}/logo.png"><div>RideGoPH<small>PABILI · PASUGO</small></div></div>{p}'

def phone(img, l, t, w, h, rot=0):
    return f'<div class="phone" style="left:{l}px;top:{t}px;width:{w}px;height:{round(w*2.0)}px;transform:rotate({rot}deg)"><img src="{SRC}/{img}.png"></div>'

def checks(items):
    return "".join(f'<div class="chk"><b>✓</b><span>{i}</span></div>' for i in items)

FOOT = '<div class="foot"><span>📍 Abangan sa page na ito</span><span>#RideGoPH</span></div>'

S = {}

S[1] = ("dark", brand(None) + f"""
<div style="position:absolute;left:0;right:0;top:250px;text-align:center">
  <div style="width:330px;height:330px;margin:0 auto;border-radius:50%;background:radial-gradient(circle,#E0284F55 0%,transparent 70%);display:flex;align-items:center;justify-content:center">
    <img src="{SRC}/logo.png" style="width:220px;border-radius:52px;box-shadow:0 0 90px #E0284F"></div>
  <div class="sub" style="margin-top:56px;letter-spacing:10px;font-size:30px;opacity:.8">MAY PARATING NA BAGO…</div>
  <div class="h" style="font-size:150px;margin-top:18px">COMING<br><span class="y">SOON</span></div>
  <div class="sub" style="margin-top:44px;font-size:38px">Pagkain · Gamot · Grocery · Padala 🛵</div>
</div>
<div class="foot" style="justify-content:center;gap:14px"><span>🔔 I-follow at i-on ang notifications</span></div>""")

S[2] = ("", brand() + f"""
<div style="position:absolute;left:64px;top:210px;width:560px">
  <div class="sub y" style="font-size:30px;letter-spacing:4px;font-weight:800">ANO ANG PABILI?</div>
  <div class="h" style="font-size:82px;margin:16px 0 44px">Isulat mo ang listahan.<br><span class="y">Kami ang bibili.</span> 🛵</div>
  {checks(["Kahit anong tindahan","Rider ang mag-aabono","Bayaran pagdating: resibo + delivery fee"])}
</div>
{phone("c2", 650, 250, 380, 900, 4)}{FOOT}""")

S[3] = ("", brand() + f"""
<div style="position:absolute;left:64px;top:210px;width:580px">
  <div class="h" style="font-size:96px">May <span class="y">PASUGO</span><br>din! 📦</div>
  <div class="sub" style="margin:36px 0 44px">Walang bibilhin — padala lang. Kukunin ng rider at ihahatid kahit saan.</div>
  {checks(["📄 Dokumento","👜 Bag","📦 Package"])}
</div>
{phone("c5", 660, 260, 370, 880, -4)}{FOOT}""")

cells = [("🌧️","Umuulan"),("🩴","Naka-pambahay na"),("🤒","Masama ang pakiramdam"),("💻","Tambak ang trabaho")]
grid = "".join(f'<div class="card" style="height:330px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px"><div style="font-size:120px">{e}</div><div style="font-weight:800;font-size:34px;text-align:center;padding:0 20px">{t}</div></div>' for e,t in cells)
S[4] = ("", brand() + f"""
<div style="position:absolute;left:64px;right:64px;top:200px;text-align:center">
  <div class="h" style="font-size:70px">Yung kailangan mong<br>lumabas pero… 😩</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:48px">{grid}</div>
  <div class="h" style="font-size:70px;margin-top:56px;white-space:nowrap">I-<span class="y">PABILI</span> MO NA LANG! 🛵</div>
</div>""")

S[5] = ("green", brand("HIRING") + f"""
<div style="position:absolute;left:64px;top:200px;width:590px">
  <div class="sub y" style="font-size:32px;letter-spacing:4px;font-weight:800">RIDERS WANTED 🛵</div>
  <div class="h" style="font-size:118px;margin:10px 0 6px"><span class="y">100%</span></div>
  <div class="h" style="font-size:60px;margin-bottom:44px">ng delivery fee,<br>sa'yo ang kita*</div>
  {checks(["Walang commission","Ikaw ang may hawak ng oras mo","May map + Waze / Google Maps"])}
  <div style="font-size:22px;opacity:.85;margin-top:10px">*sa launch period</div>
</div>
{phone("r5", 680, 270, 350, 840, 4)}
<div class="foot"><span>💬 Comment "RIDER" o i-message kami</span><span>#RideGoPH</span></div>""")

stores = [("🍗","Ulam"),("💊","Gamot"),("🛒","Grocery"),("🔧","Hardware"),("🍰","Dessert")]
sc = "".join(f'<div class="card" style="width:176px;height:200px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px"><div style="font-size:84px">{e}</div><div style="font-weight:800;font-size:26px">{t}</div></div>' for e,t in stores)
S[6] = ("", brand() + f"""
<div style="position:absolute;left:64px;right:64px;top:220px;text-align:center">
  <div class="h" style="font-size:96px"><span class="y">5</span> tindahan.</div>
  <div style="display:flex;gap:16px;justify-content:center;margin:56px 0">{sc}</div>
  <div style="font-size:90px;line-height:1">⬇️</div>
  <div class="h" style="font-size:120px;margin-top:30px"><span class="y">1</span> ORDER LANG.</div>
  <div class="sub" style="margin-top:30px">Isang rider, isang hatid. Tipid sa oras at pagod.</div>
</div>""")

opts = [("A","🍔","Pagkain"),("B","💊","Gamot"),("C","🛒","Grocery"),("D","🔧","Iba pa")]
oc = "".join(f'<div class="card" style="display:flex;align-items:center;gap:28px;padding:26px 36px"><div style="width:76px;height:76px;border-radius:50%;background:#E0284F;color:#fff;font-weight:900;font-size:40px;display:flex;align-items:center;justify-content:center">{l}</div><div style="font-size:64px">{e}</div><div style="font-weight:800;font-size:46px">{t}</div></div>' for l,e,t in opts)
S[7] = ("", brand() + f"""
<div style="position:absolute;left:100px;right:100px;top:200px">
  <div class="h" style="font-size:80px;text-align:center">Ano ang <span class="y">UNA</span><br>mong ipapabili? 🤔</div>
  <div style="display:flex;flex-direction:column;gap:24px;margin-top:56px">{oc}</div>
  <div class="sub" style="text-align:center;margin-top:44px">I-comment ang sagot mo! 👇</div>
</div>""")

days = "".join(f'<div style="aspect-ratio:1;border-radius:16px;background:{"#FFD84D" if i%7 in (2,5) and i<28 else "rgba(255,255,255,.16)"};display:flex;align-items:center;justify-content:center;font-weight:900;font-size:40px;color:{"#7A0A1F" if i%7 in (2,5) and i<28 else "#fff"}">?</div>' for i in range(31))
S[8] = ("", brand() + f"""
<div style="position:absolute;left:100px;right:100px;top:200px;text-align:center">
  <div class="sub y" style="font-size:32px;letter-spacing:6px;font-weight:800">DECEMBER 2026</div>
  <div style="display:grid;grid-template-columns:repeat(7,1fr);gap:12px;margin:26px 0 50px">{days}</div>
  <div class="h" style="font-size:96px;white-space:nowrap">KAILAN KAYA?🤔</div>
  <div class="sub" style="margin-top:24px">Hulaan sa comments — may surprise 🎁<br>sa unang makakatama!</div>
</div>""")

steps = [("1","Pumili ng tindahan at isulat ang listahan"),("2","Rider ang bibili — kita mo siya live sa mapa 📍"),("3","Bayaran pagdating: resibo + fee. Tapos! ✅")]
st = "".join(f'<div style="display:flex;gap:24px;align-items:center;margin-bottom:38px"><div style="flex:none;width:92px;height:92px;border-radius:28px;background:#FFD84D;color:#7A0A1F;font-weight:900;font-size:56px;display:flex;align-items:center;justify-content:center">{n}</div><div style="font-weight:700;font-size:36px;line-height:1.25">{t}</div></div>' for n,t in steps)
S[9] = ("", brand() + f"""
<div style="position:absolute;left:64px;top:210px;width:570px">
  <div class="h" style="font-size:88px;margin-bottom:56px">Ganito<br><span class="y">kadali.</span> 👇</div>
  {st}
</div>
{phone("c1", 690, 250, 340, 900, 4)}{FOOT}""")

S[10] = ("", brand() + f"""
<div style="position:absolute;left:64px;top:210px;width:500px">
  <div class="h" style="font-size:68px">"Nasaan na<br>kaya yung<br>order ko?"</div>
  <div class="h y" style="font-size:46px;margin:30px 0 50px">Hindi mo na kailangang manghula. 📍</div>
  {checks(["Live sa mapa ang rider","Tawag o text anytime","I-rate pagkatapos"])}
</div>
{phone("c4", 650, 240, 380, 960, 4)}{FOOT}""")

S[11] = ("green", brand("LAST CALL") + f"""
<div style="position:absolute;left:64px;top:210px;width:590px">
  <div class="h" style="font-size:110px">LAST<br><span class="y">CALL</span><br>RIDERS! 🛵</div>
  <div class="sub" style="margin:30px 0 44px">Sumali na bago kami magbukas.</div>
  {checks(["May motor at lisensya","May smartphone","100% ng fee sa'yo*"])}
  <div style="font-size:22px;opacity:.85">*sa launch period</div>
</div>
{phone("r2", 680, 270, 350, 840, 4)}
<div class="foot"><span>💬 I-message kami para ma-approve</span><span>#RideGoPH</span></div>""")

S[12] = ("", brand("IT'S OFFICIAL") + f"""
<div style="position:absolute;left:0;right:0;top:220px;text-align:center">
  <div class="sub" style="letter-spacing:8px;font-size:34px">📍 UNANG BUBUKSAN SA…</div>
  <div style="font-size:190px;margin-top:30px;line-height:1">📍</div>
  <div class="h y" style="font-size:200px;line-height:.95;margin-top:10px">CARCAR<br>CITY!</div>
  <div class="card" style="display:inline-block;margin-top:56px;padding:28px 56px;font-weight:900;font-size:48px;color:#E0284F">Carcarnon, kayo ang mauuna! 🛵</div>
</div>""")

S[13] = ("", brand("MALAPIT NA") + f"""
<div style="position:absolute;left:0;right:0;top:250px;text-align:center">
  <div style="font-size:240px;line-height:1">🔥</div>
  <div class="sub" style="letter-spacing:8px;font-size:36px;margin-top:30px">KONTING-KONTI NA LANG</div>
  <div class="h" style="font-size:170px;margin-top:10px">SOON NA<br><span class="y">SOON!</span></div>
  <div class="sub" style="margin-top:40px">Carcar, ready ka na ba? 🛵 🔔 I-on ang notifications</div>
</div>""")

S[14] = ("", brand("CARCAR CITY") + f"""
<div style="position:absolute;left:64px;top:220px;width:600px">
  <div class="h" style="font-size:150px">OPEN<br><span class="y">NA!</span> 🎉</div>
  <div class="sub" style="margin:36px 0 48px">Mag-Pabili at mag-Pasugo sa Carcar simula ngayon.</div>
  {checks(["🍔 Pagkain","💊 Gamot","🛒 Grocery","📦 Padala"])}
</div>
{phone("c1", 690, 270, 340, 880, 4)}
<div class="foot"><span>👉 Order na — link sa caption</span><span>#RideGoPH</span></div>""")

S[15] = ("", brand("DAY 1") + f"""
<div style="position:absolute;left:0;right:0;top:290px;text-align:center">
  <div style="font-size:190px">🙏💙</div>
  <div class="h" style="font-size:180px;margin-top:20px">SALAMAT!</div>
  <div class="h y" style="font-size:66px;margin-top:20px">sa mga unang nag-order ngayong Day 1</div>
  <div class="sub" style="margin-top:50px">Tuloy-tuloy lang kami. Order pa rin ngayong gabi! 🛵</div>
</div>""")


def emojis_card(items, cols=2, h=230, fs=96):
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:24px">' + "".join(
        f'<div class="card" style="height:{h}px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px"><div style="font-size:{fs}px">{e}</div><div style="font-weight:800;font-size:32px;text-align:center;padding:0 16px">{t}</div></div>' for e,t in items) + '</div>'

XMAS = '<div style="position:absolute;right:40px;bottom:120px;font-size:150px;opacity:.18;transform:rotate(-12deg)">🎄</div>'

S[8] = ("", brand() + f"""
<div style="position:absolute;left:80px;right:80px;top:200px;text-align:center">
  <div class="sub y" style="font-size:32px;letter-spacing:6px;font-weight:800">CARCAR, TANONG LANG!</div>
  <div class="h" style="font-size:92px;margin:20px 0 50px">Saan ka madalas<br><span class="y">magpabili?</span> 🏪</div>
  {emojis_card([("🍛","Karinderya"),("💊","Botika"),("🛒","Grocery"),("🏪","Tindahan sa kanto")])}
  <div class="sub" style="margin-top:44px">I-tag ang paborito mong tindahan! 👇</div>
</div>""")

S[16] = ("", brand() + f"""
<div style="position:absolute;left:80px;right:80px;top:200px;text-align:center">
  <div class="sub y" style="font-size:32px;letter-spacing:6px;font-weight:800">CARCARNON, AMININ!</div>
  <div class="h" style="font-size:84px;margin:20px 0 50px">Ano ang hindi mo<br><span class="y">matanggihan?</span> 😋</div>
  {emojis_card([("🐷","Lechon"),("🥓","Chicharon"),("🍘","Ampao"),("🥮","Bocarillo")])}
  <div class="sub" style="margin-top:44px">I-comment ang sagot mo! 👇</div>
</div>""")

S[17] = ("", brand() + XMAS + f"""
<div style="position:absolute;left:64px;top:220px;width:600px">
  <div style="font-size:150px;line-height:1">🎁</div>
  <div class="h" style="font-size:80px;margin-top:20px">May regalong<br>ipapadala?</div>
  <div class="h y" style="font-size:92px;margin-top:16px">PASUGO<br>na lang!</div>
  <div class="sub" style="margin-top:36px">Kukunin ng rider, ihahatid kahit saan sa Carcar. 🛵</div>
</div>
{phone("c5", 690, 300, 340, 880, 4)}{FOOT}""")

S[18] = ("green", brand("HIRING PA RIN") + f"""
<div style="position:absolute;left:64px;top:210px;width:590px">
  <div class="h" style="font-size:92px">Dagdag kita<br>ngayong <span class="y">Pasko?</span> 🎄</div>
  <div class="sub" style="margin:30px 0 44px">Maging RideGoPH Pabili rider sa Carcar!</div>
  {checks(["100% ng fee sa'yo*","Ikaw ang may hawak ng oras","Motor + lisensya + smartphone"])}
  <div style="font-size:22px;opacity:.85">*sa launch period</div>
</div>
{phone("r5", 690, 290, 340, 840, 4)}
<div class="foot"><span>💬 Comment "RIDER" o i-message kami</span><span>#RideGoPH</span></div>""")

items = ["Hamon","Keso de bola","Spaghetti + sauce","Fruit salad","Yelo + softdrinks"]
lst = "".join(f'<div style="display:flex;gap:22px;align-items:center;font-weight:700;font-size:40px;padding:16px 0;border-bottom:2px dashed #F5C2C9"><span style="width:46px;height:46px;border:4px solid #E0284F;border-radius:10px;flex:none"></span>{t}</div>' for t in items)
S[19] = ("", brand() + XMAS + f"""
<div style="position:absolute;left:110px;right:110px;top:200px">
  <div class="h" style="font-size:96px;text-align:center">Noche Buena<br><span class="y">checklist</span> 🎄</div>
  <div class="card" style="margin-top:46px;padding:36px 52px;transform:rotate(-1.5deg)">{lst}</div>
  <div class="sub" style="text-align:center;margin-top:44px">Isulat lang — ang rider ang bibili. 🛵</div>
</div>""")

S[20] = ("", brand("SNEAK PEEK") + f"""
<div style="position:absolute;left:64px;top:220px;width:580px">
  <div class="h" style="font-size:76px">Kita mo ang<br>fee <span class="y">BAGO</span> ka<br>mag-book.💯</div>
  <div class="sub" style="margin:36px 0 44px">Walang surprise sa dulo.</div>
  {checks(["Cash muna (GCash soon)","Resibo + fee pagdating","Hanggang 5 tindahan"])}
</div>
{phone("c3", 680, 260, 350, 900, 4)}{FOOT}""")

S[21] = ("", brand() + XMAS + f"""
<div style="position:absolute;left:80px;right:80px;top:220px;text-align:center">
  <div class="h" style="font-size:80px">Busy sa paghahanda<br>sa Pasko? 😵‍💫</div>
  <div style="display:flex;gap:28px;margin-top:56px">
    <div class="card" style="flex:1;padding:44px 20px"><div style="font-size:130px">👩‍🍳</div><div style="font-weight:800;font-size:36px;margin-top:10px">Ikaw:<br>nagluluto</div></div>
    <div class="card" style="flex:1;padding:44px 20px"><div style="font-size:130px">🛵</div><div style="font-weight:800;font-size:36px;margin-top:10px">Rider:<br>pumipila sa grocery</div></div>
  </div>
  <div class="h y" style="font-size:72px;margin-top:56px">Teamwork! 🤝</div>
</div>""")

S[22] = ("", brand(None) + f"""
<div style="position:absolute;left:0;right:0;top:230px;text-align:center">
  <div style="font-size:220px;line-height:1">🎄</div>
  <div class="h" style="font-size:136px;margin-top:30px">MALIPAYONG</div>
  <div class="h y" style="font-size:190px">PASKO!</div>
  <div class="sub" style="margin-top:36px;font-size:44px">Merry Christmas, Carcar! ❤️</div>
</div>
<div class="foot" style="justify-content:center"><span>— RideGoPH Pabili 🛵</span></div>""")

S[23] = ("", brand() + f"""
<div style="position:absolute;left:80px;right:80px;top:200px;text-align:center">
  <div class="h" style="font-size:88px">Pagkatapos ng<br><span class="y">handaan…</span> 😅</div>
  <div class="sub" style="margin:24px 0 44px">Ano ang una mong kailangan?</div>
  {emojis_card([("💊","Gamot sa tiyan"),("🧊","Yelo"),("🥤","Softdrinks"),("😴","Tulog lang")])}
</div>""")

S[24] = ("dark", brand() + f"""
<div style="position:absolute;left:0;right:0;top:260px;text-align:center">
  <div style="font-size:200px;line-height:1">💊🌙</div>
  <div class="h" style="font-size:104px;margin-top:40px">Biglang kailangan<br>ng <span class="y">gamot?</span></div>
  <div class="sub" style="margin:40px auto 0;max-width:860px">Huwag nang lumabas habang masama ang pakiramdam. Ang rider ang pupunta sa botika. 🛵</div>
</div>{FOOT}""")

S[25] = ("dark", brand(None) + f"""
<div style="position:absolute;left:0;right:0;top:230px;text-align:center">
  <div style="font-size:200px;line-height:1">🎆</div>
  <div class="h" style="font-size:120px;margin-top:30px">MALIPAYONG</div>
  <div class="h y" style="font-size:150px">BAG-ONG TUIG!</div>
  <div class="sub" style="margin-top:36px;font-size:42px">Happy New Year, Carcar! 🎉</div>
</div>
<div class="foot" style="justify-content:center"><span>— RideGoPH Pabili 🛵</span></div>""")

html = "<html><head><meta charset='utf-8'><style>" + CSS + "</style></head><body>" + "".join(
    f'<div class="s {c}" id="p{n}">{b}</div>' for n, (c, b) in S.items()) + "</body></html>"
(D / "creatives.html").write_text(html)

print("html written")
