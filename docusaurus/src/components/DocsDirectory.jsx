import React from 'react';
import Link from '@docusaurus/Link';
import catalog from '@site/catalog.json';
import {sections} from '@site/src/sections.mjs';

export function DocsHome({anchor}) {
  return (
    <header className="guide-hero docs-home-hero">
      <div className="guide-version">ABLESTACK 4.0 Diplo</div>
      <h1 id={anchor}>ABLESTACK 문서</h1>
      <p>아키텍처를 이해하고, 환경을 설치한 뒤, 운영 작업에 필요한 절차를 찾아보세요.</p>
      <div className="guide-actions">
        <Link className="guide-button guide-button-primary" to="/latest/getting-started/">설치 시작 <span aria-hidden="true">→</span></Link>
        <a className="guide-button" href="./index.pdf" download>PDF 다운로드 <span aria-hidden="true">↓</span></a>
      </div>
    </header>
  );
}

export function SectionCards() {
  return (
    <ul className="admin-directory docs-directory">
      {sections.map(({id, title, path, description}) => (
        <li key={id}>
          <Link to={`/latest${path}`}>
            <strong>{title} <span aria-hidden="true">→</span></strong>
            <span>{description}</span>
          </Link>
        </li>
      ))}
    </ul>
  );
}

function leaves(item) {
  return item.items ? item.items.flatMap(leaves) : [item];
}

export function SectionDirectory({id}) {
  const section = sections.find(entry => entry.id === id);
  const groups = catalog.sections[section.title];
  return (
    <>
      <header className="guide-hero">
        <div className="guide-version">ABLESTACK 4.0 Diplo</div>
        <h1>{section.title}</h1>
        <p>{section.description}</p>
      </header>
      <div className="docs-topic-grid">
        {groups.map(group => (
          <section key={group.label} className="docs-topic-card">
            {group.items && <h2>{group.label}</h2>}
            <ul>{leaves(group).map(item => (
              <li key={item.path}><Link to={`/latest${item.path}`}>{item.label}</Link></li>
            ))}</ul>
          </section>
        ))}
      </div>
    </>
  );
}
