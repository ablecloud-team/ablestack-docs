"""Save the public Diplo navigation, search routes, and articles for migration checks."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlsplit
from urllib.request import Request, urlopen

from lxml import html

DIPLO = 'https://docs.ablecloud.io/4.0%20Diplo/'
LATEST = 'https://docs.ablecloud.io/latest/'
QUICK = '/admin-guide/mold/quick-guide-mold/'


def fetch(url):
    request = Request(url, headers={'User-Agent': 'ABLESTACK-docs-local-migration/1.0'})
    for attempt in range(3):
        try:
            with urlopen(request, timeout=20) as response:
                return response.read()
        except OSError:
            if attempt == 2:
                raise


def label(element):
    return ' '.join(element.text_content().split())


def tree(entry):
    nav_label = entry.find('label')
    if nav_label is not None:
        return {'label': label(nav_label), 'items': [tree(child) for child in entry.xpath('./nav/ul/li')]}
    link, = entry.xpath('./a[@href]')
    route = unquote(urlsplit(urljoin(DIPLO, link.get('href'))).path).removeprefix('/4.0 Diplo')
    return {'label': label(link), 'path': route}


def flatten(items, parents=()):
    for item in items:
        if 'items' in item:
            yield from flatten(item['items'], (*parents, item['label']))
        else:
            yield {**item, 'parents': list(parents) or ['시스템 운영']}


def archive(destination):
    root = html.fromstring(fetch(DIPLO))
    admin, = root.xpath('//label[normalize-space(.)="관리 가이드"]/parent::li')
    menu = [tree(item) for item in admin.getparent().xpath('./li')]
    sections = {item['label']: item.get('items', [item]) for item in menu}
    entries = {'/': {'path': '/', 'label': '환영합니다', 'parents': ['홈'], 'section': '홈'}}
    for name, items in sections.items():
        if name == '환영합니다':
            continue
        for item in flatten(items, () if name == '관리 가이드' else (name,)):
            entries[item['path']] = {**item, 'section': name}
    entries[QUICK] = {**entries[QUICK], 'parents': ['Mold 가이드'], 'section': '관리 가이드'}

    index = json.loads(fetch(urljoin(DIPLO, 'search/search_index.json')))['docs']
    for result in index:
        path, sep, _ = result['location'].partition('#')
        path = '/' + unquote(path).lstrip('/')
        if sep or path in entries:
            continue
        group = {'architecture':'아키텍처', 'getting-started':'시작하기', 'setup':'시작하기', 'userGuide':'레퍼런스 가이드', 'reference':'레퍼런스 가이드', 'administration':'관리 가이드', 'admin-guide':'관리 가이드'}.get(path.split('/')[1], '보충 문서')
        entries[path] = {'path': path, 'label': result['title'], 'parents': [group], 'section': group, 'unlisted': True}

    def save(task):
        version, base, route = task
        relative = route.strip('/')
        target = destination/version/(relative + '.html' if relative else 'index.html')
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            target.write_bytes(fetch(urljoin(base, quote(route.lstrip('/'), safe='/'))))
        article, = html.parse(str(target)).xpath('//article')
        return bool(article.xpath('.//a[@href="index.pdf"]'))

    with ThreadPoolExecutor(max_workers=12) as pool:
        tasks = ((version, base, route) for version, base in [('pages', DIPLO), ('latest', LATEST)] for route in entries)
        pdf_links = list(pool.map(save, tasks))
    for entry, has_pdf in zip(entries.values(), pdf_links):
        entry['published_pdf'] = has_pdf
    (destination/'navigation.json').write_text(json.dumps({'sections': sections, 'pages': list(entries.values())}, ensure_ascii=False, indent=2)+'\n')
    print(f'{len(entries)} guide URLs in each version; {sum(bool(entry.get("unlisted")) for entry in entries.values())} searchable outside the navigation; {sum(pdf_links)} existing PDF links')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    args.destination.mkdir(parents=True, exist_ok=True)
    archive(args.destination)
