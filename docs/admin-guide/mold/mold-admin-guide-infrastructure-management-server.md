# Mold · 관리 서버 { .gui-guide }

여러 관리 서버가 같은 환경을 운영할 때는 각 서버의 상태와 버전을 확인한 뒤 정비 대상을 결정합니다.

**화면 경로**　Mold → 인프라스트럭쳐 → 관리 서버

## 대상과 작업 범위 확인

관리 서버 목록에서 연결 상태와 마지막 갱신 시각을 비교합니다. 단일 관리 서버를 재시작하면 GUI와 API에 일시적으로 접속할 수 없습니다.

![Mold → 인프라스트럭쳐 → 관리 서버 화면](../../assets/images/gui-europa/m50.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

작업 전 실행 중인 배포, 이전과 복구 작업이 없는지 확인합니다. 각 호스트가 어느 관리 서버에 연결되어 있는지와 장애 시 대체할 노드를 확인합니다.

## 결과 확인

정비 후 웹 로그인을 새로 수행하고 호스트 수, 시스템 VM 상태, 이벤트 갱신을 확인합니다. 화면 표시와 실제 VM 실행 여부를 함께 검증합니다.

## 이어서 보기

[DB/Usage 서버](mold-admin-guide-infrastructure-db-usage-server.md) · [스토리지센터와 클라우드센터](../../administration/wall/europa-center.md)
