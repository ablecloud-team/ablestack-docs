import {readFile} from 'node:fs/promises';
import {join} from 'node:path';
import {sections} from '../src/sections.mjs';
import {project} from './guide-paths.mjs';

export const catalog = JSON.parse(await readFile(join(project, 'catalog.json'), 'utf8'));
export const adminDirectory = '/admin-guide/';
export const allPages = Object.values(catalog.pages);
export const adminPages = allPages.filter(page => page.section === '관리 가이드' && !page.unlisted);
export const directories = sections.map(section => section.path);
export const currentPath = route => `/latest${route}`;
export const legacyPath = route => `/4.0 Diplo${route}`;
