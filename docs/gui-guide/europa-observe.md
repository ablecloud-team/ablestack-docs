# Mold · IP 구성·메트릭·프로세스 { .gui-guide }

VM의 네트워크 연결이 끊기거나 부하가 높을 때는 관리 계층과 게스트 내부에서 관측한 정보를 대조합니다.

**화면 경로**　Mold → 컴퓨트 → 가상머신

대상 VM과 연결 호스트를 확인하고 증상이 시작된 시각을 기록합니다. IP 구성의 최근 수집 시각과 VM이 보유한 NIC의 MAC 주소를 비교합니다.

## NIC와 IP 구성의 차이

NIC 탭은 Mold가 연결한 네트워크와 인터페이스를 표시합니다. 여러 NIC가 있으면 기본 NIC와 MAC 주소를 기록합니다.

![VM의 네트워크 연결과 NIC 구분](../assets/images/gui-europa/tab7.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

IP 구성 탭에서는 게스트가 보고한 주소와 경로를 확인합니다. 정보가 오래된 경우 **지금 재수집**을 사용하고 수집 시각과 에이전트 상태를 확인합니다. L2에서는 게스트가 직접 설정한 주소와 Mold의 할당 정보가 다를 수 있습니다.

![게스트의 IP 구성과 수집 상태](../assets/images/gui-europa/tab1.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 메트릭과 프로세스

메트릭에서 지연이 발생한 시간대의 CPU, 메모리와 입출력 추이를 비교합니다. 먼저 호스트 전체의 부하인지 해당 VM에서만 나타난 현상인지 구분합니다.

![선택한 VM의 메트릭](../assets/images/gui-europa/tab2.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

프로세스 탭에서 내부 상태를 읽으려면 `vm.process.management.enabled`, 계정의 조회 권한과 게스트 도구를 확인합니다. 탭 자체가 보이더라도 기능이 꺼져 있거나 게스트 도구가 응답하지 않으면 목록을 수집할 수 없습니다.

![프로세스 관리의 사용 조건과 조회 화면](../assets/images/gui-europa/tab3.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

같은 시점의 목록에서 프로세스 이름과 PID, CPU와 메모리 사용량을 비교합니다. 재수집하면 기준 시점이 바뀝니다. 프로세스를 종료하거나 서비스를 다시 시작하기 전에 해당 프로세스의 소유 업무와 데이터 손실 가능성, 복구 방법을 확인합니다.

## 호스트 장치 확인

호스트 장치 탭에서 할당된 장치와 VM의 관계를 확인합니다. GPU 또는 vGPU가 있다면 대상 호스트의 프로필 호환성과 게스트 드라이버 인식 상태를 함께 확인합니다.

![호스트 장치와 VM의 연결](../assets/images/gui-europa/tab9.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

메트릭과 프로세스의 수집 시점이 같은지 확인합니다. 수집이 안 된 항목은 측정값 0으로 판단하지 않습니다.

## 이어서 보기

[가상머신](../admin-guide/mold/mold-admin-guide-compute-vm.md) · [경고와 세부 지표](../administration/wall/alerting.md) · [글로벌 설정](../admin-guide/mold/mold-admin-guide-configration-global-settings.md)
