import {mkdir, writeFile} from 'node:fs/promises';
import {join} from 'node:path';
import {builtSite, diploPath, guidePath} from './guide-paths.mjs';

const legacy = join(builtSite, diploPath);
await mkdir(legacy, {recursive: true});
await writeFile(join(legacy, 'index.html'), `<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Mold 퀵 가이드 | ABLESTACK 4.0 Diplo</title>
<script>location.replace(${JSON.stringify(guidePath)} + location.search + location.hash);</script>
</head>
<body><p><a href="${guidePath}">Mold 퀵 가이드 열기</a></p></body>
</html>
`);
