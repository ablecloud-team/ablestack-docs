import assert from 'node:assert/strict';
import {launchBrowser} from './browser.mjs';
import {diploPath, guidePath, previewOrigin} from './guide-paths.mjs';

const origin = process.env.DOCS_PREVIEW_URL ?? previewOrigin;
const legacyAnchors = [
  'mold', '_1', '_2', '_3', '_4', '1', '_5', '_6', '_7', '2', '_8', '_9', '_10', '3',
  '_11', '_12', '_13', 'isolated', 'l2', '4', '_14', '_15', 'url', '5-iso', '_16',
  'iso', 'iso_1', 'iso_2', '6', '_17', '_18', '_19', '_20', '_21', '_22', '_23',
];
const browser = await launchBrowser();
try {
  const page = await browser.newPage({viewport: {width: 1440, height: 1000}});
  const clientErrors = [];
  page.on('pageerror', error => clientErrors.push(error.message));

  for (const path of [guidePath, diploPath]) {
    const url = new URL(`${path}?from=verification#_18`, origin);
    const response = await page.goto(url.href);
    assert.equal(response?.status(), 200, url.pathname);
    await page.locator('article h1#mold').waitFor();
    assert.equal(new URL(page.url()).hash, '#_18');
    assert.equal(new URL(page.url()).search, '?from=verification');
    const anchors = await page.locator('article [id]').evaluateAll(elements => elements.map(element => element.id));
    for (const id of legacyAnchors) assert.equal(anchors.filter(anchor => anchor === id).length, 1, `${path}#${id}`);
    const pdf = await page.request.get(new URL(`${path}index.pdf`, origin).href);
    assert.equal(pdf.status(), 200);
    assert.equal((await pdf.body()).subarray(0, 5).toString(), '%PDF-');
  }
  console.log(`기존 URL 2개 및 앵커 ${legacyAnchors.length}개 · 쿼리와 PDF 주소 포함`);

  const figures = page.locator('.guide-figure');
  assert.ok(await figures.count() >= 8);
  await figures.locator('img').evaluateAll(images => Promise.all(images.map(image => {
    image.loading = 'eager';
    return image.decode();
  })));
  assert.equal(await figures.locator('img[alt]:not([alt=""])').count(), await figures.count());
  assert.equal(await figures.locator('figcaption').count(), await figures.count());
  const rawImage = page.waitForEvent('popup');
  await figures.first().locator('a').click();
  const imageTab = await rawImage;
  await imageTab.waitForLoadState();
  assert.match(new URL(imageTab.url()).pathname, /^\/img\/mold\/.*\.png$/);
  await imageTab.close();
  console.log(`실화면 이미지 ${await figures.count()}개 · 설명과 원본 확대 링크`);

  for (const [query, title] of [['가상머신', /가상머신/], ['디스크 오퍼링', /디스크/], ['가상머신용 네트워크', /네트워크/], ['템플릿', /템플릿/]]) {
    await page.getByRole('button', {name: '문서 검색', exact: true}).click();
    const dialog = page.getByRole('dialog');
    await dialog.getByRole('searchbox').fill(query);
    const hit = dialog.getByRole('link', {name: title}).first();
    await hit.waitFor({state: 'visible'});
    assert.match(await hit.getAttribute('href'), /^\/latest\/admin-guide\/mold\/quick-guide-mold\//);
    await hit.click();
    await dialog.waitFor({state: 'hidden'});
  }
  console.log('한글 검색 4개 · 결과 클릭 확인');

  await page.setViewportSize({width: 390, height: 844});
  await page.goto(new URL(guidePath, origin).href);
  await page.locator('article h1#mold').waitFor();
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
  await page.getByRole('button', {name: '문서 검색', exact: true}).click();
  assert.ok(await page.getByRole('dialog').getByRole('searchbox').isVisible());
  assert.deepEqual(clientErrors, []);
  console.log('모바일 너비 390px · 검색과 가로 넘침 확인');
} finally {
  await browser.close();
}
