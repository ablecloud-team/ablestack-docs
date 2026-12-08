import {mkdir, writeFile} from 'node:fs/promises';
import {join} from 'node:path';
import {allPages, directories, currentPath, legacyPath} from './catalog.mjs';
import {builtSite} from './guide-paths.mjs';

for (const route of [...directories, ...allPages.map(page => page.path)]) {
  const destination = new URL(currentPath(route), 'https://docs.ablecloud.io').pathname;
  const legacy = join(builtSite, legacyPath(route));
  await mkdir(legacy, {recursive: true});
  await writeFile(join(legacy, 'index.html'), `<!doctype html>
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
