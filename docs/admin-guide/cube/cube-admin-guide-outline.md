# Cube · 개요 { .gui-guide }

호스트 한 대가 응답하지 않는다는 신고를 받으면 우선 대상 장비와 로그인한 호스트가 같은지 확인합니다. 클러스터가 정상이어도 특정 노드에만 부하가 몰릴 수 있습니다.

**화면 경로**　Cube → 개요

## 호스트에서 확인할 내용

시스템 상단의 호스트 이름과 운영체제 버전을 대조합니다. 여러 창을 열었다면 접속한 장비를 확인한 뒤 불필요한 창을 닫습니다.

![Cube → 개요 화면](../../assets/images/gui-europa/c00.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 상태와 구성 점검

사용량에서 CPU와 메모리의 변화를 비교합니다. 순간적으로 높아진 값은 같은 시각의 기록과 Wall의 호스트 이력에서 다시 확인합니다.

## 처음 접속한 호스트에서 이동하기

시스템 영역의 개요와 기록, 저장소, 네트워킹을 사용해 호스트 자체의 상태를 확인합니다. 클러스터의 상태는 **ABLESTACK**, 진단과 커널 덤프는 **도구**에서 엽니다.

![호스트 관리 화면의 탐색 메뉴](../../assets/images/gui-europa/cube-nav.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

호스트 단위 이상이면 기록과 서비스를 확인합니다. 여러 노드에서 동시에 지연이 발생하면 ABLESTACK의 클러스터 요약을 엽니다.

## 이어서 보기

[ABLESTACK HCI](cube-admin-guide-ablestack-hci.md) · [ABLESTACK VM](cube-admin-guide-ablestack-vm.md) · [ABLESTACK 시스템점검](../../administration/system-check.md)
