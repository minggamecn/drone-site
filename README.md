# Skyline Drone

The public site for Skyline Drone on Android, iPhone and iPad (`com.mz.drone`). English is at the root, and Simplified Chinese is under `/zh/`. Every policy is a static HTML page that works without JavaScript. GitHub Pages serves the committed `docs/` directory on `main`.

| Page | English | 简体中文 |
| --- | --- | --- |
| Website | [Home](https://minggamecn.github.io/drone-site/) | [首页](https://minggamecn.github.io/drone-site/zh/) |
| Player support | [Support](https://minggamecn.github.io/drone-site/support.html) | [帮助与支持](https://minggamecn.github.io/drone-site/zh/support.html) |
| Privacy | [Privacy Policy](https://minggamecn.github.io/drone-site/privacy.html) | [隐私政策](https://minggamecn.github.io/drone-site/zh/privacy.html) |
| Terms | [Terms of Service](https://minggamecn.github.io/drone-site/terms.html) | [服务条款](https://minggamecn.github.io/drone-site/zh/terms.html) |
| Deletion | [Account & data deletion](https://minggamecn.github.io/drone-site/delete-data.html) | [账号与数据删除](https://minggamecn.github.io/drone-site/zh/delete-data.html) |
| Sources | [Credits](https://minggamecn.github.io/drone-site/credits.html) | [制作与鸣谢](https://minggamecn.github.io/drone-site/zh/credits.html) |

## Edit and preview

Use Python 3.10 or later. No external packages are needed to build the site.

```sh
python build.py
python check.py
python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open <http://127.0.0.1:8000/>. The error page uses the configured production path because servers can return it from any nested URL.

- `src/site.json` controls contact information, Android package ID, the policy date and the public base URL. Keep the trailing slash.
- Leave `play_url` empty before launch. Once the store listing is public, set it to `https://play.google.com/store/apps/details?id=com.mz.drone` and rebuild. Both languages will show the download link.
- Shared markup and interactions live under `src/`. Edit city text and labels in `src/i18n.json`. Edit the flight guide and articles in `src/en/` and `src/zh-Hans/`. The first line of each article is its search description.
- Rebuild and commit the sources and `docs/` together. The build preserves assets under `docs/img/`, `docs/fonts/` and `docs/flight.mp4`. The video is loaded only when requested.
- When features, SDKs or data practices change, review both language versions of the policies and update the date in `src/site.json`.

## Media

The World Tour cards use the game's original postcard atlases. Race gate views and preview footage come from the web build of Skyline Drone with the HUD hidden. The 18-second preview uses the game’s race music. The header mark follows the Android launcher icon. The [cover art](ARTWORK.md) has a separate social sharing image. Font licenses ship next to the locally hosted fonts.
