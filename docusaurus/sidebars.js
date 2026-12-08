import catalog from './catalog.json';
import {sections, sectionIndexId} from './src/sections.mjs';

function sidebarItem(item, section) {
  if (item.items) return {type: 'category', label: item.label, items: item.items.map(child => sidebarItem(child, section))};
  const page = catalog.pages[item.path];
  return {type: page.section === section ? 'doc' : 'ref', id: page.id, label: item.label};
}

export default Object.fromEntries(sections.map(({id, title}) => {
  const items = catalog.sections[title].map(item => sidebarItem(item, title));
  if (id === 'admin') {
    const mold = items.find(item => item.label === 'Mold 가이드');
    mold.items.unshift({type: 'doc', id: 'quick-guide-mold', label: 'Mold 퀵 가이드'});
  }
  return [id, [{type: 'doc', id: sectionIndexId(id), label: title}, ...items]];
}));
