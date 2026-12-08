import assert from 'node:assert/strict';
import {readdir, readFile, stat} from 'node:fs/promises';
import {join} from 'node:path';
import {parse} from 'parse5';
import {adminDirectory, adminPages, allPages, catalog, currentPath, directories, legacyPath} from './catalog.mjs';
import {builtSite, previewOrigin, project} from './guide-paths.mjs';
import {launchBrowser} from './browser.mjs';

const origin = process.env.DOCS_PREVIEW_URL ?? previewOrigin;
const url = path => new URL(path, origin);
const captures = JSON.parse(await readFile(join(project, 'src/captures.json'), 'utf8'));
const noPDF = process.argv.includes('--html-only');
const adminOnly = process.argv.includes('--admin');
const pages = adminOnly ? adminPages : allPages;

function inspectArticle(html) {
  const ids = [];
  const links = [];
  let found = false;

  function visit(node, insideArticle = false) {
    const inside = insideArticle || node.tagName === 'article';
    if (node.tagName === 'article') found = true;
    if (inside) {
      for (const {name, value} of node.attrs ?? []) {
        if (name === 'id') ids.push(value);
        if (node.tagName === 'a' && name === 'href') links.push(value);
      }
    }
    for (const child of node.childNodes ?? []) visit(child, inside);
  }

  visit(parse(html));
  return {found, ids, links};
}

async function checkPage({path, anchors}) {
  const [primary, alias] = await Promise.all([fetch(url(currentPath(path))), fetch(url(legacyPath(path)))]);
  assert.equal(primary.status, 200, currentPath(path));
  assert.equal(alias.status, 200, legacyPath(path));
  const html = await primary.text();
  assert.doesNotMatch(html, /powerflex/i, path);
  const article = inspectArticle(html);
  assert.ok(article.found && article.links.some(href => href.includes('index.pdf')), `${path}: rendered article or PDF link missing`);
  const {ids} = article;
  for (const anchor of anchors) assert.equal(ids.filter(id => id === anchor).length, 1, `${path}#${anchor}`);
  assert.ok((await alias.text()).includes(`location.replace(${JSON.stringify(url(currentPath(path)).pathname)} + location.search + location.hash)`), `${path}: alias drops path or fragment`);
  for (const base of noPDF ? [] : [currentPath(path), legacyPath(path)]) {
    const pdf = await fetch(url(`${base}index.pdf`), {headers: {Range: 'bytes=0-4'}});
    assert.ok(pdf.ok && pdf.headers.get('content-type')?.includes('application/pdf'), `${base}index.pdf HTTP ${pdf.status}`);
    const contents = pdf.body.getReader();
    const {value} = await contents.read();
    await contents.cancel();
    assert.equal(Buffer.from(value ?? []).subarray(0, 5).toString(), '%PDF-', `${base}index.pdf`);
  }
  return article;
}

const articles = new Map();
for (let start = 0; start < pages.length; start += 12) {
  const group = pages.slice(start, start + 12);
  const results = await Promise.all(group.map(checkPage));
  group.forEach(({path}, index) => articles.set(currentPath(path), results[index]));
}
console.log(`${pages.length * 2} HTTP routes · ${pages.reduce((sum, page) => sum + page.anchors.length, 0)} existing anchors${noPDF ? '' : ` · ${pages.length * 2} PDF URLs`}`);
for (const asset of catalog.assets) await stat(join(builtSite, asset.startsWith('downloads/') ? asset : `guide-assets/${asset}`));
for (const asset of catalog.externalAssets) await stat(join(builtSite, asset));
for (const capture of Object.values(captures)) await stat(join(builtSite, 'img', 'admin-captures', capture.file));
console.log(`${catalog.assets.length} original assets · ${Object.keys(captures).length} recaptured guides`);

if (!adminOnly) {
  for (const path of directories.map(currentPath)) {
    articles.set(path, inspectArticle(await readFile(join(builtSite, path, 'index.html'), 'utf8')));
  }
  const htmlFiles = await readdir(join(builtSite, 'latest'), {recursive: true});
  const builtRoutes = htmlFiles.filter(file => /(?:^|[/\\])index\.html$/.test(file))
    .map(file => currentPath('/' + file.slice(0, -'index.html'.length).replaceAll('\\', '/')));
  assert.deepEqual(builtRoutes.sort(), [...articles.keys()].sort(), 'Every published document must be in the catalog or a section landing page');

  const failures = [];
  const verifiedFiles = new Map();
  let count = 0;
  for (const [path, {links}] of articles) {
    for (const href of links) {
      const target = new URL(href, url(path));
      if (target.origin !== url('/').origin) continue;
      const pathname = decodeURIComponent(target.pathname);
      const route = pathname === '/' ? '/latest/' : pathname.replace(/^\/4\.0 Diplo(?=\/)/, '/latest').replace(/\/index\.html$/, '/');
      const article = articles.get(route.endsWith('/') ? route : `${route}/`);
      count++;
      if (article) {
        if (target.hash && !article.ids.includes(decodeURIComponent(target.hash.slice(1)))) {
          failures.push(`${path} -> ${href} (missing anchor)`);
        }
        continue;
      }
      if (noPDF && pathname.endsWith('/index.pdf') && articles.has(route.slice(0, -'index.pdf'.length))) continue;
      if (!verifiedFiles.has(pathname)) {
        verifiedFiles.set(pathname, stat(join(builtSite, pathname)).then(file => file.isFile(), () => false));
      }
      if (!await verifiedFiles.get(pathname)) failures.push(`${path} -> ${href} (missing target)`);
    }
  }
  assert.equal(failures.length, 0, failures.slice(0, 20).join('\n'));
  console.log(`${count} internal article links and their destination anchors checked`);

  for (const path of ['/architecture/book-of-powerflex/', ...['cube', 'glue', 'mold', 'overview', 'pfmp', 'wall'].map(product => `/getting-started/install-guide-powerflex-${product}/`)]) {
    for (const prefix of [currentPath(path), legacyPath(path)]) {
      for (const retired of [prefix, `${prefix}index.pdf`]) {
        assert.equal((await fetch(url(retired))).status, 404, retired);
      }
    }
  }
}

const browser = await launchBrowser();
try {
  const page = await browser.newPage({viewport: {width: 1440, height: 1000}});
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  const admin = ['Cube 가이드', 'Mold 가이드', 'Glue 가이드', 'Wall 가이드', 'Genie 가이드', '시스템 운영'].map(name => adminPages.find(entry => entry.parents[0] === name));
  const otherRoutes = ['/', '/architecture/network-architecture/', '/getting-started/getting-started-overview/', '/userGuide/vms/windows-guide-prepare-vm/', '/releaseNote/release-cerato/', '/troubleshooting/troubleshooting/', '/administration/glue/account&role-guide/', '/userGuide/using-domain/using-domain-guide copy/'];
  const samples = adminOnly ? admin : [...admin, ...otherRoutes.map(route => catalog.pages[route])];
  for (const entry of samples) {
    const hash = entry.anchors.at(-1) ?? '';
    await page.goto(url(`${legacyPath(entry.path)}?from=verification#${hash}`).href);
    await page.waitForURL(url(`${currentPath(entry.path)}?from=verification#${hash}`).href);
    if (hash) assert.equal(await page.locator(`[id=${JSON.stringify(hash)}]`).count(), 1, entry.path);
    assert.equal(await page.locator('article h1').count(), 1);
    const image = page.locator('article img').first();
    if (await image.count()) await image.evaluate(img => { img.loading = 'eager'; return img.decode(); });
  }
  const queries = [
    ['가상머신', /가상머신/], ['디스크 오퍼링', /디스크/], ['템플릿', /템플릿/],
    ['스냅샷', /스냅샷/], ['물리디스크', /물리디스크/], ['시스템점검', /시스템점검|시스템 점검/],
    ['가상머신용 네트워크', /네트워크/], ['경고', /경고/],
  ];
  if (!adminOnly) queries.push(
    ['호스트 아키텍처', /호스트 아키텍처/, '/architecture/'],
    ['구성 확인', /구성 확인/, '/getting-started/'],
    ['가상머신 볼륨 사용', /가상머신 볼륨 사용/, '/userGuide/'],
    ['Cerato', /Cerato|릴리즈 노트/, '/releaseNote/'],
    ['문제유형', /문제유형|문제해결/, '/troubleshooting/'],
  );
  await page.goto(url(currentPath(adminOnly ? adminDirectory : '/')).href);
  if (!adminOnly) {
    await page.goto(url('/latest/architecture/network-architecture/index.html#__tabbed_1_2').href);
    assert.equal(new URL(page.url()).pathname, '/latest/architecture/network-architecture/');
    assert.equal(new URL(page.url()).hash, '#__tabbed_1_2');
    assert.equal(await page.locator('details#__tabbed_1_2 > summary').innerText(), '외부연결용 라우터');
    await page.goto(url(currentPath('/')).href);
    const tabs = await page.locator('article .docs-directory a').evaluateAll(links => links.map(link => link.pathname));
    assert.deepEqual(tabs, directories.map(currentPath));
    for (const path of directories) {
      await page.goto(url(currentPath(path)).href);
      assert.ok(await page.locator('article h1').isVisible(), path);
      assert.ok(await page.locator('article a[href^="/latest/"]').count() > 0, path);
    }
  }
  for (const [query, title, prefix] of queries) {
    await page.getByRole('button', {name: '문서 검색', exact: true}).click();
    const dialog = page.getByRole('dialog');
    await dialog.getByRole('searchbox').fill(query);
    const links = dialog.getByRole('link', {name: title});
    const hit = (prefix ? links.and(dialog.locator(`a[href^="/latest${prefix}"]`)) : links).first();
    await hit.waitFor({state: 'visible', timeout: 8000});
    assert.match(await hit.getAttribute('href'), /^\/latest\//);
    await hit.click();
    await dialog.waitFor({state: 'hidden'});
  }
  if (!adminOnly) {
    await page.getByRole('button', {name: '문서 검색', exact: true}).click();
    const dialog = page.getByRole('dialog');
    await dialog.getByRole('searchbox').fill('"PowerFlex"');
    await dialog.getByText('검색 결과가 없습니다.', {exact: true}).waitFor();
    await dialog.getByRole('button', {name: '검색 닫기'}).click();
    await dialog.waitFor({state: 'hidden'});
  }
  await page.setViewportSize({width: 390, height: 844});
  for (const path of [...(adminOnly ? [adminDirectory] : directories).map(currentPath), ...samples.map(entry => currentPath(entry.path))]) {
    await page.goto(url(path).href);
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), `${path}: mobile overflow`);
  }
  assert.deepEqual(errors, []);
  console.log(`${queries.length} Korean searches and result navigation · ${samples.length} live compatible redirects · mobile widths checked`);
} finally {
  await browser.close();
}
