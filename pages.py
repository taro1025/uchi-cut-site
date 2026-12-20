"""公開ページの本文（ja と en）。build.py が読む。"""

MAIL = "rintaro.sakino@process-craft-ai.com"


def store_link(lang, app_id):
    if not app_id:
        return ""
    cc = "jp" if lang == "ja" else "us"
    label = "App Store で見る" if lang == "ja" else "View on the App Store"
    return f'<p><a class="button" href="https://apps.apple.com/{cc}/app/id{app_id}">{label}</a></p>'


def index_ja(lang, app_id):
    return f"""<section class="hero">
<img src="icon-512.png" alt="うちカットのアイコン" width="120" height="120">
<h1>うちカット</h1>
<p class="lead">前髪と子どもの髪を、線で切る iPhone アプリ</p>
{store_link(lang, app_id)}
</section>
<section>
<h2>顔の上に「ここまで」の線</h2>
<p>眉の 5mm 上・眉にかかる・目の上ぎりぎりから仕上がりを選ぶと、カメラに映った顔の上に線が出ます。顔が動いても線は付いてきます。線の少し下には「1回目はここ」の線も出るので、いきなり短くしすぎません。</p>
<h2>切ったら1枚撮って、左右の差を mm で</h2>
<p>毛先の高さを左右で比べ、「向かって右が約3mm長い」のように返します。長い方だけを切り足すので、短い方に合わせてどんどん短くなる、を防げます。</p>
<h2>自分の前髪も、子どもの髪も</h2>
<p>自分の前髪はインカメラで鏡と同じ向きに。子どもはスマホを立てて置き、「止める」で静止画にして線を見ながら切れます。音量ボタンと3秒のタイマーでも撮れます。</p>
<h2>映像は iPhone の外に出しません</h2>
<p>顔の読み取りはすべて端末の中で行います。アカウント登録もいりません。</p>
<h2>料金</h2>
<p>無料: はじめに登録した人（自分と子ども1人まで）の前髪の線（何回でも）と、左右チェック1回。<br>Pro: 左右チェックの回数無制限・人の追加・横の髪の線・記録と次に切る頃のお知らせ。年額 1,800 円（3日間の無料体験つき）か、買い切り 2,800 円。</p>
</section>
"""


def index_en(lang, app_id):
    return f"""<section class="hero">
<img src="../icon-512.png" alt="Snipline app icon" width="120" height="120">
<h1>Snipline</h1>
<p class="lead">A cut-here line for bangs and kids' hair, on your iPhone</p>
{store_link(lang, app_id)}
</section>
<section>
<h2>A line on the face</h2>
<p>Pick a finish — just above the brows, on the brows, or just above the eyes — and a line appears on the face in your camera and follows it as it moves. A second, lower line shows where to make the first, safer cut.</p>
<h2>One photo tells you which side is longer</h2>
<p>After cutting, take one photo. Snipline compares the tips on both sides and tells you, for example, "Right is about 3 mm longer", so you trim only the longer side.</p>
<h2>Your bangs or your kid's hair</h2>
<p>Use the front camera like a mirror for your own bangs. For kids, prop up your iPhone and freeze the frame to cut along the line. The volume buttons and a 3-second timer also take the photo.</p>
<h2>Everything stays on your iPhone</h2>
<p>Faces are read on the device. Nothing is uploaded, and there is no account.</p>
<h2>Pricing</h2>
<p>Free: the bangs line for the people you add at setup (you and one child), any number of times, and one left/right check.<br>Pro: unlimited checks, more people, side lines, history and reminders. Yearly with a 3-day free trial, or a one-time purchase.</p>
</section>
"""


def privacy_ja(lang, app_id):
    return f"""<h1>プライバシーポリシー</h1>
<p>最終更新日: 2026年12月21日</p>
<p>Process Craft AI（以下「私たち」）は、iPhone アプリ「うちカット」（以下「本アプリ」）での情報の扱いを次のとおり定めます。</p>
<h2>集める情報</h2>
<p>私たちは、本アプリを通じて個人を特定できる情報を集めません。本アプリにはサーバー・アカウント・広告・解析ツールがありません。</p>
<h2>カメラの映像と写真</h2>
<p>カメラの映像は、顔の上に切る線を出すことと、切ったあとの左右の差を測ることにだけ使います。顔と髪の読み取りはすべて端末の中で行い、映像や写真を端末の外へ送ることはありません。左右チェックの写真は、設定で「写真を残す」を入れたときだけ、本アプリの中に保存します。</p>
<h2>端末の中に保存するもの</h2>
<p>髪を切る人の呼び名と年齢、切った日・部位・仕上がりの位置・左右の差を、端末の中に保存します。設定の「データをすべて消す」か、本アプリを削除すると消えます。</p>
<h2>お子さまの情報</h2>
<p>本アプリは保護者が使うことを前提にしています。お子さまの呼び名・年齢・写真は端末の中だけで扱い、私たちが受け取ることはありません。</p>
<h2>購入</h2>
<p>購入の手続きは Apple が行います。私たちがお支払いの情報を受け取ることはありません。</p>
<h2>通知</h2>
<p>次に切る頃のお知らせは、端末の中で予約する通知です。外部のサービスは使いません。</p>
<h2>お問い合わせ</h2>
<p><a href="mailto:{MAIL}">{MAIL}</a></p>
"""


def privacy_en(lang, app_id):
    return f"""<h1>Privacy Policy</h1>
<p>Last updated: December 21, 2026</p>
<p>This policy explains how Process Craft AI ("we") handles information in the iPhone app Snipline ("the app").</p>
<h2>Information we collect</h2>
<p>We do not collect any personally identifiable information through the app. The app has no servers, accounts, ads or analytics.</p>
<h2>Camera and photos</h2>
<p>The camera is used only to draw the cut line on the face and to measure the left/right difference after cutting. Faces and hair are read entirely on your device, and no video or photo ever leaves it. Check photos are saved inside the app only if you turn on "Keep photos" in Settings.</p>
<h2>Data stored on your device</h2>
<p>Names and ages of the people whose hair you cut, and the date, part, finish and left/right difference of each cut, are stored on your device. They are deleted with "Delete all data" in Settings or when you delete the app.</p>
<h2>Children</h2>
<p>The app is meant to be used by parents. A child's name, age and photos stay on the device and are never sent to us.</p>
<h2>Purchases</h2>
<p>Purchases are processed by Apple. We never receive your payment information.</p>
<h2>Notifications</h2>
<p>Reminders are local notifications scheduled on your device. No outside service is used.</p>
<h2>Contact</h2>
<p><a href="mailto:{MAIL}">{MAIL}</a></p>
"""


def terms_ja(lang, app_id):
    return f"""<h1>利用規約</h1>
<p>最終更新日: 2026年12月21日</p>
<p>この規約は、Process Craft AI（以下「私たち」）が提供する iPhone アプリ「うちカット」（以下「本アプリ」）の利用条件を定めます。本アプリを使うことで、この規約に同意したものとみなします。</p>
<h2>本アプリの内容</h2>
<p>本アプリは、カメラの映像の上に切る線を出し、撮った写真から左右の毛先の差を目安として示します。mm の値は瞳の間の距離の平均などから求めた目安で、実際の長さと数 mm 違うことがあります。</p>
<h2>安全</h2>
<p>ハサミを使うときは、刃を目や顔に向けないでください。お子さまが動いたら手を止めてください。本アプリの表示を見ながら刃物を動かさず、切るときは髪と手元を見てください。</p>
<h2>うちカット Pro</h2>
<ul>
<li>年額プラン: 1,800 円（税込）を1年ごとにお支払いいただく自動更新のサブスクリプションです。はじめての方は3日間無料でお試しいただけます。</li>
<li>お支払いは、購入の確定時に Apple ID に請求されます。無料体験のあとは、終了の24時間前までに解約しない限り自動で課金されます。</li>
<li>更新日の24時間前までに解約しない限り、同じ期間・同じ価格で自動更新されます。</li>
<li>解約と管理は、iPhone の「設定」→ 自分の名前 →「サブスクリプション」から行えます。</li>
<li>買い切り: 2,800 円（税込）の1回のお支払いで、Pro の機能をずっと使えます。</li>
<li>返金は Apple の定めに従います。</li>
</ul>
<h2>禁止すること</h2>
<p>本アプリの改変・解析・再配布、他人の権利を侵す使い方を禁じます。</p>
<h2>免責</h2>
<p>本アプリの表示をもとにした髪の仕上がり、けが、そのほかの損害について、私たちは故意または重大な過失がある場合を除き責任を負いません。</p>
<h2>規約の変更</h2>
<p>規約を変えるときは、このページでお知らせします。</p>
<h2>準拠法</h2>
<p>この規約は日本法に従います。</p>
<h2>お問い合わせ</h2>
<p><a href="mailto:{MAIL}">{MAIL}</a></p>
"""


def terms_en(lang, app_id):
    return f"""<h1>Terms of Use</h1>
<p>Last updated: December 21, 2026</p>
<p>These terms govern your use of the iPhone app Snipline ("the app") provided by Process Craft AI ("we"). By using the app you agree to these terms.</p>
<h2>What the app does</h2>
<p>The app draws a cut line over the camera image and estimates the left/right difference of hair tips from a photo. Millimeter values are estimates based on average pupil distance and may differ from the actual length by a few millimeters.</p>
<h2>Safety</h2>
<p>Never point scissors toward the eyes or face. Stop if a child moves. Do not move the blades while looking at the screen; look at the hair and your hands when cutting.</p>
<h2>Snipline Pro</h2>
<ul>
<li>Yearly plan: an auto-renewing subscription billed once a year. New subscribers can try it free for 3 days.</li>
<li>Payment is charged to your Apple ID at confirmation of purchase. After the free trial, you are charged automatically unless you cancel at least 24 hours before it ends.</li>
<li>The subscription renews automatically for the same period and price unless canceled at least 24 hours before the end of the current period.</li>
<li>You can manage and cancel it in iPhone Settings → your name → Subscriptions.</li>
<li>Lifetime: a one-time purchase that unlocks Pro permanently.</li>
<li>Refunds follow Apple's policies.</li>
</ul>
<h2>Prohibited use</h2>
<p>You may not modify, reverse engineer or redistribute the app, or use it to infringe the rights of others.</p>
<h2>Disclaimer</h2>
<p>Except in cases of intent or gross negligence, we are not liable for haircut results, injuries or other damages arising from the app's display.</p>
<h2>Changes</h2>
<p>We will post any changes to these terms on this page.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of Japan.</p>
<h2>Contact</h2>
<p><a href="mailto:{MAIL}">{MAIL}</a></p>
"""


def support_ja(lang, app_id):
    return f"""<h1>サポート</h1>
<h2>線が眉の位置とずれます</h2>
<p>前髪で眉が隠れていると、線の高さがずれることがあります。カメラの画面の「線の高さ」で 1mm ずつ直せます。直した値は人ごとに覚えます。</p>
<h2>毛先を読み取れません</h2>
<p>髪の読み取りは、対応するカメラ（インカメラは Face ID の機種、アウトカメラはレンズが2つ以上の機種）で使えます。読み取れないときは、写真の上の左右の丸を指で毛先に合わせると、差が出ます。顔の正面から明るくし、窓や照明を背にしないでください。</p>
<h2>mm はどのくらい正確ですか</h2>
<p>年齢ごとの瞳の間の距離の平均から求めた目安です。人によって数 mm 違うことがあるので、画面では「約」を付けています。左右の差は同じ写真の中で比べるので、仕上がりの位置より正確です。</p>
<h2>購入を復元したい</h2>
<p>設定 →「購入を復元」を押してください。同じ Apple ID で買ったものが戻ります。</p>
<h2>年額プランを解約したい</h2>
<p>iPhone の「設定」→ 自分の名前 →「サブスクリプション」→「うちカット Pro」から解約できます。</p>
<h2>データを消したい</h2>
<p>設定 →「データをすべて消す」で、人と記録と写真が消えます。購入は消えません。</p>
<h2>お問い合わせ</h2>
<p><a href="mailto:{MAIL}">{MAIL}</a>（2営業日以内にお返事します）</p>
"""


def support_en(lang, app_id):
    return f"""<h1>Support</h1>
<h2>The line doesn't match the brows</h2>
<p>If bangs cover the brows, the line can be off. Use "Line height" on the camera screen to move it 1 mm at a time. The adjustment is remembered for each person.</p>
<h2>Hair tips can't be read</h2>
<p>Hair detection works with supported cameras (front camera on Face ID models, rear camera on models with two or more lenses). If it can't read the tips, drag the two circles on the photo onto the tips to get the difference. Light the face from the front, not from behind.</p>
<h2>How accurate are the millimeters?</h2>
<p>They are estimates based on average pupil distance by age and may be off by a few millimeters, so the app always says "about". The left/right difference is compared within the same photo, so it is more reliable than the absolute position.</p>
<h2>Restore purchases</h2>
<p>Go to Settings → "Restore purchases". Purchases made with the same Apple ID will be restored.</p>
<h2>Cancel the yearly plan</h2>
<p>iPhone Settings → your name → Subscriptions → Snipline Pro.</p>
<h2>Delete data</h2>
<p>Settings → "Delete all data" removes people, history and photos. Purchases are not affected.</p>
<h2>Contact</h2>
<p><a href="mailto:{MAIL}">{MAIL}</a> (we reply within two business days)</p>
"""


PAGES = {
    "ja": {
        "index.html": ("うちカット - 前髪と子どもの髪を線で切る iPhone アプリ",
                       "うちカットは、カメラに映った顔の上に「ここまで」の線を引いたまま髪を切れる iPhone アプリ。切ったあとに1枚撮ると、左右の毛先の差を mm で返します。", index_ja),
        "support.html": ("うちカット - サポート", "うちカットのよくある質問と問い合わせ先。", support_ja),
        "privacy.html": ("うちカット - プライバシーポリシー", "うちカットのプライバシーポリシー。映像は端末の外に送らず、個人を特定できる情報は集めません。", privacy_ja),
        "terms.html": ("うちカット - 利用規約", "うちカットの利用規約とうちカット Pro の購入の条件。", terms_ja),
    },
    "en": {
        "index.html": ("Snipline - Home Haircut Guide for bangs and kids' hair",
                       "Snipline draws a cut-here line on the face in your iPhone camera, then tells you in millimeters which side is longer after you cut.", index_en),
        "support.html": ("Snipline - Support", "Frequently asked questions and contact for Snipline.", support_en),
        "privacy.html": ("Snipline - Privacy Policy", "Snipline privacy policy. Video never leaves your device and no personal data is collected.", privacy_en),
        "terms.html": ("Snipline - Terms of Use", "Snipline terms of use and Snipline Pro purchase terms.", terms_en),
    },
}
