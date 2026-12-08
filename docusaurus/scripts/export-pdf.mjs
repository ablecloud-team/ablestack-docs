import {copyFile, mkdir, stat} from 'node:fs/promises';
import {join} from 'node:path';
import {launchBrowser} from './browser.mjs';
import {builtSite, diploPath, guidePath, previewOrigin, project} from './guide-paths.mjs';

const output = join(project, 'output', 'pdf');
const published = join(builtSite, guidePath, 'index.pdf');
await stat(join(builtSite, guidePath, 'index.html'));
await mkdir(output, {recursive: true});
const browser = await launchBrowser();
try {
  const page = await browser.newPage();
  const response = await page.goto(new URL(guidePath, process.env.DOCS_PREVIEW_URL ?? previewOrigin).href);
  if (!response?.ok()) throw new Error(`문서 요청 실패 (${response?.status() ?? 'HTTP 응답 없음'})`);
  await page.locator('article h1#mold').waitFor();
  await page.locator('.guide-figure img').evaluateAll(async images => {
    await Promise.all(images.map(image => {
      image.loading = 'eager';
      return image.decode();
    }));
  });
  await page.locator('.guide-image-link').evaluateAll(links => links.forEach(link => link.removeAttribute('href')));
  await page.emulateMedia({media: 'print'});
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({
    path: published,
    format: 'A4',
    printBackground: true,
    preferCSSPageSize: true,
    tagged: true,
    outline: true,
    displayHeaderFooter: true,
    headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;padding:0 14mm;box-sizing:border-box;font:9px Arial;color:#52617a;text-align:right">ABLESTACK 4.0 Diplo &nbsp;·&nbsp; <span class="pageNumber"></span> / <span class="totalPages"></span></div>',
  });
  await copyFile(published, join(builtSite, diploPath, 'index.pdf'));
  await copyFile(published, join(output, 'ablestack-diplo-mold-quick-guide.pdf'));
  console.log('Diplo Mold 퀵 가이드 PDF 생성 완료');
} finally {
  await browser.close();
}
