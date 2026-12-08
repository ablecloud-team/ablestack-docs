import {mkdir, writeFile} from 'node:fs/promises';
import {join} from 'node:path';
import {adminDirectory, adminPages, currentPath, legacyPath} from './catalog.mjs';
import {builtSite} from './guide-paths.mjs';

for (const route of [adminDirectory, ...adminPages.map(page => page.path)]) {
  const destination = currentPath(route);
  const legacy = join(builtSite, legacyPath(route));
  await mkdir(legacy, {recursive: true});
  await writeFile(join(legacy, 'index.html'), `<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>관리 가이드 | ABLESTACK 4.0 Diplo</title>
<script>location.replace(${JSON.stringify(destination)} + location.search + location.hash);</script>
</head>
<body><p><a href="${destination}">관리 가이드 열기</a></p></body>
</html>
`);
}
