import {fileURLToPath} from 'node:url';
import {join} from 'node:path';

export const project = fileURLToPath(new URL('../', import.meta.url));
export const builtSite = join(project, 'build');
export const previewOrigin = 'http://127.0.0.1:4317';
export const guidePath = '/latest/admin-guide/mold/quick-guide-mold/';
export const diploPath = '/4.0 Diplo/admin-guide/mold/quick-guide-mold/';
