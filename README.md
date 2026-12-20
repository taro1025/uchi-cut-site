# uchi-cut-site

うちカット（Snipline）の公開ページ。`python3 build.py [アイコン.png]` で ja と en/ を書き出す。本文は `pages.py`。App ID が決まったら `build.py` の `APP_ID` を入れて作り直す。

URL は https://uchicut.process-craft-ai.com/ （GitHub Pages の独自ドメイン。DNS は Route 53 の CNAME `uchicut` → `taro1025.github.io`、2026-12-21 から）。
