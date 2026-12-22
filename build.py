"""うちカットの公開ページ（ja と en）を作る。python3 build.py で index・privacy・terms・support と en/ を書き出す。
App ID が決まったら APP_ID を入れて作り直す（トップの MobileApplication と App Store のリンクが付く）。"""
import json
import pathlib
import shutil
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).parent
BASE = "https://uchicut.process-craft-ai.com/"
APP_ID = "6850670126"
MAIL = "rintaro.sakino@process-craft-ai.com"
UPDATED = "2026-12-21"

T = {
    "ja": {
        "name": "うちカット", "alt": ["Uchi Cut", "Snipline"],
        "tagline": "前髪と子どもの髪を、線で切る",
        "desc": "うちカットは、カメラに映った顔の上に「ここまで」の線を引いたまま髪を切れる iPhone アプリです。切ったあとに1枚撮ると、左右の毛先の差を mm で返します。",
        "nav": ["トップ", "サポート", "プライバシーポリシー", "利用規約"],
        "store": "App Store で見る",
    },
    "en": {
        "name": "Snipline", "alt": ["うちカット", "Snipline: Home Haircut Guide"],
        "tagline": "A cut-here line for bangs and kids' hair",
        "desc": "Snipline draws a \"cut here\" line on the face in your iPhone camera so you can trim along it. Take one photo after cutting and it tells you, in millimeters, which side is longer.",
        "nav": ["Home", "Support", "Privacy Policy", "Terms of Use"],
        "store": "View on the App Store",
    },
}

FILES = ["index.html", "support.html", "privacy.html", "terms.html"]


def url(lang, page):
    prefix = "" if lang == "ja" else "en/"
    return BASE + prefix + ("" if page == "index.html" else page)


def head(lang, page, title, description, extra=""):
    t = T[lang]
    up = "" if lang == "ja" else "../"
    other = "en" if lang == "ja" else "ja"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{url(lang, page)}">
  <link rel="alternate" hreflang="{lang}" href="{url(lang, page)}">
  <link rel="alternate" hreflang="{other}" href="{url(other, page)}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{t['name']}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{url(lang, page)}">
  <meta property="og:image" content="{BASE}icon-512.png">
  <meta name="twitter:card" content="summary">
  <link rel="icon" href="{up}favicon.ico" sizes="48x48">
  <link rel="icon" type="image/png" sizes="192x192" href="{up}icon-192.png">
  <link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
  <link rel="stylesheet" href="{up}style.css">{extra}
</head>
<body>
<header class="bar"><a class="brand" href="{up}{'' if lang == 'ja' else 'en/'}"><img src="{up}icon-192.png" alt="" width="32" height="32">{t['name']}</a>
<a class="lang" href="{url(other, page)}">{'English' if lang == 'ja' else '日本語'}</a></header>
<main>
"""


def foot(lang):
    t = T[lang]
    up = "" if lang == "ja" else "../"
    pre = "" if lang == "ja" else "en/"
    links = " ".join(f'<a href="{up}{pre}{f if f != "index.html" else ""}">{n}</a>' for f, n in zip(FILES, t["nav"]))
    return f"""</main>
<footer><nav>{links}</nav><p>© 2026 Process Craft AI</p></footer>
</body>
</html>
"""


def jsonld(lang):
    t = T[lang]
    graph = [{"@type": "WebSite", "@id": BASE + "#website", "name": t["name"], "alternateName": t["alt"],
              "url": url(lang, "index.html"), "inLanguage": lang}]
    if APP_ID:
        graph.append({"@type": "MobileApplication", "name": t["name"], "operatingSystem": "iOS",
                      "applicationCategory": "LifestyleApplication",
                      "url": f"https://apps.apple.com/{'jp' if lang == 'ja' else 'us'}/app/id{APP_ID}",
                      "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY" if lang == "ja" else "USD"}})
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)
    return f'\n  <script type="application/ld+json">\n{data}\n  </script>'


def write(lang, page, title, description, body, extra=""):
    path = ROOT / ("" if lang == "ja" else "en") / page
    path.parent.mkdir(exist_ok=True)
    path.write_text(head(lang, page, title, description, extra) + body + foot(lang), encoding="utf-8")


def icons(src):
    icon = Image.open(src).convert("RGB")
    icon.resize((192, 192), Image.LANCZOS).save(ROOT / "icon-192.png")
    icon.resize((512, 512), Image.LANCZOS).save(ROOT / "icon-512.png")
    icon.resize((180, 180), Image.LANCZOS).save(ROOT / "apple-touch-icon.png")
    icon.save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])


def sitemap():
    urls = [url(l, p) for l in ("ja", "en") for p in FILES]
    items = "\n".join(f"  <url><loc>{u}</loc><lastmod>{UPDATED}</lastmod></url>" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}\n</urlset>\n')
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")


if __name__ == "__main__":
    import pages
    icons(sys.argv[1] if len(sys.argv) > 1 else ROOT / "icon.png")
    for lang in ("ja", "en"):
        for page, (title, description, body) in pages.PAGES[lang].items():
            write(lang, page, title, description, body(lang, APP_ID), jsonld(lang) if page == "index.html" else "")
    sitemap()
