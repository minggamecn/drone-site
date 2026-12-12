"""Check all local links, language variants, anchors and assets in the generated site."""
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree

from build import BASE, DOCS, LANGS, PAGES, url


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.ids = set()
        self.headings = 0
        source = path.read_text('utf-8')
        assert '{{' not in source, path
        self.feed(source)
        assert self.headings == 1, path

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        for name in ('href', 'src', 'poster'):
            if values.get(name):
                self.links.append(values[name])
        if 'id' in values:
            assert values['id'] not in self.ids, values['id']
            self.ids.add(values['id'])
        if tag == 'h1':
            self.headings += 1


def main():
    files = {p.relative_to(DOCS).as_posix() for p in DOCS.rglob('*') if p.is_file()}
    pages = {name: Page(DOCS / name) for name in files if name.endswith('.html')}
    expected = {BASE + url(lang, name) for lang in LANGS for name in PAGES}
    sitemap = ElementTree.parse(DOCS / 'sitemap.xml')
    assert {node.text for node in sitemap.findall('.//{*}loc')} == expected
    assert len(pages) == len(expected) + 1
    for name, page in pages.items():
        for link in page.links:
            absolute = urljoin(BASE + name, link)
            if not absolute.startswith(BASE):
                assert link.startswith(('https://', 'mailto:')), (name, link)
                continue
            parsed = urlsplit(absolute[len(BASE):])
            target = parsed.path
            if not target or target.endswith('/'):
                target += 'index.html'
            assert target in files, (name, link)
            if parsed.fragment:
                assert parsed.fragment in pages[target].ids, (name, link)
    for asset in re.findall(r'url\(([^)]+)\)', (DOCS / 'style.css').read_text('utf-8')):
        assert asset in files, asset
    print(f'Checked {len(pages)} pages, {sum(len(p.links) for p in pages.values())} references, CSS assets and sitemap.')


if __name__ == '__main__':
    main()
