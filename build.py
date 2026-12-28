"""Build the static GitHub Pages site. Python 3.10+, no dependencies."""
from datetime import date
from html import escape
import json
from pathlib import Path
import re
import shutil
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'src'
DOCS = ROOT / 'docs'
PAGES = ('index', 'support', 'privacy', 'terms', 'delete-data', 'credits')
CONFIG = json.loads((SRC / 'site.json').read_text('utf-8'))
LANGS = json.loads((SRC / 'i18n.json').read_text('utf-8'))
BASE = CONFIG['base_url']
DATE = date.fromisoformat(CONFIG['updated'])


def render(template, values):
    return re.sub(r'{{([\w-]+)}}', lambda m: str(values[m[1]]), template)


def read(source):
    return (SRC / source).read_text('utf-8').strip()


def write(name, text):
    dest = DOCS / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding='utf-8', newline='\n')


def url(lang, page):
    return LANGS[lang]['dir'] + ('' if page == 'index' else page + '.html')


def display_date(lang):
    if lang in ('zh-Hans', 'zh-Hant'):
        return f'{DATE.year} 年 {DATE.month} 月 {DATE.day} 日'
    if lang == 'ja':
        return f'{DATE.year}年{DATE.month}月{DATE.day}日'
    if lang == 'ko':
        return f'{DATE.year}년 {DATE.month}월 {DATE.day}일'
    if lang == 'en':
        return f'{DATE:%B} {DATE.day}, {DATE.year}'
    return DATE.strftime('%d.%m.%Y' if lang == 'de' else '%d/%m/%Y')


def icon(key):
    return f'<svg class="icon" aria-hidden="true"><use href="#i-{key}"></use></svg>'


def cities(words, root):
    # Atlas positions match postcardBand() in the game. Each row has its own CSS crop.
    cards = []
    if len(words['cities']) != 12:
        raise ValueError('World Tour needs 12 cities')
    for i, (city, country, desc) in enumerate(words['cities'], 1):
        price = words['included' if i <= 3 else 'paid']
        cards.append(f'''<li>
<a class="city" href="{root}img/gate-{i}.jpg" data-price="{price}" data-note="{escape(desc)}" aria-haspopup="dialog">
  <span class="scene city-{i}"></span><span class="num">{i:02}</span>
  <span class="where"><strong>{escape(city)}</strong><span>{escape(country)}</span></span>
  {icon("diagonal")}
</a>
</li>''')
    return '\n'.join(cards)


def build_page(lang, page):
    words = LANGS[lang]
    missing = page == '404'
    root = urlsplit(BASE).path if missing else ('../' if words['dir'] else '')
    home = root + words['dir'] or './'
    anchor = '' if page == 'index' else home
    canonical = BASE + url(lang, page)
    title = 'Skyline Drone' if page == 'index' else words[page] + ' · Skyline Drone'
    heads = ['<meta name="robots" content="noindex">'] if missing else [
        f'<link rel="canonical" href="{canonical}">',
        f'<meta property="og:url" content="{canonical}">',
        f'<link rel="alternate" hreflang="x-default" href="{BASE}{url("en", page)}">'
    ]
    switches = []
    for other, labels in LANGS.items():
        if not missing:
            heads.append(f'<link rel="alternate" hreflang="{other}" href="{BASE}{url(other, page)}">')
        path = root + url(other, 'index' if missing else page) or './'
        current = ' aria-current="true"' if other == lang else ''
        switches.append(f'<a href="{path}" lang="{other}" hreflang="{other}"{current}>{labels["language"]}</a>')
    footer = []
    for name in PAGES[1:]:
        target = root + url(lang, name)
        current = ' aria-current="page"' if name == page else ''
        footer.append(f'<a href="{target}"{current}>{words[name]}</a>')
    updated = display_date(lang)
    values = {**CONFIG, **words, 'title': escape(title), 'lang': lang, 'page': page,
              'root': root, 'home': home, 'anchor': anchor, 'year': DATE.year,
              'support_link': root + url(lang, 'support'), 'blocks': '\n'.join(heads),
              'switches': ''.join(switches), 'footer': '\n'.join(footer),
              'store_notice': f'<p class="trademarks">{words["trademarks"]}</p>' if page == 'index' else '',
              'sprites': read('icons.svg'), 'display_date': updated,
              'nav_home': 'aria-current="page"' if page == 'index' else '',
              'nav_help': 'aria-current="page"' if page == 'support' else ''}
    if page == 'index':
        values['cards'] = cities(words, root)
        values['description'] = words['summary']
        values['guide_content'] = render(read(f'{lang}/guide.html'), values)
        body = read('home.html')
    else:
        summary, content = read(f'{lang}/{page}.html').split('\n', 1)
        if missing:
            # GitHub Pages serves a single 404 at any depth, including localized paths.
            links = [
                f'<li lang="{code}">{labels["404"]} · '
                f'<a href="{root}{url(code, "index")}">{labels["index"]}</a> · '
                f'<a href="{root}{url(code, "support")}">{labels["support"]}</a></li>'
                for code, labels in LANGS.items() if code != lang
            ]
            content += '\n<ul class="recovery">\n' + '\n'.join(links) + '\n</ul>'
        values['title_text'] = escape(words[page])
        values['description'] = escape(summary)
        values['article'] = render(content, values)
        values['stamp'] = '' if page in ('support', '404') else (
            f'<p class="date">{words["updated_label"]} <time datetime="{DATE.isoformat()}">{updated}</time></p>')
        body = read('article.html')
    values['content'] = render(body, values)
    html = render(read('layout.html'), values)
    write(words['dir'] + page + '.html', html + '\n')


def main():
    if not BASE.startswith('https://') or not BASE.endswith('/'):
        raise ValueError('base_url must be an HTTPS directory ending in /')
    if CONFIG['play_url'] != 'https://play.google.com/store/apps/details?id=' + CONFIG['app_id']:
        raise ValueError('Check the Google Play URL against app_id')
    if not re.fullmatch(r'https://apps\.apple\.com/app/id\d+', CONFIG['app_store_url']):
        raise ValueError('Use the App Store URL without a country code')
    urls = []
    for lang, labels in LANGS.items():
        if labels.keys() != LANGS['en'].keys() or '{city}' not in labels['alt_gate']:
            raise ValueError(f'Check translated labels and city image text for {lang}')
        for page in PAGES:
            build_page(lang, page)
            urls.append(f'  <url><loc>{BASE}{url(lang, page)}</loc></url>')
    build_page('en', '404')
    for filename in ('style.css', 'site.js'):
        shutil.copyfile(SRC / filename, DOCS / filename)
    write('.nojekyll', '')
    write('sitemap.xml', '\n'.join(['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">', *urls, '</urlset>', '']))
    print(f'Built {len(urls)} pages and a 404 in {DOCS}')


if __name__ == '__main__':
    main()
