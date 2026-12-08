import {constants} from 'node:fs';
import {copyFile, mkdir, writeFile} from 'node:fs/promises';
import {dirname, join} from 'node:path';
import {adminPages, catalog, currentPath} from './catalog.mjs';
import {project} from './guide-paths.mjs';

const source = join(project, '..', 'docs');
const stage = join(project, 'output', 'staged-admin-assets', 'guide-assets');
for (let start = 0; start < catalog.assets.length; start += 24) {
  await Promise.all(catalog.assets.slice(start, start + 24).map(async path => {
    const file = join(stage, path);
    await mkdir(dirname(file), {recursive: true});
    await copyFile(join(source, path), file, constants.COPYFILE_FICLONE);
  }));
}
const titles = adminPages.map(({path, title, label}) => ({url: currentPath(path), title, label}));
await writeFile(join(dirname(stage), 'guide-search-titles.json'), JSON.stringify(titles));
console.log(`Staged ${catalog.assets.length} guide assets from docs/`);
