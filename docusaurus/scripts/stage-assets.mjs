import {constants} from 'node:fs';
import {copyFile, mkdir, rm, writeFile} from 'node:fs/promises';
import {dirname, join} from 'node:path';
import {allPages, catalog, currentPath} from './catalog.mjs';
import {project} from './guide-paths.mjs';

const source = join(project, '..', 'docs');
const stage = join(project, 'output', 'staged-admin-assets');
// Recreate the generated tree so removed source assets cannot survive a rebuild.
await rm(stage, {recursive: true, force: true});
await mkdir(stage, {recursive: true});
for (let start = 0; start < catalog.assets.length; start += 24) {
  await Promise.all(catalog.assets.slice(start, start + 24).map(async path => {
    const file = join(stage, path.startsWith('downloads/') ? path : `guide-assets/${path}`);
    await mkdir(dirname(file), {recursive: true});
    await copyFile(join(source, path), file, constants.COPYFILE_FICLONE);
  }));
}
const titles = allPages.map(({path, title, label}) => ({url: currentPath(path), title, label}));
await writeFile(join(stage, 'guide-search-titles.json'), JSON.stringify(titles));
console.log(`Staged ${catalog.assets.length} guide assets from docs/`);
