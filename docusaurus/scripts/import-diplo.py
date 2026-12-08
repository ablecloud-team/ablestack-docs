"""Import the saved Diplo articles as editable MDX."""

import argparse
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
SECTION_SIDEBARS = {'아키텍처': 'architecture', '시작하기': 'gettingStarted', '관리 가이드': 'admin', '레퍼런스 가이드': 'reference', '릴리즈노트': 'releases', '지식베이스': 'knowledge'}
EXTERNAL_IMAGES = {
    'https://github.com/ablecloud-team/ablestack-cloud/assets/34114265/d0c5a9de-f3a5-4d2b-aea9-75b47ddf4354': '/guide-assets/external/pcs-ha-resource-1.png',
    'https://github.com/ablecloud-team/ablestack-cloud/assets/34114265/bfc7ca5c-ee3f-4d7c-8018-f31508ab18ad': '/guide-assets/external/pcs-ha-resource-2.png',
}
TAGS = set('a br center code dd details div dl dt em h1 h2 h3 h4 h5 h6 hr img li ol p pre span strong summary sup table tbody td th thead tr ul'.split())


def retired(route):
    return 'powerflex' in route.casefold()


def active_navigation(items):
    active = []
    for item in items:
        if 'items' in item:
            children = active_navigation(item['items'])
            if children:
                active.append({**item, 'items': children})
        elif not retired(item['path']):
            active.append(item)
    return active


def quote_js(value):
    return json.dumps(value, ensure_ascii=False)


def text(value):
    value = (value or '').replace('Dell의 PowerFlex, ', '')
    clean = re.sub(r'\s+', ' ', value or '') if '\n' in (value or '') else value or ''
    return entities.escape(clean, quote=False).replace('{', '&#123;').replace('}', '&#125;')


def heading(value):
    return re.sub(r'([\\`*_\[\]#!$])', r'\\\1', text(value.strip()))


def tag(element):
    return element.tag if isinstance(element.tag, str) else ''


def route_component(path):
    path = unquote(path)
    path = re.sub(r'^/(?:4\.0 Diplo|latest)(?=/|$)', '', path)
    return path.removesuffix('index.html') or '/'


class Article:
    def __init__(self, route, known, assets):
        self.route = route
        self.known = known
        self.assets = assets

    def asset_url(self, asset):
        self.assets.add(asset)
        return ('/' if asset.startswith('downloads/') else '/guide-assets/') + quote(asset, safe='/')

    def url(self, value):
        if value.startswith('#'):
            return value
        if value in EXTERNAL_IMAGES:
            return EXTERNAL_IMAGES[value]
        absolute = urljoin(BASE + quote(self.route, safe='/'), value)
        url = urlsplit(absolute)
        if url.scheme not in ('http', 'https', 'mailto', 'tel'):
            return ''
        if url.netloc != 'docs.ablecloud.io':
            return absolute
        path = route_component(url.path)
        if path == '/assets/images/install-powerflex-ipmi-timezone.png':
            path = '/assets/images/install-ipmi-timezone.png'
        if path.startswith(('/assets/', '/downloads/')) and (ROOT.parent/'docs'/path.lstrip('/')).is_file():
            return self.asset_url(path.lstrip('/'))
        route = '/'.join(component.strip() for component in path.removesuffix('index.pdf').split('/')).rstrip('/') + '/'
        if route.startswith('/vms/') and '/userGuide' + route in self.known:
            route = '/userGuide' + route
        if route in self.known:
            if path.endswith('/index.pdf'):
                route += 'index.pdf'
            return '/latest' + quote(route, safe='/') + (f'?{url.query}' if url.query else '') + (f'#{url.fragment}' if url.fragment else '')
        return absolute

    def inline(self, value):
        value = value or ''
        parts = []
        tail = 0
        for match in re.finditer(r'!\[([^\]\n]*)\]\(([^)\n]+)\)(?:[ \t]*\{[^{}\n]*\})?', value):
            alt, target = match.groups()
            # A literal Markdown fragment in an HTML block uses the source file as its base.
            absolute = urljoin(BASE + quote(self.route.rstrip('/'), safe='/') + '.md', target.strip())
            url = self.url(absolute)
            if not url.startswith('/guide-assets/'):
                raise ValueError(f'Raw Markdown image could not be restored: {self.route} {url}')
            parts.extend((text(value[tail:match.start()]), f'<AdminImage src={{{quote_js(url)}}} alt={{{quote_js(alt)}}} />'))
            tail = match.end()
        parts.append(text(value[tail:]))
        return ''.join(parts)

    def contents(self, element):
        return self.inline(element.text) + ''.join(self.element(child) + self.inline(child.tail) for child in element)

    def tabs(self, el):
        radios = el.xpath('./input[@id]')
        labels = {label.get('for'): label for label in el.xpath('./div[contains(@class, "tabbed-labels")]/label')}
        blocks = el.xpath('./div[contains(@class, "tabbed-content")]/div[contains(@class, "tabbed-block")]')
        sections = []
        for control, block in zip(radios, blocks, strict=True):
            anchor = control.get('id')
            expanded = ' open' if 'checked' in control.attrib else ''
            sections.append(f'<details id={{{quote_js(anchor)}}}{expanded}><summary>{self.contents(labels[anchor])}</summary>{self.contents(block)}</details>')
        return '<div className="guide-tabs">' + ''.join(sections) + '</div>'

    def element(self, el):
        kind = tag(el)
        classes = set((el.get('class') or '').split())
        if not kind or kind in ('style', 'script', 'svg') or classes.intersection({'headerlink', 'md-content__button', 'twemoji'}):
            return ''
        if kind == 'li' and el.text_content().strip() == 'Dell PowerFlex':
            return ''
        if 'tabbed-set' in classes:
            return self.tabs(el)
        if kind not in TAGS:
            return self.contents(el)
        if kind == 'a' and 'glightbox' in classes:
            image = el.find('img')
            if image is not None:
                url = self.url(image.get('src'))
                if not url.startswith('/guide-assets/'):
                    raise ValueError(f'Image asset outside the sources: {self.route} {url}')
                return f'<AdminImage src={{{quote_js(url)}}} alt={{{quote_js(image.get("alt") or "")}}} />'
        if kind == 'pre':
            return '<pre><code>{' + quote_js(el.text_content()) + '}</code></pre>'
        if kind == 'code':
            return '<code>{' + quote_js(el.text_content()) + '}</code>'
        if kind == 'h1':
            kind = 'h2'
        if kind == 'center':
            kind = 'div'
            el.set('align', 'center')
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
        if kind == 'details' and 'open' in el.attrib:
            attr += ' open'
        if kind in ('br', 'hr', 'img'):
            return f'<{kind}{attr} />'
        body = self.contents(el)
        if kind == 'table' and any(tag(child) == 'tr' for child in el):
            body = '<tbody>' + body + '</tbody>'
        if kind in ('p', 'ul', 'ol', 'div') and not body.strip() and 'id' not in attributes:
            return ''
        return f'<{kind}{attr}>{body}</{kind}>'

    def convert(self, article, title, h1, item):
        section = item.get('section', '관리 가이드')
        sidebar = SECTION_SIDEBARS.get(section)
        frontmatter = [
            '---', f'title: {quote_js(title)}', f'slug: {self.route.rstrip("/") or "/"}',
            'hide_title: true', 'toc_max_heading_level: 3',
        ]
        if item.get('unlisted') and sidebar:
            frontmatter.append(f'displayed_sidebar: {sidebar}')
        anchor = h1.get('id', '') if h1 is not None else ''
        output = [*frontmatter, '---', '']
        if self.route == '/':
            output.extend([
                "import {DocsHome, SectionCards} from '@site/src/components/DocsDirectory';",
                "import {AdminImage} from '@site/src/components/AdminGuide';", '',
                f'<DocsHome anchor={{{quote_js(anchor)}}} />', '', '<SectionCards />', '',
            ])
        else:
            components = 'AdminGuideIntro, AdminImage, CurrentCapture' if section == '관리 가이드' else 'AdminGuideIntro, AdminImage'
            section_prop = f' section={{{quote_js(section)}}}' if section != '관리 가이드' else ''
            output.extend([
                f"import {{{components}}} from '@site/src/components/AdminGuide';", '',
                f'<AdminGuideIntro title={{{quote_js(title)}}} product={{{quote_js(item["parents"][0])}}} anchor={{{quote_js(anchor)}}}{section_prop} />', '',
            ])
            if section == '관리 가이드':
                output.extend([f'<CurrentCapture route={{{quote_js(self.route)}}} />', ''])
        for child in article:
            if child is h1 or (self.route == '/' and child.xpath('./a[contains(@class, "md-button")]')):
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
    pages = [item for item in source['pages'] if not retired(item['path'])]
    known = {item['path'] for item in pages}
    assets = set()
    entries = {}
    for item in pages:
        path = item['path']
        filename = Path(path.strip('/') + '.html' if path != '/' else 'index.html')
        root, = html.parse(str(input_dir/'pages'/filename)).xpath('//article')
        latest, = html.parse(str(input_dir/'latest'/filename)).xpath('//article')
        anchors = sorted(set(root.xpath('.//@id')) | set(latest.xpath('.//@id')))
        first = next((element for element in root if tag(element) not in ('a', 'span', '')), None)
        h1 = first if first is not None and tag(first) == 'h1' else None
        title = ' '.join(h1.text_content().removesuffix('¶').split()) if h1 is not None else item['label']
        if path == '/':
            title = 'ABLESTACK 문서'
        source_id = 'quick-guide-mold' if path == QUICK_GUIDE else filename.with_suffix('').as_posix()
        entries[path] = {**item, 'title': title, 'id': source_id, 'anchors': anchors}
        if path != QUICK_GUIDE:
            target = destination/'docs'/(source_id + '.mdx')
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(Article(path, known, assets).convert(root, title, h1, item), encoding='utf8')
    sections = {name: active_navigation(items) for name, items in source['sections'].items()}
    data = {'sections': sections, 'pages': entries, 'assets': sorted(assets), 'externalAssets': list(EXTERNAL_IMAGES.values())}
    (destination/'catalog.json').write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf8')
    print(f'{len(entries)} articles, {sum(len(item["anchors"]) for item in entries.values())} legacy anchors, {len(assets)} source assets')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path, help='Directory with navigation.json and pages/latest HTML trees')
    parser.add_argument('--destination', type=Path, required=True, help='Directory for generated files; use a temporary directory to compare against edited sources')
    args = parser.parse_args()
    process(args.archive, args.destination)
