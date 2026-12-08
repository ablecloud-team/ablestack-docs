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
        {href: 'https://docs.ablecloud.io/latest/architecture/architecture-overview/', label: '아키텍처', position: 'left'},
        {href: 'https://docs.ablecloud.io/latest/', label: '시작하기', position: 'left'},
        {type: 'doc', docId: 'admin-index', label: '관리 가이드', position: 'left'},
        {type: 'search', position: 'right'},
      ],
    },
    footer: {
      copyright: '© ABLECLOUD Co. Ltd.',
    },
  },
};
