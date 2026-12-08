"""Import the saved Diplo administration articles as editable MDX."""

import argparse
from collections import defaultdict
import html as entities
import json
from pathlib import Path
import re
from urllib.parse import quote, unquote, urljoin, urlsplit

from lxml import html

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = 'https://docs.ablecloud.io'
BASE = f'{ORIGIN}/4.0%20Diplo'
QUICK_GUIDE = '/admin-guide/mold/quick-guide-mold/'
INDEX = '/admin-guide/'
TAGS = set('a br code dd div dl dt em h1 h2 h3 h4 h5 h6 hr img li ol p pre span strong sup table tbody td th thead tr ul'.split())


def quote_js(value):
    return json.dumps(value, ensure_ascii=False)


def text(value):
    clean = re.sub(r'\s+', ' ', value or '') if '\n' in (value or '') else value or ''
    return entities.escape(clean, quote=False).replace('{', '&#123;').replace('}', '&#125;')


def heading(value):
    return re.sub(r'([\\`*_\[\]#!$])', r'\\\1', text(value.strip()))


def tag(element):
    return element.tag if isinstance(element.tag, str) else ''


def route_component(path):
    return unquote(path).removeprefix('/4.0 Diplo').removeprefix('/latest').removesuffix('index.html')


class Article:
    def __init__(self, route, known, assets):
        self.route = route
        self.known = known
        self.assets = assets

    def asset_url(self, asset):
        self.assets.add(asset)
        return '/guide-assets/' + quote(asset, safe='/')

    def url(self, value):
        if value.startswith('#'):
            return value
        absolute = urljoin(BASE + self.route, value)
        url = urlsplit(absolute)
        if url.scheme not in ('http', 'https', 'mailto', 'tel'):
            return ''
        if url.netloc != 'docs.ablecloud.io':
            return absolute
        path = route_component(url.path)
        if path.startswith('/assets/') and (ROOT.parent/'docs'/path.lstrip('/')).is_file():
            return self.asset_url(path.lstrip('/'))
        if path.removesuffix('index.pdf') in self.known:
            return '/latest' + urlsplit(quote(path, safe='/')).path + (f'?{url.query}' if url.query else '') + (f'#{url.fragment}' if url.fragment else '')
        return absolute

    def contents(self, element):
        return text(element.text) + ''.join(self.element(child) + text(child.tail) for child in element)

    def element(self, el):
        kind = tag(el)
        classes = set((el.get('class') or '').split())
        if kind not in TAGS or classes.intersection({'headerlink', 'md-content__button', 'twemoji'}):
            return ''
        if kind == 'a' and 'glightbox' in classes:
            image = el.find('img')
            if image is not None:
                url = self.url(image.get('src'))
                if not url.startswith('/guide-assets/'):
                    raise ValueError(f'Image asset outside the sources: {self.route} {url}')
                return f'<AdminImage src={{{quote_js(url)}}} alt={{{quote_js(image.get("alt") or "")}}} />'
        if kind == 'pre':
            return '<pre><code>{' + quote_js(el.text_content()) + '}</code></pre>'
        if kind == 'h1':
            kind = 'h2'
        attributes = {}
        for original, jsx in [('id', 'id'), ('title', 'title'), ('class', 'className'), ('rowspan', 'rowSpan'), ('colspan', 'colSpan'), ('alt', 'alt')]:
            if el.get(original):
                attributes[jsx] = el.get(original)
        if el.get('href'):
            attributes['href'] = self.url(el.get('href'))
        if el.get('src'):
            attributes['src'] = self.url(el.get('src'))
        if el.get('align') in ('left', 'right', 'center'):
            attributes['className'] = f'text-{el.get("align")}'
        attr = ''.join(f' {name}={{{quote_js(value)}}}' for name, value in attributes.items() if value)
        if kind in ('br', 'hr', 'img'):
            return f'<{kind}{attr} />'
        body = self.contents(el)
        if kind == 'table' and any(tag(child) == 'tr' for child in el):
            body = '<tbody>' + body + '</tbody>'
        if kind in ('p', 'ul', 'ol', 'div') and not body.strip() and 'id' not in attributes:
            return ''
        return f'<{kind}{attr}>{body}</{kind}>'

    def convert(self, article, title, h1, item):
        output = [
            '---', f'title: {quote_js(title)}', f'slug: {self.route.rstrip("/")}',
            'hide_title: true', 'toc_max_heading_level: 3', '---', '',
            "import {AdminGuideIntro, AdminImage, CurrentCapture} from '@site/src/components/AdminGuide';", '',
            f'<AdminGuideIntro title={{{quote_js(title)}}} product={{{quote_js(item["parents"][0])}}} anchor={{{quote_js(h1.get("id", "") if h1 is not None else "")}}} />', '',
            f'<CurrentCapture route={{{quote_js(self.route)}}} />', '',
        ]
        for child in article:
            if child is h1:
                continue
            kind = tag(child)
            if kind in ('h1','h2','h3','h4','h5','h6') and child.get('id'):
                level = max(2, int(kind[-1]))
                output.extend([f'{"#" * level} {heading(child.text_content().removesuffix("¶"))} {{/* #{child.get("id")} */}}', ''])
                continue
            value = self.element(child)
            if value:
                # A JSX flow block with inline formatting must have its text on the same lines as its tags.
                output.extend([re.sub(r'\n[ \t]*\n', '\n', value), ''])
        return '\n'.join(output)


def process(input_dir, destination):
    source = json.loads((input_dir/'navigation.json').read_text())
    known = {item['path'] for item in source['pages']}
    assets = set()
    entries = {}
    for item in source['pages']:
        path = item['path']
        filename = Path(path.strip('/') + '.html')
        root, = html.parse(str(input_dir/'pages'/filename)).xpath('//article')
        latest, = html.parse(str(input_dir/'latest'/filename)).xpath('//article')
        anchors = sorted(set(root.xpath('.//@id')) | set(latest.xpath('.//@id')))
        first = next((element for element in root if tag(element) not in ('a', 'span', '')), None)
        h1 = first if first is not None and tag(first) == 'h1' else None
        title = ' '.join(h1.text_content().removesuffix('¶').split()) if h1 is not None else item['label']
        source_id = 'quick-guide-mold' if path == QUICK_GUIDE else filename.with_suffix('').as_posix()
        entries[path] = {**item, 'title': title, 'id': source_id, 'anchors': anchors}
        if path != QUICK_GUIDE:
            target = destination/'docs'/(source_id + '.mdx')
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(Article(path, known, assets).convert(root, title, h1, item), encoding='utf8')
    data = {'nav': source['nav'], 'pages': entries, 'assets': sorted(assets)}
    (destination/'catalog.json').write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf8')
    print(f'{len(entries)} articles, {sum(len(item["anchors"]) for item in entries.values())} legacy anchors, {len(assets)} source assets')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path, help='Directory with navigation.json and pages/latest HTML trees')
    parser.add_argument('--destination', type=Path, required=True, help='Directory for generated files; use a temporary directory to compare against edited sources')
    args = parser.parse_args()
    process(args.archive, args.destination)
