import {constants} from 'node:fs';
import {copyFile, link, mkdir, rm, stat} from 'node:fs/promises';
import {dirname, join} from 'node:path';
import {launchBrowser} from './browser.mjs';
import {allPages, catalog, currentPath, legacyPath} from './catalog.mjs';
import {sections} from '../src/sections.mjs';
import {builtSite, guidePath, previewOrigin, project} from './guide-paths.mjs';

const output = join(project, 'output', 'pdf');
const origin = process.env.DOCS_PREVIEW_URL ?? previewOrigin;
const jobs = Number(process.env.DOCS_PDF_WORKERS ?? 4);
if (!Number.isInteger(jobs) || jobs < 1 || jobs > 8) throw new Error('DOCS_PDF_WORKERS must be between 1 and 8.');
const routeOption = process.argv.indexOf('--route');
const requested = routeOption >= 0 ? process.argv[routeOption + 1] : null;
if (routeOption >= 0 && !allPages.some(entry => entry.path === requested)) throw new Error('Pass a catalog path to --route.');
const queue = allPages.filter(entry => (!requested || entry.path === requested)
  && (!process.argv.includes('--quick') || currentPath(entry.path) === guidePath));
const browser = await launchBrowser();
const failures = [];
let written = 0;
const firstPage = item => item.path ?? firstPage(item.items[0]);
const originalSectionLinks = Object.fromEntries(sections.map(({path, title}) => [currentPath(path), firstPage(catalog.sections[title][0])]));

async function exportGuide(page, route) {
  const published = join(builtSite, currentPath(route), 'index.pdf');
  await stat(join(dirname(published), 'index.html'));
  const response = await page.goto(new URL(currentPath(route), origin).href, {waitUntil: 'domcontentloaded', timeout: 60000});
  if (!response?.ok()) throw new Error(`HTTP ${response?.status() ?? 0}`);
  await page.locator('article h1').waitFor();
  await page.locator('article details').evaluateAll(sections => sections.forEach(section => { section.open = true; }));
  await page.locator('article img').evaluateAll(async images => {
    await Promise.all(images.map(image => {
      image.loading = 'eager';
      return image.decode();
    }));
  });
  await page.locator('article a').evaluateAll((links, directories) => {
    for (const link of links) {
      if (link.matches('.guide-image-link, .admin-inline-image')) {
        link.removeAttribute('href');
      } else if (link.getAttribute('href')?.startsWith('/latest/')) {
        const route = link.getAttribute('href');
        link.href = `https://docs.ablecloud.io/4.0%20Diplo${directories[route] ?? route.slice('/latest'.length)}`;
      } else if (link.getAttribute('href')?.startsWith('/downloads/')) {
        link.href = `https://docs.ablecloud.io/4.0%20Diplo${link.getAttribute('href')}`;
      }
    }
  }, originalSectionLinks);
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
    timeout: 90000,
  });
  const alias = join(builtSite, legacyPath(route), 'index.pdf');
  await rm(alias, {force: true});
  await link(published, alias);
  const standalone = join(output, `${route.slice(1, -1) || 'index'}.pdf`);
  await mkdir(dirname(standalone), {recursive: true});
  await copyFile(published, standalone, constants.COPYFILE_FICLONE);
  if (currentPath(route) === guidePath) await copyFile(published, join(output, 'ablestack-diplo-mold-quick-guide.pdf'));
}

try {
  await Promise.all(Array.from({length: Math.min(jobs, queue.length)}, async () => {
    const page = await browser.newPage({viewport: {width: 1280, height: 900}});
    await page.emulateMedia({media: 'print'});
    try {
      while (queue.length) {
        const {path} = queue.shift();
        try {
          await exportGuide(page, path);
          written++;
          if (written % 20 === 0) console.log(`${written} PDF files generated`);
        } catch (error) {
          failures.push(`${path} ${error.message.split('\n')[0]}`);
        }
      }
    } finally {
      await page.close();
    }
  }));
} finally {
  await browser.close();
}
if (failures.length) throw new Error(`PDF ${failures.length} failures:\n${failures.join('\n')}`);
console.log(`${written} Diplo PDF files generated at both URLs`);
