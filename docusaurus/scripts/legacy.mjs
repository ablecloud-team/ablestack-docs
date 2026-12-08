import {link, mkdir, writeFile} from 'node:fs/promises';
import {dirname, join, posix} from 'node:path';
import {allPages, catalog, directories, currentPath, legacyPath} from './catalog.mjs';
import {builtSite} from './guide-paths.mjs';

async function redirect(file, path) {
  const destination = new URL(path, 'https://docs.ablecloud.io').pathname;
  await mkdir(dirname(file), {recursive: true});
  await writeFile(file, `<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>문서 | ABLESTACK 4.0 Diplo</title>
<script>location.replace(${JSON.stringify(destination)} + location.search + location.hash);</script>
</head>
<body><p><a href="${destination}">문서 열기</a></p></body>
</html>
`);
}

await redirect(join(builtSite, 'index.html'), currentPath('/'));
for (const route of [...directories, ...allPages.map(page => page.path)]) {
  await redirect(join(builtSite, legacyPath(route), 'index.html'), currentPath(route));
}

// Preserve direct links to previously published image and download paths.
for (const path of catalog.assets) {
  const published = posix.join(path.startsWith('downloads/') ? '' : 'guide-assets', path);
  for (const base of [currentPath('/'), legacyPath('/')]) {
    const alias = join(builtSite, base, path);
    await mkdir(dirname(alias), {recursive: true});
    await link(join(builtSite, published), alias);
  }
}

await writeFile(join(builtSite, 'release.json'), JSON.stringify({commit: process.env.DOCS_RELEASE_COMMIT ?? null}));
