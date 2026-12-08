export const sections = [
  {id: 'architecture', title: '아키텍처', path: '/architecture/', description: 'ABLESTACK의 기본 구조, 물리 인프라와 제품 구성요소를 살펴봅니다.'},
  {id: 'gettingStarted', title: '시작하기', path: '/getting-started/', description: 'HCI·VM·Standalone·Filesystem 설치와 초기 구성을 진행합니다.'},
  {id: 'admin', title: '관리 가이드', path: '/admin-guide/', description: 'Cube·Mold·Glue·Wall·Genie와 시스템 운영 절차를 확인합니다.'},
  {id: 'reference', title: '레퍼런스 가이드', path: '/reference-guide/', description: '가상머신, 애플리케이션, 스토리지, 네트워크의 구성 예제를 찾아봅니다.'},
  {id: 'releases', title: '릴리즈노트', path: '/releaseNote/', description: '운영 Diplo 문서에 제공된 Cerato·Bronto의 변경 사항을 확인합니다.'},
  {id: 'knowledge', title: '지식베이스', path: '/troubleshooting/', description: '운영 중 자주 발생하는 문제의 원인과 해결 절차를 확인합니다.'},
];

export const sectionIndexId = id => id === 'admin' ? 'admin-index' : `section-${id}`;
