import {readFile} from 'node:fs/promises';
import {join} from 'node:path';
import {project} from './guide-paths.mjs';

export const catalog = JSON.parse(await readFile(join(project, 'catalog.json'), 'utf8'));
export const adminDirectory = '/admin-guide/';
export const adminPages = Object.values(catalog.pages);
export const currentPath = route => `/latest${route}`;
export const legacyPath = route => `/4.0 Diplo${route}`;
