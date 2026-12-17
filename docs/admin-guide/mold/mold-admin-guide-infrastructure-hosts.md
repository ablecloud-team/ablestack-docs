# Mold · 호스트 { .gui-guide }

호스트 상태를 점검할 때는 관리 서버와의 연결 여부와 새 VM을 할당할 수 있는 상태를 구분합니다.

**화면 경로**　Mold → 인프라스트럭쳐 → 호스트

## 대상과 작업 범위 확인

Zone과 클러스터로 목록을 좁히고 대상의 호스트 이름, 연결 상태, 할당 상태와 자원 사용량을 대조합니다. 점검 예정인 경우 실행 중인 VM과 이동 여유를 먼저 확인합니다.

![Mold → 인프라스트럭쳐 → 호스트 화면](../../assets/images/gui-europa/m43.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 호스트 추가

신규 호스트는 호스트 추가에서 Zone·Pod·클러스터와 인증 방식을 지정합니다. 상세의 호스트 장치와 GPU 탭에서 필요한 장치를 확인하고 원격 관리 연결은 별도 권한으로 구성합니다.

![호스트 추가 입력 화면](../../assets/images/gui-europa/m43f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 대상 호스트를 찾을 때

목록의 고급 검색에서 조건을 좁힙니다. 정비 중인 호스트와 연결이 끊긴 호스트를 동일한 상태로 처리하지 않도록 목록의 연결 상태와 할당 상태를 함께 읽습니다.

![호스트 필터로 대상 범위 지정](../../assets/images/gui-europa/m43search.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

상세 화면의 **상세**, **메트릭**, **원격 관리**, **호스트 장치**, **GPU**, **이벤트** 탭에서 대상별 정보를 구분합니다.

![호스트 상세 탭](../../assets/images/gui-europa/m43d.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

연결이 정상이고 할당이 허용됐는지 확인합니다. 연결 불가 상태에서는 Cube의 서비스와 기록에서 Mold 에이전트 상태와 관리 네트워크를 확인합니다.

## 이어서 보기

[서비스](../cube/cube-admin-guide-service.md) · [GPU 카드 유형](europa-gpu.md) · [ABLESTACK 시스템점검](../../administration/system-check.md)
