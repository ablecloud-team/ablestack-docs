import assert from 'node:assert/strict';
import {readFile, stat} from 'node:fs/promises';
import {join} from 'node:path';
import {adminDirectory, adminPages, catalog, currentPath, legacyPath} from './catalog.mjs';
import {builtSite, previewOrigin, project} from './guide-paths.mjs';
import {launchBrowser} from './browser.mjs';

const origin = process.env.DOCS_PREVIEW_URL ?? previewOrigin;
const url = path => new URL(path, origin);
const captures = JSON.parse(await readFile(join(project, 'src/captures.json'), 'utf8'));
const noPDF = process.argv.includes('--html-only');

async function checkPage({path, anchors}) {
  const [primary, alias] = await Promise.all([fetch(url(currentPath(path))), fetch(url(legacyPath(path)))]);
  assert.equal(primary.status, 200, currentPath(path));
  assert.equal(alias.status, 200, legacyPath(path));
  const html = await primary.text();
  const article = html.match(/<article\b[\s\S]+?<\/article>/)?.[0];
  assert.ok(article && article.includes('index.pdf'), `${path}: rendered article or PDF link missing`);
  const ids = [...article.matchAll(/\bid="([^"]+)"/g)].map(match => match[1]);
  for (const anchor of anchors) assert.equal(ids.filter(id => id === anchor).length, 1, `${path}#${anchor}`);
  assert.ok((await alias.text()).includes(`location.replace(${JSON.stringify(currentPath(path))} + location.search + location.hash)`), `${path}: alias drops path or fragment`);
  if (noPDF) return;
  for (const base of [currentPath(path), legacyPath(path)]) {
    const pdf = await fetch(url(`${base}index.pdf`), {headers: {Range: 'bytes=0-4'}});
    assert.ok(pdf.ok && pdf.headers.get('content-type')?.includes('application/pdf'), `${base}index.pdf HTTP ${pdf.status}`);
    const contents = pdf.body.getReader();
    const {value} = await contents.read();
    await contents.cancel();
    assert.equal(Buffer.from(value ?? []).subarray(0, 5).toString(), '%PDF-', `${base}index.pdf`);
  }
}

for (let start = 0; start < adminPages.length; start += 12) await Promise.all(adminPages.slice(start, start + 12).map(checkPage));
console.log(`${adminPages.length * 2} HTTP routes · ${adminPages.reduce((sum, page) => sum + page.anchors.length, 0)} existing anchors${noPDF ? '' : ` · ${adminPages.length * 2} PDF URLs`}`);
for (const asset of catalog.assets) await stat(join(builtSite, 'guide-assets', asset));
for (const capture of Object.values(captures)) await stat(join(builtSite, 'img', 'admin-captures', capture.file));
console.log(`${catalog.assets.length} original assets · ${Object.keys(captures).length} recaptured guides`);

const browser = await launchBrowser();
try {
  const page = await browser.newPage({viewport: {width: 1440, height: 1000}});
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  const section = name => adminPages.find(entry => entry.parents[0] === name);
  const samples = ['Cube 가이드', 'Mold 가이드', 'Glue 가이드', 'Wall 가이드', 'Genie 가이드', '시스템 운영'].map(section).filter(Boolean);
  for (const entry of samples) {
    const hash = entry.anchors.at(-1);
    await page.goto(url(`${legacyPath(entry.path)}?from=verification#${hash}`).href);
    await page.waitForURL(url(`${currentPath(entry.path)}?from=verification#${hash}`).href);
    assert.equal(await page.locator('article h1').count(), 1);
    const image = page.locator('article img').first();
    if (await image.count()) await image.evaluate(img => { img.loading = 'eager'; return img.decode(); });
  }
  const queries = [
    ['가상머신', /가상머신/], ['디스크 오퍼링', /디스크/], ['템플릿', /템플릿/],
    ['스냅샷', /스냅샷/], ['물리디스크', /물리디스크/], ['시스템점검', /시스템점검|시스템 점검/],
    ['가상머신용 네트워크', /네트워크/], ['경고', /경고/],
  ];
  await page.goto(url(currentPath(adminDirectory)).href);
  for (const [query, title] of queries) {
    await page.getByRole('button', {name: '문서 검색', exact: true}).click();
    const dialog = page.getByRole('dialog');
    await dialog.getByRole('searchbox').fill(query);
    const hit = dialog.getByRole('link', {name: title}).first();
    await hit.waitFor({state: 'visible', timeout: 8000});
    assert.match(await hit.getAttribute('href'), /^\/latest\//);
    await hit.click();
    await dialog.waitFor({state: 'hidden'});
  }
  await page.setViewportSize({width: 390, height: 844});
  for (const path of [currentPath(adminDirectory), ...samples.map(entry => currentPath(entry.path))]) {
    await page.goto(url(path).href);
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), `${path}: mobile overflow`);
  }
  assert.deepEqual(errors, []);
  console.log(`${queries.length} Korean searches and result navigation · ${samples.length} live compatible redirects · mobile widths checked`);
} finally {
  await browser.close();
}
