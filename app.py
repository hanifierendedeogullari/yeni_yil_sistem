import base64
import json
import os
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Happy New Year, My Love!",
    page_icon="💌",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ==========================================
# 1. KİŞİSELLEŞTİRME ALANI (BURAYI DÜZENLE)
# ==========================================

INTRO_TITLE = "Happy Newyear\nMy Love!"
INTRO_TEXT = (
    "Bunu açmadan önce, benim için ne kadar çok şey ifade ettiğini ve "
    "hayatımda olduğun için ne kadar minnettar olduğumu hatırlatmak istedim. "
    "Yeni yıla girerken yüzünde küçük bir tebessüm oluşturması umuduyla "
    "bunu çok büyük bir sevgiyle hazırladım.\n\n"
    "En sevdiğim insan olduğun ve her günümü bu kadar özel kıldığın için "
    "teşekkür ederim. Umarım bunu en az benim seni sevdiğim kadar seversin."
)

# WRAPPED SAYFASI VERİLERİ
WRAPPED_DATA = {
    "together_label": "BEEN TOGETHER FOR",
    "together_value": "20 Ay,12 gün",  # Örn: "46 months" yerine kendi sürenizi yazın
    "memory_label": "BEST CORE MEMORY TOGETHER",
    "memory_value": "zincirleri kırıp bara gittiğimiz gün",
    "phrase_label": "SOMETHING I KNOW I'M GONNA WANNA SAY ALL THE TIME NOW",
    "phrase_value": "\"İyi ki hayatımdasın.\"",
    "show_label": "OUR COMFORT SHOW",
    "show_value": "Big5",
    "soundtracks": [
        {"title": "Loser", "artist": "Tame İmpala", "color": "#8b1e24"},
        {"title": "Blond", "artist": "Frank Ocean", "color": "#2b2b2b"},
        {"title": "Starboy", "artist": "The Weeknd", "color": "#1a3c6e"},
    ],
}

# HIGHLIGHTS FOTOĞRAFLARI (images/ klasörüne attığın dosya adlarını yaz)
HIGHLIGHTS = [
    {
        "file": "foto1.jpg",
        "caption": "Birlikte en sevdiğim anlardan biri.",
    },
    {
        "file": "foto2.jpg",
        "caption": "Bana o gün sürpriz yaptığın an.",
    },
    {
        "file": "foto3.jpg",
        "caption": "Gülüşünün her şeyi güzelleştirdiği o gün.",
    },
    {
        "file": "foto4.jpg",
        "caption": "Unutamadığım bir diğer güzel anımız.",
    },
    {
        "file": "foto5.jpg",
        "caption": "Hayattaki enerjini her zaman tutacağım o nokta.",
    },
]

# BUCKET LIST MADDELERİ (İşaretlenenler kullanıcının tarayıcısında kaydedilir)
BUCKET_LIST = [
    "Ev yapımı yemeklerle piknik yapmak",
    "Plansız bir hafta sonu kaçamağı yapmak",
    "Sıfırdan birlikte akşam yemeği hazırlamak",
    "İlk buluşmamızı yeniden canlandırmak",
    "Birbirimize  vintage kombin seçmek",
    "Birlikte denize gidip bira çerez yapmak",
    "Boyama çizme dinleme atölyeleri düzenlemek",
    "Birlikte pinahni şebnem ferah ve moti konserine gitmek",
    "Gece geç saatte araba yolculuğuna çıkmak",
    "Şık bir şekilde sushicide baş başa yemek yemek",
]

# SON SAYFA: İNGİLİZCE BAŞLIK + LANA DEL REY - RADIO + TÜRKÇE MEKTUP
LETTER_HEADING = "Happy New year, My love!"
LETTER_SUBTITLE = "play the song and read the letter"
YOUTUBE_VIDEO_ID = "o7e4IfE0ScI"  # Lana Del Rey - Radio (Official Audio)
LETTER_TEXT = """Yeni yılın kutlu olsun sevgilim. Geçen bu yıla dönüp baktığımda, o yılı seninle geçirmiş olduğum için kendimi çok şanslı hissediyorum. Aramızdaki mesafeye rağmen, kendini bana yakın ve derinden seviliyor hissettirmenin bir yolunu her zaman buluyorsun. Benim güvenli limanım, konuşmaktan en çok keyif aldığım insan ve her günümün en tatlı parçası olduğun için teşekkür ederim.

2027'ye adım atarken en büyük dileğim, seninle daha da fazla anı biriktirmek. Gece geç saatlerdeki daha çok sohbetimizi, paylaştığımız yeni şarkıları ve birlikte yaşayacağımız tüm o küçük anları sabırsızlıkla bekliyorum. Bu yeni yıl ne getirirse getirsin, her şeyle seninle yan yana yüzleşeceğim için çok mutluyum.

Ayrıca bu yıl başardığın her şeyle çok gurur duyuyorum ve yapacağın her şeyde senin en büyük destekçin olarak hep burada olacağım. İyi günlerimizde de zor günlerimizde de seni tüm kalbimle sevmeye devam edeceğime söz veriyorum. Daha parlak bir yıla ve her gün sana yeniden aşık olmaya... Seni çok seviyorum.

Sevgiyle, Eren"""


# ==========================================
# 2. YARDIMCI FONKSİYON (GÖRSELLERİ YÜKLEME)
# ==========================================
def img_to_data_uri(path: str) -> str:
    if os.path.exists(path):
        ext = os.path.splitext(path)[1].lower().replace(".", "")
        if ext == "jpg":
            ext = "jpeg"
        with open(path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode("utf-8")
        return f"data:image/{ext};base64,{b64}"
    # Fotoğraf henüz eklenmediyse şık bir yer tutucu (placeholder) SVG döner
    name = os.path.basename(path)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="600" height="450">
        <rect width="100%" height="100%" fill="#3e0b10"/>
        <text x="50%" y="46%" dominant-baseline="middle" text-anchor="middle" fill="#fcead2" font-family="sans-serif" font-size="24">Fotoğraf Alanı</text>
        <text x="50%" y="56%" dominant-baseline="middle" text-anchor="middle" fill="#e0b8b8" font-family="monospace" font-size="16">{name}</text>
    </svg>'''
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("utf-8")


highlights_payload = [
    {"src": img_to_data_uri(item["file"]), "caption": item["caption"]}
    for item in HIGHLIGHTS
]

config_json = json.dumps(
    {
        "introTitle": INTRO_TITLE,
        "introText": INTRO_TEXT,
        "wrapped": WRAPPED_DATA,
        "highlights": highlights_payload,
        "bucketList": BUCKET_LIST,
        "letterHeading": LETTER_HEADING,
        "letterSubtitle": LETTER_SUBTITLE,
        "youtubeVideoId": YOUTUBE_VIDEO_ID,
        "letterText": LETTER_TEXT,
    },
    ensure_ascii=False,
)

# Streamlit kenar boşluklarını temizle
st.markdown(
    """
    <style>
        #MainMenu, footer, header {visibility: hidden;}
        .block-container {padding: 0 !important; margin: 0 !important; max-width: 100% !important;}
        iframe {display: block; border: none;}
    </style>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# 3. HTML / CSS / JS TASARIM VE ANİMASYONLAR
# ==========================================
html_code = f"""
<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@400;700&family=Fredoka:wght@600;700&family=Lobster+Two:ital,wght@0,700;1,700&display=swap" rel="stylesheet">
<style>
  :root {{
    --bg: #5c1118;
    --bg-dark: #430a10;
    --cream: #fcead2;
    --maroon: #6e151d;
    --maroon-dark: #4f0c12;
  }}

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}

  body {{
    font-family: 'Courier Prime', monospace;
    background: radial-gradient(circle at 50% 25%, #731820 0%, var(--bg) 55%, var(--bg-dark) 100%);
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    overflow-x: hidden;
    color: var(--maroon);
    position: relative;
    padding: 20px 12px 40px;
  }}

  /* Arka plan bokeh ışıkları */
  .bokeh {{
    position: fixed;
    border-radius: 50%;
    background: rgba(255, 224, 194, 0.06);
    pointer-events: none;
    animation: floatBokeh 10s infinite ease-in-out alternate;
  }}
  @keyframes floatBokeh {{
    from {{ transform: translateY(0px) scale(1); }}
    to {{ transform: translateY(-25px) scale(1.1); }}
  }}

  /* Üst yazıcı / bilet slotu */
  .slot-bar {{
    width: min(360px, 90vw);
    height: 14px;
    background: #2f070b;
    border-radius: 10px;
    box-shadow: inset 0 4px 8px rgba(0,0,0,0.6), 0 1px 0 rgba(255,255,255,0.12);
    margin-bottom: -8px;
    z-index: 10;
    transition: opacity 0.4s ease;
  }}

  /* Tırtıklı bilet kartı */
  .ticket {{
    width: min(370px, 94vw);
    background: var(--cream);
    padding: 34px 24px 30px;
    position: relative;
    box-shadow: 0 22px 45px rgba(0, 0, 0, 0.45);
    --r: 8px;
    clip-path: polygon(
      0% 2%, 3% 0%, 6% 2%, 9% 0%, 12% 2%, 15% 0%, 18% 2%, 21% 0%, 24% 2%, 27% 0%, 30% 2%, 33% 0%, 36% 2%, 39% 0%, 42% 2%, 45% 0%, 48% 2%, 51% 0%, 54% 2%, 57% 0%, 60% 2%, 63% 0%, 66% 2%, 69% 0%, 72% 2%, 75% 0%, 78% 2%, 81% 0%, 84% 2%, 87% 0%, 90% 2%, 93% 0%, 96% 2%, 100% 0%,
      98% 4%, 100% 8%, 98% 12%, 100% 16%, 98% 20%, 100% 24%, 98% 28%, 100% 32%, 98% 36%, 100% 40%, 98% 44%, 100% 48%, 98% 52%, 100% 56%, 98% 60%, 100% 64%, 98% 68%, 100% 72%, 98% 76%, 100% 80%, 98% 84%, 100% 88%, 98% 92%, 100% 96%, 100% 100%,
      96% 98%, 93% 100%, 90% 98%, 87% 100%, 84% 98%, 81% 100%, 78% 98%, 75% 100%, 72% 98%, 69% 100%, 66% 98%, 63% 100%, 60% 98%, 57% 100%, 54% 98%, 51% 100%, 48% 98%, 45% 100%, 42% 98%, 39% 100%, 36% 98%, 33% 100%, 30% 98%, 27% 100%, 24% 98%, 21% 100%, 18% 98%, 15% 100%, 12% 98%, 9% 100%, 6% 98%, 3% 100%, 0% 98%,
      2% 94%, 0% 90%, 2% 86%, 0% 82%, 2% 78%, 0% 74%, 2% 70%, 0% 66%, 2% 62%, 0% 58%, 2% 54%, 0% 50%, 2% 46%, 0% 42%, 2% 38%, 0% 34%, 2% 30%, 0% 26%, 2% 22%, 0% 18%, 2% 14%, 0% 10%, 2% 6%
    );
    animation: printOut 0.85s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }}

  @keyframes printOut {{
    from {{ opacity: 0; transform: translateY(-40px) scaleY(0.85); }}
    to {{ opacity: 1; transform: translateY(0) scaleY(1); }}
  }}

  .fade-in {{
    animation: fadeIn 0.45s ease forwards;
  }}
  @keyframes fadeIn {{
    from {{ opacity: 0; transform: translateY(10px); }}
    to {{ opacity: 1; transform: translateY(0); }}
  }}

  .screen {{ display: none; text-align: center; }}
  .screen.active {{ display: block; }}

  .script-title {{
    font-family: 'Lobster Two', cursive;
    font-style: italic;
    font-size: 2.35rem;
    line-height: 1.05;
    color: var(--maroon);
    margin-bottom: 10px;
  }}

  .subtitle {{
    font-size: 0.72rem;
    letter-spacing: 0.5px;
    margin-bottom: 16px;
    opacity: 0.85;
  }}

  /* Giriş Ekranı */
  .big-cover {{
    font-family: 'Lobster Two', cursive;
    font-style: italic;
    font-size: 3.6rem;
    line-height: 0.95;
    margin: 34px 0 28px;
    color: var(--maroon);
  }}
  .sparkle {{ font-size: 1.4rem; display: block; margin-bottom: 6px; }}

  .intro-body {{
    font-size: 0.8rem;
    line-height: 1.55;
    text-align: center;
    white-space: pre-line;
    margin: 14px 4px 18px;
  }}

  /* GIFTS 2027 Menüsü */
  .gifts-heading {{
    font-family: 'Fredoka', sans-serif;
    font-size: 2.9rem;
    font-weight: 700;
    letter-spacing: 2px;
    line-height: 1;
  }}
  .gifts-sub {{
    font-family: 'Lobster Two', cursive;
    font-style: italic;
    font-size: 1rem;
    margin: 2px 0 20px;
  }}
  .grid-2027 {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
    padding: 0 8px 10px;
  }}
  .tile {{
    background: linear-gradient(145deg, #871c25, #5a1017);
    color: var(--cream);
    border: none;
    border-radius: 16px;
    height: 118px;
    font-family: 'Fredoka', sans-serif;
    font-size: 4rem;
    font-weight: 700;
    cursor: pointer;
    box-shadow: 0 8px 0 #3d090d, 0 12px 18px rgba(0,0,0,0.28);
    transition: transform 0.14s ease, box-shadow 0.14s ease;
    position: relative;
  }}
  .tile:hover {{ transform: translateY(-3px); }}
  .tile:active {{ transform: translateY(5px); box-shadow: 0 3px 0 #3d090d; }}
  .tile span.hint {{
    display: block;
    font-family: 'Courier Prime', monospace;
    font-size: 0.62rem;
    letter-spacing: 0.6px;
    font-weight: 400;
    opacity: 0.85;
    margin-top: -10px;
  }}

  /* Wrapped Kartları */
  .stats-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-bottom: 12px;
  }}
  .stat-card {{
    background: #fff7eb;
    border: 2px solid var(--maroon);
    border-radius: 10px;
    overflow: hidden;
  }}
  .stat-head {{
    background: var(--maroon);
    color: var(--cream);
    font-size: 0.56rem;
    font-weight: 700;
    padding: 6px 4px;
    letter-spacing: 0.4px;
  }}
  .stat-val {{
    padding: 16px 8px;
    font-size: 0.82rem;
    font-weight: 700;
  }}
  .soundtrack-box {{
    background: var(--maroon);
    color: var(--cream);
    border-radius: 10px;
    padding: 10px 8px 12px;
  }}
  .soundtrack-title {{
    font-size: 0.6rem;
    font-weight: 700;
    margin-bottom: 8px;
    letter-spacing: 0.4px;
  }}
  .albums {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 6px;
  }}
  .album {{
    background: rgba(255,255,255,0.08);
    border-radius: 6px;
    padding: 6px 4px;
  }}
  .album-art {{
    height: 62px;
    border-radius: 4px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'Fredoka', sans-serif;
    font-size: 0.7rem;
    color: #fff;
    margin-bottom: 4px;
  }}
  .album-artist {{ font-size: 0.55rem; opacity: 0.9; }}

  /* Highlights Karuseli */
  .carousel-wrap {{
    position: relative;
    background: var(--maroon);
    padding: 10px 10px 14px;
    border-radius: 6px;
    margin: 8px 0 12px;
  }}
  .carousel-img {{
    width: 100%;
    height: 225px;
    object-fit: cover;
    border-radius: 4px;
    display: block;
    transition: opacity 0.35s ease;
  }}
  .carousel-caption {{
    color: var(--cream);
    font-size: 0.72rem;
    margin-top: 10px;
    min-height: 30px;
    line-height: 1.35;
  }}
  .nav-arrow {{
    position: absolute;
    top: 44%;
    transform: translateY(-50%);
    width: 30px;
    height: 30px;
    border-radius: 50%;
    border: none;
    background: rgba(67,10,16,0.88);
    color: var(--cream);
    font-size: 1rem;
    cursor: pointer;
    box-shadow: 0 3px 8px rgba(0,0,0,0.35);
  }}
  .nav-arrow.left {{ left: -12px; }}
  .nav-arrow.right {{ right: -12px; }}
  .dots {{
    display: flex;
    justify-content: center;
    gap: 6px;
    margin-top: 6px;
  }}
  .dot {{
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: rgba(110, 21, 29, 0.3);
    cursor: pointer;
    transition: background 0.2s;
  }}
  .dot.active {{ background: var(--maroon); }}

  /* Bucket List */
  .bucket-list {{
    display: flex;
    flex-direction: column;
    gap: 7px;
    text-align: left;
    margin-top: 8px;
  }}
  .bucket-item {{
    background: var(--maroon);
    color: var(--cream);
    padding: 8px 10px;
    border-radius: 20px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 0.67rem;
    gap: 8px;
    transition: opacity 0.25s, transform 0.2s;
  }}
  .bucket-item.done span.text {{
    text-decoration: line-through;
    opacity: 0.65;
  }}
  .bucket-actions {{
    display: flex;
    gap: 4px;
    flex-shrink: 0;
  }}
  .b-btn {{
    width: 20px;
    height: 20px;
    border-radius: 50%;
    border: none;
    cursor: pointer;
    font-size: 0.7rem;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }}
  .b-btn.check {{ background: var(--cream); color: var(--maroon); }}
  .b-btn.clear {{ background: rgba(252,234,210,0.22); color: var(--cream); }}

  /* Mektup & Müzik Sayfası */
  .player-card {{
    background: var(--maroon);
    border-radius: 10px;
    padding: 8px;
    margin: 6px 0 14px;
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .player-card iframe {{
    width: 100%;
    height: 118px;
    border-radius: 6px;
    background: #1a0406;
  }}
  .letter-box {{
    font-size: 0.72rem;
    line-height: 1.52;
    text-align: left;
    white-space: pre-wrap;
    min-height: 210px;
    color: var(--maroon);
  }}
  .cursor {{
    display: inline-block;
    width: 2px;
    height: 0.9em;
    background: var(--maroon);
    vertical-align: middle;
    animation: blink 0.8s infinite;
  }}
  @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0; }} }}

  /* Alt Yıldız Düğmesi (Ana Menüye Dönüş) */
  .star-btn {{
    margin-top: 18px;
    width: 44px;
    height: 44px;
    border-radius: 50%;
    border: none;
    background: var(--cream);
    color: var(--maroon);
    font-size: 1.35rem;
    cursor: pointer;
    box-shadow: 0 6px 14px rgba(0,0,0,0.35);
    transition: transform 0.2s ease;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }}
  .star-btn:hover {{ transform: scale(1.1) rotate(12deg); }}
</style>
</head>
<body>
  <div class="bokeh" style="width:120px;height:120px;top:8%;left:8%;"></div>
  <div class="bokeh" style="width:80px;height:80px;top:65%;right:10%;animation-delay:2s;"></div>
  <div class="bokeh" style="width:140px;height:140px;bottom:5%;left:18%;animation-delay:4s;"></div>

  <div class="slot-bar" id="slotBar"></div>

  <div class="ticket" id="ticketCard">
    <!-- 1. KAPAK (HAPPY NEW YEAR) -->
    <div class="screen active" id="screen-cover">
      <div class="big-cover">
        <span class="sparkle">✦</span>
        happy<br/>new<br/>year
      </div>
      <div class="subtitle">açmak için aşağıdaki yıldıza dokun</div>
    </div>

    <!-- 2. GİRİŞ NOTU -->
    <div class="screen" id="screen-intro">
      <div class="script-title" id="introTitle"></div>
      <div class="intro-body" id="introBody"></div>
    </div>

    <!-- 3. GIFTS 2027 MENÜSÜ -->
    <div class="screen" id="screen-gifts">
      <div class="gifts-heading">GIFTS</div>
      <div class="gifts-sub">nothing new, still you</div>
      <div class="grid-2027">
        <button class="tile" onclick="goTo('wrapped')">2<span class="hint">Wrapped</span></button>
        <button class="tile" onclick="goTo('highlights')">0<span class="hint">Highlights</span></button>
        <button class="tile" onclick="goTo('bucket')">2<span class="hint">Bucket List</span></button>
        <button class="tile" onclick="goTo('letter')">7<span class="hint">Letter</span></button>
      </div>
    </div>

    <!-- 4. WRAPPED -->
    <div class="screen" id="screen-wrapped">
      <div class="script-title">Wrapped</div>
      <div class="subtitle">— A little Recap and Stats of Last Year —</div>
      <div class="stats-grid" id="statsGrid"></div>
      <div class="soundtrack-box">
        <div class="soundtrack-title">OUR TOP THREE SOUNDTRACK OF THE YEAR 2026</div>
        <div class="albums" id="albumsGrid"></div>
      </div>
    </div>

    <!-- 5. HIGHLIGHTS -->
    <div class="screen" id="screen-highlights">
      <div class="script-title">Highlights</div>
      <div class="subtitle">— my favorite photos from 2026 —</div>
      <div class="carousel-wrap">
        <button class="nav-arrow left" onclick="moveSlide(-1)">‹</button>
        <img id="slideImg" class="carousel-img" src="" alt="Highlight" />
        <button class="nav-arrow right" onclick="moveSlide(1)">›</button>
        <div class="carousel-caption" id="slideCaption"></div>
      </div>
      <div class="dots" id="slideDots"></div>
    </div>

    <!-- 6. BUCKET LIST -->
    <div class="screen" id="screen-bucket">
      <div class="script-title">Bucket list</div>
      <div class="subtitle">— Our shared goals this New Year —</div>
      <div class="bucket-list" id="bucketContainer"></div>
    </div>

    <!-- 7. MEKTUP + LANA DEL REY (RADIO) -->
    <div class="screen" id="screen-letter">
      <div class="script-title" style="font-size:1.85rem;" id="letterHeading"></div>
      <div class="subtitle" id="letterSubtitle"></div>
      <div class="player-card" id="playerWrap"></div>
      <div class="letter-box" id="letterBox"></div>
    </div>
  </div>

  <button class="star-btn" id="mainStarBtn" onclick="onStarClick()" title="İleri / Menü">★</button>

<script>
  const DATA = {config_json};
  let currentScreen = 'cover';
  let slideIndex = 0;
  let typingTimer = null;

  // Başlangıç verilerini doldur
  document.getElementById('introTitle').innerHTML = DATA.introTitle.replace(/\\n/g, '<br/>');
  document.getElementById('introBody').textContent = DATA.introText;
  document.getElementById('letterHeading').textContent = DATA.letterHeading;
  document.getElementById('letterSubtitle').textContent = DATA.letterSubtitle;

  // Wrapped verilerini oluştur
  const w = DATA.wrapped;
  document.getElementById('statsGrid').innerHTML = `
    <div class="stat-card"><div class="stat-head">${{w.together_label}}</div><div class="stat-val">${{w.together_value}}</div></div>
    <div class="stat-card"><div class="stat-head">${{w.memory_label}}</div><div class="stat-val">${{w.memory_value}}</div></div>
    <div class="stat-card"><div class="stat-head">${{w.phrase_label}}</div><div class="stat-val">${{w.phrase_value}}</div></div>
    <div class="stat-card"><div class="stat-head">${{w.show_label}}</div><div class="stat-val">${{w.show_value}}</div></div>
  `;
  document.getElementById('albumsGrid').innerHTML = w.soundtracks.map(s => `
    <div class="album">
      <div class="album-art" style="background:${{s.color}};">${{s.title}}</div>
      <div class="album-artist">${{s.artist}}</div>
    </div>
  `).join('');

  // Highlights
  function renderSlide() {{
    const item = DATA.highlights[slideIndex];
    const img = document.getElementById('slideImg');
    img.style.opacity = 0;
    setTimeout(() => {{
      img.src = item.src;
      img.style.opacity = 1;
    }}, 140);
    document.getElementById('slideCaption').textContent = item.caption;
    document.getElementById('slideDots').innerHTML = DATA.highlights.map((_, i) =>
      `<div class="dot ${{i === slideIndex ? 'active' : ''}}" onclick="setSlide(${{i}})"></div>`
    ).join('');
  }}
  function moveSlide(step) {{
    slideIndex = (slideIndex + step + DATA.highlights.length) % DATA.highlights.length;
    renderSlide();
  }}
  function setSlide(i) {{ slideIndex = i; renderSlide(); }}
  renderSlide();

  // Bucket List (localStorage ile işaretlenenler kaydedilir)
  const STORAGE_KEY = 'newyear_bucket_done_v1';
  let doneMap = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{{}}');

  function renderBucket() {{
    const el = document.getElementById('bucketContainer');
    el.innerHTML = DATA.bucketList.map((text, idx) => {{
      const isDone = !!doneMap[idx];
      return `
        <div class="bucket-item ${{isDone ? 'done' : ''}}">
          <span class="text">${{text}}</span>
          <div class="bucket-actions">
            <button class="b-btn check" onclick="toggleBucket(${{idx}}, true)" title="Tamamlandı">✓</button>
            <button class="b-btn clear" onclick="toggleBucket(${{idx}}, false)" title="Geri Al">×</button>
          </div>
        </div>
      `;
    }}).join('');
  }}
  function toggleBucket(idx, val) {{
    doneMap[idx] = val;
    localStorage.setItem(STORAGE_KEY, JSON.stringify(doneMap));
    renderBucket();
  }}
  renderBucket();

// Daktilo efekti + Müzik Başlatma
  function startLetter() {{
    const wrap = document.getElementById('playerWrap');
    if (wrap) wrap.innerHTML = '';
    const box = document.getElementById('letterBox');
    box.innerHTML = '';
    if (typingTimer) clearInterval(typingTimer);
    let i = 0;
    const text = DATA.letterText;
    typingTimer = setInterval(() => {{
      if (i < text.length) {{
        box.textContent = text.slice(0, i + 1);
        const cur = document.createElement('span');
        cur.className = 'cursor';
        box.appendChild(cur);
        box.scrollTop = box.scrollHeight;
        i++;
      }} else {{
        clearInterval(typingTimer);
        box.textContent = text;
      }}
    }}, 34);
  }}

  function stopLetter() {{
    if (typingTimer) clearInterval(typingTimer);
    const wrap = document.getElementById('playerWrap');
    if (wrap) wrap.innerHTML = '';
  }}
  function goTo(screen) {{
    document.querySelectorAll('.screen').forEach(s => s.classList.remove('active', 'fade-in'));
    const target = document.getElementById('screen-' + screen);
    target.classList.add('active', 'fade-in');
    if (currentScreen === 'letter' && screen !== 'letter') stopLetter();
    currentScreen = screen;
    document.getElementById('slotBar').style.opacity = (screen === 'cover' || screen === 'intro') ? '1' : '0';
    if (screen === 'letter') startLetter();
  }}

  function onStarClick() {{
    if (currentScreen === 'cover') goTo('intro');
    else if (currentScreen === 'intro') goTo('gifts');
    else goTo('gifts');
  }}
</script>
</body>
</html>
"""
if os.path.exists("radio.mp3"):
    with open("radio.mp3", "rb") as audio_file:
        st.audio(audio_file.read(), format="audio/mpeg")

components.html(html_code, height=840, scrolling=True)
