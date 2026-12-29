#!/usr/bin/env python3
"""根深のサイトの日本語ページと英語ページを作る。文章を直すときはこの中の T を直して `python3 作成.py`。"""
import json, pathlib

BASE = "https://nebuka.tokyo"
RESERVE = "https://omakase.in/r/ei605116"
MAP = "https://www.google.com/maps?cid=5695181767790270213"
IG = "https://www.instagram.com/nebuka_tokyo/"

T = {
 "ja": dict(
  path="", root="", other=("en/", "en", "EN"), self_label="JA",
  title="根深（ねぶか）｜六本木 野菜が主役のフレンチ・おまかせコース",
  desc="六本木駅 徒歩5分。フレンチを土台にした、野菜が主役のおまかせコース。日本全国の生産者から届く野菜とジビエを一皿に。ヴィーガン・ベジタリアンのコース、ワインとお茶のペアリングもご用意しています。",
  og_title="根深｜六本木 野菜が主役のフレンチ",
  name="根深", alt_names=["Nebuka", "ねぶか"],
  ld_desc="フレンチを土台にした、野菜が主役のおまかせコース。日本全国の生産者から届く野菜とジビエを一皿に。",
  addr=dict(addressRegion="東京都", addressLocality="港区", streetAddress="六本木6-8-28 宮﨑ビル202"),
  cuisine=["フランス料理", "野菜料理", "ヴィーガン", "ベジタリアン", "ジビエ"], price="¥22,000〜",
  menu=[("#concept", "想い", "Concept"), ("#course", "コース", "Course"), ("#space", "空間", "Space"), ("#faq", "よくある質問", "FAQ"), ("#access", "店舗のご案内", "Access"), (RESERVE, "ご予約", "Reservation")],
  tagline="野菜が主役の、フレンチ。", sub="六本木駅 徒歩5分 ・ おまかせコース ・ ヴィーガン／ベジタリアン対応",
  hero_addr="港区六本木6-8-28", reserve="ご予約",
  concept_h="「人」「素材」「料理」<br>3つの根が、深く張った一皿を。",
  concept=["スタッフ自らが生産地や猟場に足を運び、日々体験を積み重ねる。土や命の現場で感じた「手触り」を、日本の恵みとして一皿に込めています。",
           "日本全国から届く、力強く新鮮な野菜とジビエ。フランス料理を土台にしながら、素材の良さを最大限に活かした、枠に収まらない料理を、自然の力を味わえる「強くて優しい」おまかせコースとしてお愉しみいただけます。",
           "屋号の『根深』には、見た目の派手さではなく、人も、素材も、料理も、根を深く張っているもの ── そんな想いを込めました。"],
  img_dish="根深の料理", img_room="根深の店内",
  course_h="おまかせコース",
  courses=[("おまかせコース", "", "¥22,000", "その日に届いた野菜とジビエで組み立てる、根深のコースです。"),
           ("ヴィーガン／ベジタリアン おまかせコース", "tags", "¥22,000", "動物性の食材を使わずにお作りします。ご予約の際にお選びください。"),
           ("おまかせコース ＋ ワインペアリング", "", "¥37,000", "一皿ごとにワインを合わせてお出しします。"),
           ("おまかせコース ＋ ティーペアリング", "", "¥28,000", "お酒を召し上がらない方に。一皿ごとにお茶を合わせてお出しします。")],
  note="別途サービス料10%を頂戴します。季節の食材により値段が上下します。<br>21時からはアラカルトでもご利用いただけます。",
  space_h="光と影の、隠れ家。",
  space=["京都の建築家・木島徹が手掛けた、和のテイストが散りばめられた空間。光と影が織りなすコントラストが、料理をさらに引き立てます。", "都会の喧騒を忘れて、ゆっくりとお食事をお過ごしください。"],
  faq_h="よくある質問",
  faq=[("ヴィーガンやベジタリアンに対応していますか？", "はい。ヴィーガン／ベジタリアンのおまかせコース（22,000円）をご用意しています。ご予約の際にお選びください。", None),
       ("予約はどこからできますか？", "予約サイト OMAKASE（オマカセ）から承っています。", "OMAKASE（オマカセ）"),
       ("お店の入口はどこですか？", "六本木6-8-28 宮﨑ビルの2階です。建物の奥の通路を通り、エレベーターまたは階段で2階までお上がりください。", None),
       ("アラカルトでの利用はできますか？", "21時からアラカルトでもご利用いただけます。", None)],
  access_h="店舗のご案内", todo="確認中",
  info=[("店名", "根深（ねぶか／Nebuka）"),
        ("所在地", f'東京都港区六本木6-8-28 宮﨑ビル 2階（202）<br><a href="{MAP}" target="_blank" rel="noopener">Google マップで見る<span class="ext">↗</span></a>'),
        ("最寄駅", "東京メトロ日比谷線・都営大江戸線「六本木駅」より徒歩5分"),
        ("営業時間", '17:30〜23:00<br>21:00〜 アラカルト営業'),
        ("定休日", "火曜・水曜"),
        ("ご予約", f'<a href="{RESERVE}" target="_blank" rel="noopener">OMAKASE（オマカセ）<span class="ext">↗</span></a>'),
        ("Instagram", f'<a href="{IG}" target="_blank" rel="noopener">@nebuka_tokyo<span class="ext">↗</span></a>')],
  reserve_h="ご予約", reserve_p="ご予約は OMAKASE（オマカセ）から承っています。", reserve_btn="予約する",
  footer="根深 ・ 東京都港区六本木6-8-28 宮﨑ビル 2階",
 ),
 "en": dict(
  path="en/", root="../", other=("../", "ja", "JA"), self_label="EN",
  title="Nebuka (根深) | Vegetable-Focused French Omakase in Roppongi, Tokyo",
  desc="A vegetable-focused, French-based omakase course in Roppongi, Tokyo. Five minutes on foot from Roppongi Station. Vegan and vegetarian courses, wine pairing and tea pairing available.",
  og_title="Nebuka | Vegetable-Focused French in Roppongi, Tokyo",
  name="Nebuka", alt_names=["根深", "Nebuka Roppongi"],
  ld_desc="A vegetable-focused, French-based omakase course in Roppongi, Tokyo, built on vegetables and game from producers across Japan.",
  addr=dict(addressRegion="Tokyo", addressLocality="Minato-ku", streetAddress="Miyazaki Bldg. 2F (202), 6-8-28 Roppongi"),
  cuisine=["French", "Vegetable-focused", "Vegan", "Vegetarian", "Game"], price="¥22,000+",
  menu=[("#concept", "Concept", ""), ("#course", "Course", ""), ("#space", "Space", ""), ("#faq", "FAQ", ""), ("#access", "Access", ""), (RESERVE, "Reservation", "")],
  tagline="French cuisine,<br>with vegetables at the center.", sub="5 min. from Roppongi Station ・ Omakase course ・ Vegan &amp; vegetarian courses",
  hero_addr="6-8-28 Roppongi, Minato-ku", reserve="Reserve",
  concept_h="People, ingredients, cuisine —<br>three roots that run deep in every dish.",
  concept=["Our team travels to the farms and hunting grounds ourselves. What we feel there, in the soil and in the presence of life, is what we put on the plate.",
           "Vegetables full of strength and game from across Japan. With French cuisine as our foundation, we cook beyond its frame to bring out the best of each ingredient, in an omakase course that is both powerful and gentle.",
           "The name Nebuka (根深) means “deeply rooted.” Not showiness, but people, ingredients and cooking whose roots run deep."],
  img_dish="A dish at Nebuka", img_room="The dining room at Nebuka",
  course_h="Omakase Course",
  courses=[("Omakase Course", "", "¥22,000", "A course built around the vegetables and game that arrived that day."),
           ("Vegan / Vegetarian Omakase Course", "tags", "¥22,000", "Prepared without animal products. Please select it when you reserve."),
           ("Omakase Course + Wine Pairing", "", "¥37,000", "A wine chosen for each dish."),
           ("Omakase Course + Tea Pairing", "", "¥28,000", "For guests who do not drink alcohol: a tea chosen for each dish.")],
  note="A 10% service charge is added. Prices may vary with seasonal ingredients.<br>À la carte is available from 9:00 pm.",
  space_h="A hideaway of light and shadow.",
  space=["Designed by Kyoto architect Toru Kijima, the room carries touches of Japanese design, and its contrast of light and shadow sets off each dish.", "Leave the noise of the city behind and take your time."],
  faq_h="Frequently Asked Questions",
  faq=[("Do you offer vegan or vegetarian courses?", "Yes. We offer a vegan / vegetarian omakase course (¥22,000). Please select it when you make your reservation.", None),
       ("How do I make a reservation?", "Reservations are taken through OMAKASE, an online reservation site.", "OMAKASE"),
       ("Where is the entrance?", "We are on the 2nd floor of Miyazaki Building, 6-8-28 Roppongi. Walk through the passage to the back of the building and take the elevator or stairs to the 2nd floor.", None),
       ("Can I order à la carte?", "Yes. À la carte is available from 9:00 pm.", None)],
  access_h="Information", todo="to be confirmed",
  info=[("Name", "Nebuka（根深）"),
        ("Address", f'Miyazaki Bldg. 2F (202), 6-8-28 Roppongi, Minato-ku, Tokyo<br><a href="{MAP}" target="_blank" rel="noopener">Open in Google Maps<span class="ext">↗</span></a>'),
        ("Station", "5 minutes on foot from Roppongi Station (Tokyo Metro Hibiya Line / Toei Oedo Line)"),
        ("Hours", '5:30 pm – 11:00 pm<br>À la carte from 9:00 pm'),
        ("Closed", "Tuesdays and Wednesdays"),
        ("Reservations", f'<a href="{RESERVE}" target="_blank" rel="noopener">OMAKASE<span class="ext">↗</span></a>'),
        ("Instagram", f'<a href="{IG}" target="_blank" rel="noopener">@nebuka_tokyo<span class="ext">↗</span></a>')],
  reserve_h="Reservations", reserve_p="Reservations are taken through OMAKASE.", reserve_btn="Reserve",
  footer="Nebuka 根深 ・ Miyazaki Bldg. 2F, 6-8-28 Roppongi, Minato-ku, Tokyo",
 ),
}

ICON_MAP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2 C8 2 5 5 5 9 c0 5 7 13 7 13 s7-8 7-13 c0-4-3-7-7-7 z"/><circle cx="12" cy="9" r="2.5"/></svg>'
ICON_IG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" ry="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="0.5" fill="currentColor" stroke="none"/></svg>'
ICON_CAL = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><line x1="3" y1="10" x2="21" y2="10"/><line x1="8" y1="3" x2="8" y2="7"/><line x1="16" y1="3" x2="16" y2="7"/></svg>'


def ld(lang, t):
    url = f"{BASE}/{t['path']}"
    shop = {"@context": "https://schema.org", "@type": "Restaurant", "name": t["name"], "alternateName": t["alt_names"],
            "description": t["ld_desc"], "url": url, "image": [f"{BASE}/images/nebuka-0{i}.jpg" for i in (1, 2, 3)],
            "address": {"@type": "PostalAddress", "addressCountry": "JP", **t["addr"]},
            "geo": {"@type": "GeoCoordinates", "latitude": 35.6601187, "longitude": 139.7321322},
            "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "17:30", "closes": "23:00"}],
            "servesCuisine": t["cuisine"], "priceRange": t["price"], "acceptsReservations": RESERVE, "hasMap": MAP,
            "sameAs": [IG, RESERVE, MAP]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, _ in t["faq"]]}
    return "\n".join(f'<script type="application/ld+json">\n{json.dumps(x, ensure_ascii=False, indent=2)}\n</script>' for x in (shop, faq))


def page(lang, t):
    r = t["root"]
    ext = lambda h: ' target="_blank" rel="noopener"' if h.startswith("http") else ""
    menu = "\n".join(f'    <li><a href="{h}"{ext(h)}>{a}' + (f'<span class="en">{b}</span>' if b else "") + "</a></li>" for h, a, b in t["menu"])
    ps = lambda xs: "\n".join(f"      <p>{x}</p>" for x in xs)
    courses = "\n".join(
        f'      <div class="course reveal"><h3>{n}' + ('<span class="tags"><span>Vegan</span><span>Vegetarian</span></span>' if tg else "") + f'</h3><div class="price">{p}</div><p>{d}</p></div>'
        for n, tg, p, d in t["courses"])
    def ans(a, link):
        return a.replace(link, f'<a href="{RESERVE}" target="_blank" rel="noopener">{link}</a>', 1) if link else a
    faq = "\n".join(
        f'      <div class="faq-item" data-open="{"true" if i == 0 else "false"}"><button class="faq-q" aria-expanded="{"true" if i == 0 else "false"}"><span>{q}</span><span class="mark"></span></button><div class="faq-a"><p>{ans(a, l)}</p></div></div>'
        for i, (q, a, l) in enumerate(t["faq"]))
    info = "\n".join(f"      <div>{k}</div><div>{v}</div>" for k, v in t["info"])
    o_href, o_lang, o_label = t["other"]
    langs = (f'<span class="active">JA</span><span class="sep">/</span><a href="{o_href}" hreflang="en" lang="en">EN</a>' if lang == "ja"
             else f'<a href="{o_href}" hreflang="ja" lang="ja">JA</a><span class="sep">/</span><span class="active">EN</span>')
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{BASE}/{t['path']}">
<link rel="alternate" hreflang="ja" href="{BASE}/">
<link rel="alternate" hreflang="en" href="{BASE}/en/">
<link rel="alternate" hreflang="x-default" href="{BASE}/">
<meta property="og:type" content="restaurant">
<meta property="og:title" content="{t['og_title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{BASE}/{t['path']}">
<meta property="og:image" content="{BASE}/images/nebuka-01.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@400;500;600&family=Cormorant+Garamond:wght@300;400;500&family=Noto+Serif+JP:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}style.css">
<noscript><style>.reveal{{opacity:1;transform:none}}.faq-a{{max-height:none;opacity:1}}.hero-slide:first-child{{opacity:1}}</style></noscript>
<!-- 検索エンジン向けの店の名札（構造化データ） -->
{ld(lang, t)}
</head>
<body>

<header><button class="menu-toggle" id="menuToggle" aria-expanded="false" aria-controls="menuPanel">Menu</button></header>
<div class="menu-overlay" id="menuOverlay"></div>
<aside class="menu-panel" id="menuPanel">
  <div class="menu-lang">{langs}</div>
  <ul>
{menu}
  </ul>
</aside>

<main>
<div class="store-hero" id="store-hero">
  <div class="store-hero-bg">
    <div class="hero-slide"><img src="{r}images/nebuka-02.jpg" alt=""></div>
    <div class="hero-slide"><img src="{r}images/nebuka-01.jpg" alt=""></div>
    <div class="hero-slide"><img src="{r}images/nebuka-03.jpg" alt=""></div>
  </div>
  <div class="store-hero-inner">
    <div class="store-num-large">Roppongi, Tokyo</div>
    <div class="store-title"><img src="{r}images/nebuka-logo.png" alt="{t['name']}"></div>
    <div class="store-title-en">Nebuka</div>
    <h1 class="store-tagline">{t['tagline']}</h1>
    <p class="store-sub">{'<i>・</i>'.join(f'<span>{x}</span>' for x in t['sub'].split(' ・ '))}</p>
    <div class="store-hero-meta">
      <a href="{MAP}" target="_blank" rel="noopener">{ICON_MAP}{t['hero_addr']}</a>
      <span class="divider-dot"></span>
      <a href="{IG}" target="_blank" rel="noopener">{ICON_IG}@nebuka_tokyo</a>
      <a class="reserve-btn" href="{RESERVE}" target="_blank" rel="noopener">{ICON_CAL}{t['reserve']}</a>
    </div>
  </div>
  <span class="scroll-cue"></span>
</div>

<section id="concept">
  <div class="reveal">
    <p class="eyebrow">Concept</p>
    <h2>{t['concept_h']}</h2>
    <div class="rule"></div>
  </div>
  <div class="body reveal">
{ps(t['concept'])}
  </div>
</section>

<div class="featured-image reveal"><img src="{r}images/nebuka-03.jpg" alt="{t['img_dish']}" loading="lazy"></div>

<section id="course" class="paper">
  <div class="reveal">
    <p class="eyebrow">Course</p>
    <h2>{t['course_h']}</h2>
    <div class="rule"></div>
  </div>
  <div class="courses">
{courses}
  </div>
  <p class="note reveal">{t['note']}</p>
</section>

<div class="featured-image reveal"><img src="{r}images/nebuka-01.jpg" alt="{t['img_room']}" loading="lazy"></div>

<section id="space">
  <div class="reveal">
    <p class="eyebrow">Space</p>
    <h2>{t['space_h']}</h2>
    <div class="rule"></div>
  </div>
  <div class="body reveal">
{ps(t['space'])}
  </div>
</section>

<span class="divider"></span>

<section id="faq">
  <div class="reveal">
    <p class="eyebrow">FAQ</p>
    <h2>{t['faq_h']}</h2>
    <div class="rule"></div>
  </div>
  <div class="faq reveal">
{faq}
  </div>
  <!-- 答えが決まったら足す質問: 個室／アレルギーや苦手な食材／お子様の利用／服装／支払い方法／貸切／記念日 -->
</section>

<section id="access" class="paper">
  <div class="reveal">
    <p class="eyebrow">Access</p>
    <h2>{t['access_h']}</h2>
    <div class="rule"></div>
  </div>
  <div class="info-table reveal">
{info}
  </div>
</section>

<div class="reserve">
  <div class="reserve-inner reveal">
    <p class="eyebrow">Reservation</p>
    <h2>{t['reserve_h']}</h2>
    <p>{t['reserve_p']}</p>
    <a class="reserve-btn-lg" href="{RESERVE}" target="_blank" rel="noopener">{t['reserve_btn']}</a>
  </div>
</div>
</main>

<footer>
  <p class="footer-tag">{t['footer']}</p>
  <p class="footer-copy"><a href="https://shimba.tokyo/" target="_blank" rel="noopener">shimba.tokyo</a></p>
</footer>

<script src="{r}site.js"></script>
</body>
</html>
"""


here = pathlib.Path(__file__).parent
for lang, t in T.items():
    out = here / t["path"] / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page(lang, t), encoding="utf-8")
    print("作った:", out)
