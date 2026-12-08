import React from 'react';
import Link from '@docusaurus/Link';
import catalog from '@site/catalog.json';
import {sections} from '@site/src/sections.mjs';
import captures from '@site/src/captures.json';

export function AdminGuideIntro({title, product, anchor, section = '관리 가이드'}) {
  const directory = sections.find(entry => entry.title === section);
  return (
    <header className="guide-hero admin-guide-hero">
      <div className="guide-version">ABLESTACK 4.0 Diplo · {product}</div>
      <h1 id={anchor || undefined}>{title}</h1>
      <div className="guide-actions">
        <a className="guide-button" href="./index.pdf" download>PDF 다운로드 <span aria-hidden="true">↓</span></a>
        {directory && <Link className="guide-directory-link" to={`/latest${directory.path}`}>{directory.title} 전체 보기 <span aria-hidden="true">→</span></Link>}
      </div>
    </header>
  );
}

export function AdminImage({src, alt, decorative = false}) {
  return (
    <a className="admin-inline-image" href={src} target="_blank" rel="noopener" aria-label={alt ? `${alt} 원본 열기 (새 탭)` : '이미지 원본 열기 (새 탭)'}>
      <img src={src} alt={decorative ? '' : alt} loading="lazy" />
    </a>
  );
}

export function CurrentCapture({route}) {
  const capture = captures[route];
  if (!capture) return null;
  return (
    <figure className="guide-figure admin-current-capture">
      <AdminImage src={`/img/admin-captures/${capture.file}`} alt={capture.alt} />
      <figcaption><strong>실습 화면</strong> · {capture.caption}</figcaption>
    </figure>
  );
}

const directoryDescriptions = {
  'Cube 가이드': '호스트의 연결 상태, 저장소와 네트워크를 확인하고 관리합니다.',
  'Mold 가이드': '가상머신, 네트워크, 오퍼링과 클라우드 인프라를 관리합니다.',
  'Glue 가이드': '스토리지 클러스터, 풀, 블록과 파일 서비스를 관리합니다.',
  'Wall 가이드': '대시보드, 지표 탐색과 경고를 확인합니다.',
  'Genie 가이드': '뷰, 리소스와 사용자 액세스를 관리합니다.',
  '시스템 운영': '시스템 점검과 HCI·VM 재기동 절차를 확인합니다.',
};

export function AdminGuideDirectory() {
  const groups = Object.groupBy(Object.values(catalog.pages).filter(page => page.section === '관리 가이드' && !page.unlisted), page => page.parents[0].startsWith('ABLESTACK 시스템') ? '시스템 운영' : page.parents[0]);
  return (
    <>
      <header className="guide-hero">
        <div className="guide-version">ABLESTACK 4.0 Diplo</div>
        <h1>관리 가이드</h1>
        <p>제품별 관리 절차와 시스템 점검·재기동 가이드를 찾아보세요.</p>
        <div className="guide-actions"><Link className="guide-button guide-button-primary" to="/latest/admin-guide/mold/quick-guide-mold/">Mold 퀵 가이드 <span aria-hidden="true">→</span></Link></div>
      </header>
      <ul className="admin-directory">
        {Object.entries(groups).map(([name, pages]) => (
          <li key={name}>
            <Link to={`/latest${pages[0].path}`}>
              <strong>{name}</strong>
              <span>{directoryDescriptions[name]}</span>
              <small>{pages.length}개 문서 <span aria-hidden="true">→</span></small>
            </Link>
          </li>
        ))}
      </ul>
    </>
  );
}
