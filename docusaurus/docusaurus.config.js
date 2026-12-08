import {readFileSync} from 'node:fs';
import {sections} from './src/sections.mjs';

const production = process.env.DOCS_BUILD_TARGET === 'production';
const [current, ...archives] = JSON.parse(readFileSync(new URL('./static/versions.json', import.meta.url), 'utf8'));

const docsOptions = {
  path: 'docs',
  sidebarPath: './sidebars.js',
  showLastUpdateTime: false,
  versions: {current: {label: current.title, banner: 'none', badge: false}},
};

export default {
  title: 'ABLESTACK Docs',
  url: 'https://docs.ablecloud.io',
  baseUrl: '/',
  favicon: 'img/favicon.png',
  trailingSlash: true,
  onBrokenLinks: 'throw',
  onBrokenAnchors: 'throw',
  i18n: {defaultLocale: 'ko', locales: ['ko']},
  noIndex: !production,
  staticDirectories: ['static', 'output/staged-admin-assets'],
  scripts: [{src: "/search-loader.js", defer: true}],
  presets: [
    ['classic', {
      docs: {...docsOptions, routeBasePath: 'latest'},
      blog: false,
      sitemap: production ? {ignorePatterns: ['/']} : false,
      theme: {customCss: './src/css/custom.css'},
    }],
  ],
  themeConfig: {
    colorMode: {defaultMode: 'light', disableSwitch: true, respectPrefersColorScheme: false},
    navbar: {
      title: 'ABLESTACK Docs',
      logo: {alt: 'ABLECLOUD', src: 'img/ablecloud.png'},
      items: [
        ...sections.map(section => ({type: 'docSidebar', sidebarId: section.id, label: section.title, position: 'left'})),
        {
          type: 'dropdown',
          label: current.title,
          position: 'right',
          items: [
            {label: current.title, to: '/latest/'},
            ...archives.map(({title, version}) => ({label: title, href: `https://docs.ablecloud.io/${encodeURIComponent(version)}/`})),
          ],
        },
        {type: 'search', position: 'right'},
      ],
    },
    footer: {
      copyright: '© ABLECLOUD Co. Ltd.',
    },
  },
};
