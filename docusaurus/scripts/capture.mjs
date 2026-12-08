import {mkdir} from 'node:fs/promises';
import {join, resolve} from 'node:path';
import {createInterface} from 'node:readline/promises';
import {launchBrowser} from './browser.mjs';
import {project} from './guide-paths.mjs';

const screens = [
  {route: 'computeoffering', action: '컴퓨트 오퍼링 추가', list: 'compute-list', form: 'compute-form', storage: 'compute-storage'},
  {route: 'diskoffering', action: '디스크 오퍼링 추가', form: 'disk-form', storage: 'disk-storage'},
  {route: 'guestnetwork', action: '네트워크 추가', form: 'network-form'},
  {route: 'template', action: 'URL로 템플릿 등록', form: 'template-form'},
  {route: 'iso', action: 'ISO 등록', form: 'iso-form'},
  {route: 'vm', action: '가상머신 추가', list: 'vm-list', form: 'vm-wizard'},
];

let user = process.env.MOLD_USER;
let password = process.env.MOLD_PASSWORD;
if (process.argv.includes('--stdin')) {
  const input = createInterface({input: process.stdin, terminal: false});
  try {
    ({user, password} = JSON.parse(await input.question('')));
  } finally {
    input.close();
  }
}
if (!user || !password || !process.env.MOLD_URL) {
  throw new Error('MOLD_URL, MOLD_USER 및 MOLD_PASSWORD를 지정하세요. --stdin은 사용자명과 비밀번호를 JSON 한 줄로 받습니다.');
}

const output = resolve(process.env.MOLD_CAPTURE_DIR ?? join(project, 'output', 'captures'));
const app = new URL(process.env.MOLD_URL);
if (!['http:', 'https:'].includes(app.protocol) || app.username || app.password || app.hash || app.search) {
  throw new Error('MOLD_URL에는 Mold의 로그인 페이지 주소만 입력하세요.');
}
const redactions = [user, ...((process.env.MOLD_CAPTURE_REDACT ?? '').split(',').map(value => value.trim()).filter(Boolean))];
const browser = await launchBrowser();
let current = 'Mold 로그인';
try {
  await mkdir(output, {recursive: true});
  const page = await browser.newPage({viewport: {width: 1440, height: 1060}, deviceScaleFactor: 1.5, reducedMotion: 'reduce', acceptDownloads: false});
  await page.goto(app.href, {waitUntil: 'domcontentloaded'});
  const login = page.locator('#form_item_password');
  await page.locator('#form_item_username').fill(user);
  await login.fill(password);
  await page.getByRole('button', {name: '로그인', exact: true}).click();
  await login.waitFor({state: 'hidden', timeout: 15000});
  await page.locator('.ant-menu').first().waitFor({state: 'visible'});
  const client = new URL(page.url());
  if (client.origin !== app.origin) throw new Error('로그인 후 Mold 주소가 변경되었습니다.');

  for (const screen of screens) {
    current = screen.action;
    client.hash = `/${screen.route}`;
    await page.goto(client.href, {waitUntil: 'domcontentloaded'});
    const action = page.getByRole('button', {name: screen.action, exact: true});
    await action.waitFor({state: 'visible', timeout: 10000});
    await page.evaluate(() => document.fonts.ready);

    if (screen.list) {
      await page.locator('.ant-spin-spinning:visible').first().waitFor({state: 'hidden', timeout: 10000});
      const content = page.locator('.ant-layout-content:visible').filter({has: action}).last();
      const tableHeader = content.locator('thead:visible').first();
      await tableHeader.waitFor({state: 'visible'});
      const top = await content.boundingBox();
      const header = await tableHeader.boundingBox();
      await page.screenshot({
        path: join(output, `${screen.list}.png`),
        clip: {x: top.x, y: top.y, width: top.width, height: header.y + header.height - top.y},
        animations: 'disabled',
      });
    }

    await action.click();
    const dialog = page.locator('.ant-modal:visible').filter({has: page.locator('form')});
    const body = dialog.locator('.ant-modal-content');
    await body.waitFor({state: 'visible'});
    await page.waitForLoadState('networkidle', {timeout: 5000}).catch(() => {});
    await captureForm(body, screen.form, output, redactions, !screen.storage);
    if (screen.storage) {
      current = `${screen.action} / 볼륨 배포`;
      await dialog.getByText('볼륨 배포', {exact: true}).click({timeout: 8000});
      const compatibility = dialog.getByText('기존 방식 (Diplo 호환)', {exact: true});
      if (await compatibility.isVisible()) {
        await compatibility.click();
        const checked = await compatibility.evaluate(label => label.closest('label')?.querySelector('input')?.checked);
        if (checked === false) throw new Error('Diplo 호환 모드를 선택할 수 없습니다.');
      }
      await captureForm(body, screen.storage, output, redactions);
    }
    const close = dialog.getByRole('button', {name: /^close$|^닫기$/i});
    if (await close.isVisible()) await close.click();
    else await page.keyboard.press('Escape');
    await body.waitFor({state: 'hidden'});
    console.log(`캡처 완료 · ${screen.action}`);
  }
} catch (error) {
  console.error(`캡처 중단 · ${current} (${error.name})`);
  process.exitCode = 1;
} finally {
  await browser.close();
}

async function captureForm(form, name, outputDirectory, values, hideSelectedValues = false) {
  // Only the open form is captured. Temporarily cover environment-specific values in the browser.
  const secret = form.locator('input[type="password"]');
  const sensitiveFields = form.locator('.ant-form-item').filter({
    has: form.page().locator('.ant-form-item-label label').filter({hasText: /^(Zone|도메인|도메인 아이디|계정|Pod|클러스터|호스트|네트워크 오퍼링)\s*$/}),
  }).locator('.ant-select-selection-item, .ant-radio-button-wrapper');
  await secret.or(sensitiveFields).evaluateAll(elements => elements.forEach(element => element.setAttribute('data-capture-redact', '')));
  await form.evaluate((root, redactions) => {
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    const redact = [];
    while (walker.nextNode()) {
      const node = walker.currentNode;
      if (node.parentElement.closest('script, style, textarea')) continue;
      if (redactions.some(value => node.textContent.toLowerCase().includes(value.toLowerCase()))) redact.push(node.parentElement);
    }
    for (const element of redact) element.setAttribute('data-capture-redact', '');
  }, values);
  try {
    await form.screenshot({
      path: join(outputDirectory, `${name}.png`),
      animations: 'disabled',
      caret: 'hide',
      style: `
        [data-capture-redact], .network-owner-context, .kubernetes-create-summary .kubernetes-summary-item > div {
          opacity: 0 !important;
        }
        ${hideSelectedValues ? '.ant-modal .ant-select-selection-item, .ant-modal .large-block-radio-button > span:last-child { opacity: 0 !important; }' : ''}
      `,
    });
  } finally {
    await form.locator('[data-capture-redact]').evaluateAll(elements => elements.forEach(element => element.removeAttribute('data-capture-redact')));
  }
}
