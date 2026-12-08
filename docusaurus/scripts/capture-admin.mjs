import {mkdir, writeFile} from 'node:fs/promises';
import {join, resolve} from 'node:path';
import {createInterface} from 'node:readline/promises';
import {cube, mold, wall} from './capture-targets.mjs';
import {catalog} from './catalog.mjs';
import {launchBrowser} from './browser.mjs';
import {project} from './guide-paths.mjs';

const products = {
  cube: {entries: cube, user: '#login-user-input', password: '#login-password-input', capture: cubeNav, name: 'Cube'},
  mold: {entries: mold, user: '#form_item_username', password: '#form_item_password', capture: moldNav, name: 'Mold'},
  wall: {entries: wall, user: 'input[name="user"]', password: 'input[name="password"]', capture: wallHeading, name: 'Wall'},
};

async function credentials() {
  if (process.argv.includes('--stdin')) {
    const input = createInterface({input: process.stdin, terminal: false});
    try { return JSON.parse(await input.question('')); } finally { input.close(); }
  }
  return Object.fromEntries(Object.keys(products).map(name => {
    const key = name.toUpperCase();
    return [name, {url: process.env[`${key}_URL`], user: process.env[`${key}_USER`], password: process.env[`${key}_PASSWORD`]}];
  }));
}

async function cubeNav(page, screen) {
  const link = page.locator(`a[href="${screen}"]:visible`).first();
  await link.waitFor({timeout: 6000});
  await link.scrollIntoViewIfNeeded();
  const text = (await link.innerText()).trim();
  const nav = page.locator('nav:visible').filter({has: link}).last();
  const box = await (await nav.count() ? nav : link).boundingBox();
  const item = await link.boundingBox();
  await link.evaluate(node => node.setAttribute('data-doc-capture-active', ''));
  const y = Math.max(box.y, item.y - 44);
  return {text, clip: {x: box.x, y, width: box.width, height: Math.min(box.y + box.height - y, 122)}};
}

async function moldNav(page, screen, home) {
  const url = new URL(home);
  url.hash = screen;
  await page.goto(url.href, {waitUntil: 'domcontentloaded'});
  const link = page.locator(`.ant-menu a[href="${screen}"]:visible`).first();
  await link.waitFor({state: 'visible', timeout: 6500});
  await link.scrollIntoViewIfNeeded();
  const text = (await link.textContent()).trim();
  const content = page.locator('.ant-layout-content:visible').last();
  const breadcrumb = content.locator('.ant-breadcrumb:visible').first();
  const tableHead = content.locator('thead:visible').first();
  if (await breadcrumb.isVisible() && await tableHead.isVisible()) {
    const panel = await content.boundingBox();
    const header = await tableHead.boundingBox();
    const height = header.y + header.height - panel.y;
    if (panel.x >= 0 && panel.y >= 0 && height >= 60 && height <= 200) {
      return {text, layout: 'toolbar', clip: {x: panel.x, y: panel.y, width: panel.width, height}};
    }
  }
  await link.evaluate(node => node.setAttribute('data-doc-capture-active', ''));
  const item = await link.boundingBox();
  const nav = page.locator('.ant-layout-sider:visible').first();
  const box = await nav.boundingBox();
  if (!item || !box) throw new Error('Navigation layout unavailable');
  const y = Math.max(box.y + 1, item.y - 45);
  return {text, clip: {x: box.x + 1, y, width: box.width - 1, height: Math.min(box.y + box.height - y, 125)}};
}

async function wallHeading(page, screen, home) {
  await page.goto(new URL(screen, home).href, {waitUntil: 'domcontentloaded'});
  if (new URL(page.url()).pathname === '/login') throw new Error('Sign-in required');
  const visible = page.locator(':visible');
  const title = screen === '/explore'
    ? page.getByText(/^(Explore|탐색)$/).and(visible).first()
    : page.locator('main h1:visible, main h2:visible, [data-testid="data-testid Page title"]:visible').first();
  await title.waitFor({timeout: 6500});
  const text = (await title.innerText()).trim();
  await title.scrollIntoViewIfNeeded();
  const box = await title.evaluate(node => {
    const range = document.createRange();
    range.selectNodeContents(node);
    const {x, y, width, height} = range.getBoundingClientRect();
    return {x, y, width, height};
  });
  // The heading crop excludes charts, account fields, and saved dashboard names.
  if (!text || box.width > 900 || box.height > 150) throw new Error('No isolated, public-facing heading');
  return {text, layout: 'heading', clip: {x: Math.max(0, box.x - 12), y: Math.max(0, box.y - 10), width: Math.min(box.width + 60, 850), height: box.height + 20}};
}

async function captureProduct(browser, key, config, output, manifest) {
  const product = products[key];
  const endpoint = new URL(config.url);
  if (!['http:', 'https:'].includes(endpoint.protocol) || endpoint.username || endpoint.password || endpoint.search || endpoint.hash) {
    throw new Error(`${product.name}: invalid lab URL`);
  }
  const context = await browser.newContext({
    viewport: {width: 1440, height: 900}, deviceScaleFactor: 2, reducedMotion: 'reduce',
    acceptDownloads: false, ignoreHTTPSErrors: process.env.DOCS_CAPTURE_LAB_TLS === '1',
  });
  // Restrict the capture session to its own application origin.
  await context.route('**/*', route => {
    const target = new URL(route.request().url());
    return target.origin === endpoint.origin || ['data:', 'blob:'].includes(target.protocol) ? route.continue() : route.abort();
  });
  const page = await context.newPage();
  try {
    await page.goto(endpoint.href, {waitUntil: 'domcontentloaded'});
    await page.locator(product.user).fill(config.user);
    const secret = page.locator(product.password);
    await secret.fill(config.password);
    await page.locator('button[type="submit"]:visible').click();
    await secret.waitFor({state: 'hidden', timeout: 18000});
    if (new URL(page.url()).origin !== endpoint.origin) throw new Error('Application origin changed');
    const home = page.url();
    let written = 0;
    const capturedScreens = new Map();
    for (const {route, screen} of product.entries) {
      if (!catalog.pages[route]) throw new Error(`Unknown guide ${route}`);
      try {
        let capture = capturedScreens.get(screen);
        if (!capture) {
          const {clip, text, layout} = await product.capture(page, screen, home);
          if (!text || [config.user, endpoint.hostname].some(value => value && text === value)) throw new Error('Missing or private heading');
          const file = `${route.split('/').at(-2)}.png`;
          const viewport = page.viewportSize();
          clip.width = Math.min(clip.width, viewport.width - clip.x);
          clip.height = Math.min(clip.height, viewport.height - clip.y);
          if (clip.height < 20 || clip.width < 40) throw new Error('Capture area is off screen');
          await page.screenshot({path: join(output, file), clip, animations: 'disabled', caret: 'hide', style: `
            [data-doc-capture-active] { outline: 2px solid #627caf; outline-offset: -3px; border-radius: 4px; }
            .cockpit-hostname, .pf-v6-c-masthead, .ant-layout-header, input { opacity: 0 !important; }
          `});
          await page.locator('[data-doc-capture-active]').evaluateAll(links => links.forEach(link => link.removeAttribute('data-doc-capture-active')));
          const label = layout === 'toolbar' ? '목록 상단의 메뉴와 열 머리글' : layout === 'heading' ? '페이지 제목' : '메뉴 위치';
          capture = {file, alt: `${product.name} ${text} ${label}`, caption: `${product.name} ${text} · ${label}`};
          capturedScreens.set(screen, capture);
        }
        manifest[route] = capture;
        written++;
      } catch (error) {
        console.log(`${product.name} 조회 화면 건너뜀 · ${route} (${error.name})`);
      }
    }
    console.log(`${product.name} · ${written}/${product.entries.length} 문서, ${capturedScreens.size}개 화면`);
  } finally {
    await context.close();
  }
}

const config = await credentials();
const selected = Object.entries(config).filter(([key, value]) => products[key] && value.url && value.user && value.password);
if (!selected.length) throw new Error('Set at least one of CUBE_*, MOLD_*, or WALL_* URL, USER, PASSWORD.');
const output = resolve(process.env.ADMIN_CAPTURE_DIR ?? join(project, 'output', 'admin-captures'));
await mkdir(output, {recursive: true});
const manifest = {};
const browser = await launchBrowser();
try {
  await Promise.all(selected.map(async ([key, value]) => {
    try { await captureProduct(browser, key, value, output, manifest); }
    catch (error) { console.error(`${products[key].name} 캡처 중단 (${error.name})`); }
  }));
} finally {
  await browser.close();
}
const ordered = Object.fromEntries(Object.entries(manifest).sort(([first], [second]) => first.localeCompare(second)));
await writeFile(join(output, 'captures.json'), JSON.stringify(ordered, null, 2) + '\n');
if (!Object.keys(ordered).length) process.exitCode = 1;
