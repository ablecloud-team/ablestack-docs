import catalog from './catalog.json';

function sidebarItem(item) {
  if (item.items) return {type: 'category', label: item.label, items: item.items.map(sidebarItem)};
  return {type: 'doc', id: catalog.pages[item.path].id, label: item.label};
}

const sections = catalog.nav.map(sidebarItem);
const mold = sections.find(section => section.label === 'Mold 가이드');
mold.items.unshift({type: 'doc', id: 'quick-guide-mold', label: 'Mold 퀵 가이드'});

export default {
  admin: [{type: 'doc', id: 'admin-index', label: '관리 가이드'}, ...sections],
};
