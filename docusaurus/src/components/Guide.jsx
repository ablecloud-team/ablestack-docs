import React from 'react';
import useBaseUrl from '@docusaurus/useBaseUrl';

const steps = [
  ['1', '컴퓨트 오퍼링', 'vCPU와 메모리 기준 설정'],
  ['2', '디스크 오퍼링', '용량과 스토리지 정책 설정'],
  ['3', '가상머신용 네트워크', '연결 방식과 네트워크 선택'],
  ['4', '템플릿', '준비된 OS 이미지로 배포'],
  ['5-iso', 'ISO', '설치 이미지로 직접 설치'],
  ['6', '가상머신 배포', '배포부터 콘솔·전원 확인까지'],
];

export function GuideHero() {
  return (
    <header className="guide-hero">
      <div className="guide-version">ABLESTACK 4.0 Diplo</div>
      <h1 id="mold">Mold 퀵 가이드</h1>
      <p id="_1">Mold에서 첫 가상머신을 배포하는 방법을 안내합니다. 컴퓨트·디스크 오퍼링과 네트워크를 준비하고, 템플릿 또는 ISO로 배포한 뒤 콘솔에서 부팅을 확인합니다.</p>
      <div className="guide-actions">
        <a className="guide-button guide-button-primary" href="#_3">시작 전 확인 <span aria-hidden="true">↓</span></a>
        <a className="guide-button" href="./index.pdf" download="ablestack-diplo-mold-quick-guide.pdf">PDF 다운로드 <span aria-hidden="true">↓</span></a>
      </div>
    </header>
  );
}

export function GuideSteps() {
  return <ol className="guide-steps">{steps.map(([id, title, text], index) => (
    <li key={id}>
      <a href={`#${id}`}><span className="step-number" aria-hidden="true">{index + 1}</span><span><strong>{title}</strong><small>{text}</small></span></a>
    </li>
  ))}</ol>;
}

export function Screenshot({name, alt, children}) {
  const src = useBaseUrl(`/img/mold/${name}.png`);
  return (
    <figure className="guide-figure">
      <a className="guide-image-link" href={src} target="_blank" rel="noopener" aria-label={`${alt} (새 탭에서 원본 보기)`}>
        <img src={src} alt={alt} loading="lazy" />
      </a>
      <figcaption>{children}</figcaption>
    </figure>
  );
}
