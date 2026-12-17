# GUI 가이드 { .gui-guide }

전산팀이 업무 VM을 배포하려면 Mold에서 시작합니다. 배치할 호스트와 스토리지의 상태가 의심되면 Cube와 Glue에서 먼저 확인하고, 배포 전후의 부하는 Wall에서 비교합니다.

## 업무에 맞는 화면 선택

출발점은 지금 해결하려는 업무에 따라 달라집니다. VM 한 대만 느리다면 Mold의 메트릭에서 시작하고, 여러 서비스가 동시에 느리다면 Wall에서 같은 시간대의 공통 원인을 먼저 찾습니다.

| 업무 | 시작 화면 | 확인할 결과 |
| --- | --- | --- |
| 서버 한 대와 클러스터 상태 점검 | [ABLESTACK HCI](../admin-guide/cube/cube-admin-guide-ablestack-hci.md) · [ABLESTACK VM](../admin-guide/cube/cube-admin-guide-ablestack-vm.md) | 온라인 노드, 스토리지와 센터 VM |
| 업무 VM 배포와 변경 | [가상머신 생성 6단계](europa-create.md) · [VM 작업과 상태 확인](europa-manage.md) | 소유 계정, 실제 배치, 부팅 결과 |
| VM 내부 상태와 데이터 디스크 점검 | [IP 구성·메트릭·프로세스](europa-observe.md) · [데이터 디스크 연결과 분리](europa-data.md) | 수집 시각, NIC와 디스크 연결 |
| 분산 스토리지 점검 | [클러스터 개요](../admin-guide/glue/glue-admin-guide-dashboard.md) · [스토리지 디바이스](../admin-guide/glue/glue-admin-guide-cluster-osds.md) | 모니터, OSD와 데이터 보호 상태 |
| 모니터링과 원인 분석 | [종합 대시보드와 화면 안내](../administration/wall/userinterface-guide.md) · [경고와 세부 지표](../administration/wall/alerting.md) | 최초 발생 시각과 영향받은 자원 |
| 반복 업무 자동화 | [Genie 접속과 실행 권한](../administration/genie/userinterface-guide.md) · [프로젝트·인벤토리·템플릿](../administration/genie/resources.md) | 대상과 실행 기록 |
| 정기 점검과 서비스 복귀 | [ABLESTACK 시스템점검](../administration/system-check.md) · [ABLESTACK HCI 재기동 절차](../administration/system-restart-hci.md) · [ABLESTACK VM 재기동 절차](../administration/system-restart-vm.md) | 정비 전후의 차이와 업무 응답 |

## 관리 화면에 접속하기

사내 관리자가 제공한 HTTPS 주소를 사용합니다. 아래는 Europa의 접속 형태를 보여 주는 예입니다. 프록시나 별도 관리 도메인을 사용한다면 발급된 주소에 맞춥니다. 인증서의 이름과 접속 주소가 다르면 관리자가 신뢰하는 이름과 인증서 구성을 먼저 확인합니다.

### Cube · 호스트와 클러스터

호스트 관리 주소의 19090 포트에서 해당 호스트의 계정으로 로그인합니다. 시스템 메뉴 아래의 ABLESTACK에서 HCI 및 VM 스토리지와 센터 VM 상태를 확인합니다.

![Cube 호스트 로그인](../assets/images/gui-europa/cube-login.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### Mold · 가상화 자원

관리 서버의 18443 포트에서 `/client`를 엽니다. 조직이 지정한 로그인 방식과 계정, 도메인으로 로그인합니다. 여러 프로젝트를 사용하는 경우 화면 상단에서 현재 범위를 확인합니다.

![Mold 포털 로그인](../assets/images/gui-europa/mold-login.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### Glue · 스토리지 서비스

스토리지 관리 주소의 18443 포트를 사용합니다. 로그인 후 선택한 클러스터가 실제 업무 VM의 스토리지와 연결된 곳인지 확인합니다.

![Glue 대시보드 로그인](../assets/images/gui-europa/glue-login.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### Wall · 모니터링

관리 서버의 18081 포트를 사용하는 환경에서는 해당 주소를 열고 조회 계정으로 로그인합니다. 여러 화면에서 같은 시간대와 대상을 선택한 뒤 지표를 비교합니다.

![Wall 로그인](../assets/images/gui-europa/wall-login.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### Genie · 작업 자동화

Mold에서 오토메이션 컨트롤러가 준비된 경우 해당 컨트롤러의 접속 동작을 사용합니다. 포털에 로그인해도 컨트롤러가 배포되지 않았거나 역할에 권한이 없으면 실행 화면을 사용할 수 없습니다.

## 처음 사용하는 기능을 연습할 때

1. 업무와 분리된 시험 계정에서 [템플릿](../admin-guide/mold/mold-admin-guide-image-template.md), [컴퓨트 오퍼링](../admin-guide/mold/mold-admin-guide-offerings-compute-offerings.md), [가상머신용 네트워크](../admin-guide/mold/mold-admin-guide-network-guest-networks.md)의 준비 상태를 확인합니다.
2. [가상머신 생성 6단계](europa-create.md)에서 VM 한 대를 만들고 [IP 구성·메트릭·프로세스](europa-observe.md)에서 실제 상태를 확인합니다.
3. [데이터 디스크 연결과 분리](europa-data.md)에서 시험용 디스크를 연결한 뒤 보존 옵션으로 분리합니다.
4. [이벤트](../admin-guide/mold/mold-admin-guide-events.md)에서 처리 결과를 확인합니다. 실습에서 직접 만든 자원만 식별해 필요한 데이터가 남지 않았을 때 회수합니다.

화면은 역할, 자원의 상태, 서비스 설치 여부에 따라 달라집니다. 입력 창을 보여 주는 예시는 해당 화면에서 선택할 항목을 설명합니다. 실제 변경과 결과를 확인한 실습은 각 단계에 결과를 함께 표시했습니다. 회색으로 가린 주소와 식별자는 자신의 환경에서 확인합니다.

설정 키의 기본값은 [설정](../settings/index.md), 자동화 프로그램은 [API 가이드](../api-guide/index.md), 실제 동작 영상은 [동영상 가이드](../video-guide/index.md)에서 확인합니다.
