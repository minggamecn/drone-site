# Skyline Drone

The public site for Skyline Drone on Android, iPhone and iPad (`com.mz.drone`). All six pages are available in the game's nine languages. The language menu links to the same page in each language and works without JavaScript. GitHub Pages serves the committed `docs/` directory on `main`.

| Game language | Website | Support | Privacy | Terms | Deletion | Credits |
| --- | --- | --- | --- | --- | --- | --- |
| English (`en`) | [Home](https://minggamecn.github.io/drone-site/) | [Support](https://minggamecn.github.io/drone-site/support.html) | [Privacy Policy](https://minggamecn.github.io/drone-site/privacy.html) | [Terms of Service](https://minggamecn.github.io/drone-site/terms.html) | [Account & data deletion](https://minggamecn.github.io/drone-site/delete-data.html) | [Credits](https://minggamecn.github.io/drone-site/credits.html) |
| Deutsch (`de`) | [Startseite](https://minggamecn.github.io/drone-site/de/) | [Hilfe](https://minggamecn.github.io/drone-site/de/support.html) | [Datenschutzerklärung](https://minggamecn.github.io/drone-site/de/privacy.html) | [Nutzungsbedingungen](https://minggamecn.github.io/drone-site/de/terms.html) | [Konto und Daten löschen](https://minggamecn.github.io/drone-site/de/delete-data.html) | [Mitwirkende](https://minggamecn.github.io/drone-site/de/credits.html) |
| Français (`fr`) | [Accueil](https://minggamecn.github.io/drone-site/fr/) | [Assistance](https://minggamecn.github.io/drone-site/fr/support.html) | [Politique de confidentialité](https://minggamecn.github.io/drone-site/fr/privacy.html) | [Conditions d’utilisation](https://minggamecn.github.io/drone-site/fr/terms.html) | [Suppression du compte et des données](https://minggamecn.github.io/drone-site/fr/delete-data.html) | [Crédits](https://minggamecn.github.io/drone-site/fr/credits.html) |
| Español (`es`) | [Inicio](https://minggamecn.github.io/drone-site/es/) | [Ayuda](https://minggamecn.github.io/drone-site/es/support.html) | [Política de privacidad](https://minggamecn.github.io/drone-site/es/privacy.html) | [Condiciones de uso](https://minggamecn.github.io/drone-site/es/terms.html) | [Eliminar la cuenta y los datos](https://minggamecn.github.io/drone-site/es/delete-data.html) | [Créditos](https://minggamecn.github.io/drone-site/es/credits.html) |
| Português (Brasil) (`pt-BR`) | [Início](https://minggamecn.github.io/drone-site/pt-br/) | [Suporte](https://minggamecn.github.io/drone-site/pt-br/support.html) | [Política de Privacidade](https://minggamecn.github.io/drone-site/pt-br/privacy.html) | [Termos de Uso](https://minggamecn.github.io/drone-site/pt-br/terms.html) | [Exclusão de conta e dados](https://minggamecn.github.io/drone-site/pt-br/delete-data.html) | [Créditos](https://minggamecn.github.io/drone-site/pt-br/credits.html) |
| 简体中文 (`zh-CN`) | [首页](https://minggamecn.github.io/drone-site/zh/) | [帮助与支持](https://minggamecn.github.io/drone-site/zh/support.html) | [隐私政策](https://minggamecn.github.io/drone-site/zh/privacy.html) | [服务条款](https://minggamecn.github.io/drone-site/zh/terms.html) | [账号与数据删除](https://minggamecn.github.io/drone-site/zh/delete-data.html) | [制作与鸣谢](https://minggamecn.github.io/drone-site/zh/credits.html) |
| 繁體中文 (`zh-TW`) | [首頁](https://minggamecn.github.io/drone-site/zh-tw/) | [支援](https://minggamecn.github.io/drone-site/zh-tw/support.html) | [隱私權政策](https://minggamecn.github.io/drone-site/zh-tw/privacy.html) | [服務條款](https://minggamecn.github.io/drone-site/zh-tw/terms.html) | [刪除帳號與資料](https://minggamecn.github.io/drone-site/zh-tw/delete-data.html) | [製作與致謝](https://minggamecn.github.io/drone-site/zh-tw/credits.html) |
| 日本語 (`ja`) | [ホーム](https://minggamecn.github.io/drone-site/ja/) | [サポート](https://minggamecn.github.io/drone-site/ja/support.html) | [プライバシーポリシー](https://minggamecn.github.io/drone-site/ja/privacy.html) | [利用規約](https://minggamecn.github.io/drone-site/ja/terms.html) | [アカウントとデータの削除](https://minggamecn.github.io/drone-site/ja/delete-data.html) | [クレジット](https://minggamecn.github.io/drone-site/ja/credits.html) |
| 한국어 (`ko`) | [홈](https://minggamecn.github.io/drone-site/ko/) | [고객 지원](https://minggamecn.github.io/drone-site/ko/support.html) | [개인정보처리방침](https://minggamecn.github.io/drone-site/ko/privacy.html) | [이용약관](https://minggamecn.github.io/drone-site/ko/terms.html) | [계정 및 데이터 삭제](https://minggamecn.github.io/drone-site/ko/delete-data.html) | [제작진 및 출처](https://minggamecn.github.io/drone-site/ko/credits.html) |

The game uses `zh-CN` and `zh-TW` for the site's `zh-Hans` and `zh-Hant` pages. Keep the published paths in sync with `privacyPolicyUrl` in the game. Publish new language paths before releasing a game build that links to them.

## Edit and preview

Use Python 3.10 or later. No external packages are needed to build the site.

```sh
python build.py
python check.py
python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open <http://127.0.0.1:8000/>. The error page uses the configured production path because servers can return it from any nested URL.

- `src/site.json` controls contact information, Android package ID, the policy date and the public base URL. Keep the trailing slash.
- `app_store_url` and `play_url` set the download links on every home page. The App Store link leaves out the country code so Apple can open each visitor’s own storefront.
- Shared markup and interactions live under `src/`. Edit city text, labels and public directories in `src/i18n.json`. Each language key has a matching source directory, such as `src/pt-BR/`, for the flight guide and articles. The first line of each article is its search description. Use `{{root}}` for shared assets and keep `{city}` in the race gate image description.
- Rebuild and commit the sources and `docs/` together. The build preserves assets under `docs/img/`, `docs/fonts/` and `docs/flight.mp4`. The video is loaded only when requested.
- When features, SDKs or data practices change, review all language versions of the policies and update the date in `src/site.json`.

## Media

The World Tour cards use the game's original postcard atlases. Race gate views and preview footage come from the web build of Skyline Drone with the HUD hidden. The 18-second preview uses the game’s race music. The header mark follows the Android launcher icon. The [cover art](ARTWORK.md) has a separate social sharing image. The store badges in `docs/img/badges/` are the official localized artwork from [Apple](https://toolbox.marketingtools.apple.com/) and [Google Play](https://play.google.com/intl/en_us/badges/), with the transparent margin trimmed from the Google Play files. Replace them only with official files. Font licenses ship next to the locally hosted fonts.
