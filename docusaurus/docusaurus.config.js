import {sections} from './src/sections.mjs';

const docsOptions = {
  path: 'docs',
  sidebarPath: './sidebars.js',
  showLastUpdateTime: false,
  versions: {current: {label: '4.0 Diplo', banner: 'none', badge: false}},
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
  noIndex: true,
  staticDirectories: ['static', 'output/staged-admin-assets'],
  scripts: [{src: "/search-loader.js", defer: true}],
  presets: [
    ['classic', {
      docs: {...docsOptions, routeBasePath: 'latest'},
      blog: false,
      sitemap: false,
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
        {type: 'search', position: 'right'},
      ],
    },
    footer: {
      copyright: '© ABLECLOUD Co. Ltd.',
    },
  },
};
