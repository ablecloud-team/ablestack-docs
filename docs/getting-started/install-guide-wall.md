# HCI용 Wall 모니터링센터 구성 { .getting-started-guide }

Mold Zone 구성을 마친 뒤 Cube에서 Wall 모니터링센터를 구성합니다. 새 클라우드센터 가상머신(CCVM)을 배포한 환경은 아래 절차로 클라우드센터, Cube 호스트와 스토리지센터를 등록합니다. 기존 Mold에 연결한 환경은 [공용 Wall에 HCI 연결](#hci-shared-wall)로 이동합니다.

## 모니터링센터 구성 { #configure-wall }

[HCI용 Mold 초기 로그인과 Zone 구성](install-guide-mold.md#register-mold-infrastructure)을 완료하고, Mold에서 Zone과 Cube 호스트, 시스템 VM의 상태를 확인합니다. 클라우드센터 가상머신(CCVM)과 각 스토리지센터 가상머신(SCVM)이 실행 중이고, CCVM의 관리망에서 각 Cube와 SCVM의 관리 IP에 연결할 수 있어야 합니다.

### 1. Cube에서 구성 마법사 열기

1. 클러스터 구성에 사용한 Cube 호스트의 웹 콘솔에 로그인하고 **ABLESTACK** 메뉴를 엽니다.
2. **ABLESTACK 설치 및 구성 단계**에서 **모니터링센터 구성**을 클릭합니다. 현재 단계가 표시되지 않으면 앞선 클라우드센터 구성과 Mold Zone 구성이 끝났는지 확인하고 Cube의 **상태 새로고침**을 클릭합니다.
3. **Wall 모니터링 구성 마법사** 개요에서 수집 대상과 SMTP 준비 항목을 확인하고 **다음**을 클릭합니다.

### 2. 모니터링 대상 IP 확인

**모니터링 대상 IP 설정**에서 Cube는 앞서 저장한 `cluster.json`의 호스트 수와 관리 IP를 불러옵니다. **cluster.json의 모니터링 대상 IP를 자동으로 적용했습니다.**가 표시되면 값이 실제 구성과 일치하는지 확인합니다. 자동 불러오기에 실패했거나 값이 비어 있으면 [HCI IP 주소 작업표](getting-started-overview.md#network-plan)를 기준으로 직접 입력합니다.

1. **호스트 수**를 확인합니다. 아래 예시는 Cube 호스트 **3대**입니다. 호스트 수를 변경하면 Cube와 SCVM의 입력 행도 바뀌므로 변경 후 각 행의 값을 다시 확인합니다.
2. **클라우드센터 VM**에 Mold를 배포한 CCVM의 관리 IP를 입력합니다. 예시에서는 `192.168.0.10`입니다.
3. **Cube 호스트**와 **스토리지센터 VM**에서 동일한 순번에 해당 호스트와 그 호스트에 배포한 SCVM의 관리 IP를 입력합니다. SCVM 값은 **관리 IP**를 사용합니다. PN·CN·HPN은 앞선 [스토리지 네트워크 구성](install-guide-cube-network.md#storage-network)에 사용한 IP 주소입니다.

| 순서 | Cube 호스트명 | Cube 관리 IP | SCVM 관리 IP |
| --- | --- | --- | --- |
| 1 | `ablecube1` | `192.168.0.1` | `192.168.0.11` |
| 2 | `ablecube2` | `192.168.0.2` | `192.168.0.12` |
| 3 | `ablecube3` | `192.168.0.3` | `192.168.0.13` |

아래로 스크롤해 **Cube 호스트**와 **스토리지센터 VM**의 IP 주소가 같은 순번으로 배정됐는지 확인합니다. 관리 IP 입력란에는 `192.168.0.10`처럼 IPv4 주소만 입력합니다. 각 IP 주소를 확인한 뒤 **다음**을 클릭합니다.

[![Cube와 각 호스트에 대응하는 SCVM 관리 IP](../assets/images/getting-started/hci-wall-setup/target-scvm-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-wall-setup/target-scvm-light.png){ .glightbox data-type="image" data-width="min(80vw, 1040px)" data-gallery="hci-wall-light" }
[![Cube와 각 호스트에 대응하는 SCVM 관리 IP](../assets/images/getting-started/hci-wall-setup/target-scvm-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-wall-setup/target-scvm-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1040px)" data-gallery="hci-wall-dark" }

### 3. 알림 SMTP 설정

**알림 SMTP 설정**은 선택 사항입니다. 이메일 알림을 지금 구성하려면 **SMTP 구성 하기**를 선택하고 아래 값을 입력합니다.

| 항목 | 입력할 값 |
| --- | --- |
| SMTP 서버 | CCVM에서 접근할 수 있는 메일 서버의 IP 또는 DNS 이름 |
| SMTP Port | 메일 서버에서 지정한 SMTP 포트 |
| 관리자 이메일 주소 | 알림을 발송할 메일 계정의 이메일 주소 |
| 이메일 비밀번호 | 해당 메일 계정의 인증 비밀번호 |

현재 마법사는 TLS를 요구하는 SMTP 서버 연결을 지원하지 않습니다. 이 단계에서 이메일을 설정하지 않을 경우 기본값인 미선택 상태로 **다음**을 클릭합니다. 이메일 수신자 지정과 알림 테스트는 구성 후 Wall의 **경고 → 콘택트 포인트**에서 진행합니다. [Wall 경고와 알림 관리](../administration/wall/alerting.md)

### 4. 설정 검토 및 실행

1. **설정확인**에서 클라우드센터 VM, Cube 호스트, 스토리지센터 VM의 관리 IP와 **SMTP 구성 여부**를 검토합니다. 변경할 값이 있으면 **이전**으로 돌아가 수정합니다.
2. **구성**을 클릭합니다. **모니터링센터 대시보드 구성 진행** 창에서 **실행**을 클릭합니다.
3. Cube가 대상의 네트워크 연결을 검사하고, Wall·Netdive와 관련 서비스의 구성 및 실행 상태를 검증한 뒤, 전체 호스트에 모니터링 구성 완료 상태를 반영합니다. SMTP를 선택한 경우 설정도 이 과정에서 적용합니다.
4. 세 단계가 모두 완료되면 하단의 **완료**를 클릭합니다. 마지막 **완료** 단계에서 안내를 확인하고 다시 **완료**를 클릭하여 Cube 화면으로 돌아갑니다.

[![연결 검사, 서비스 검증과 완료 상태 반영이 모두 완료된 화면](../assets/images/getting-started/hci-wall-setup/completed-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-wall-setup/completed-light.png){ .glightbox data-type="image" data-width="min(80vw, 1040px)" data-gallery="hci-wall-light" }
[![연결 검사, 서비스 검증과 완료 상태 반영이 모두 완료된 화면](../assets/images/getting-started/hci-wall-setup/completed-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-wall-setup/completed-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1040px)" data-gallery="hci-wall-dark" }

구성이 실패하면 진행 화면에서 실패한 단계와 오류 메시지를 확인합니다. 연결 검사 실패는 관리 IP, 관리망 연결과 대상 VM의 실행 상태부터 확인합니다. 원인을 해결한 뒤 **다시 구성**을 클릭합니다.

### 5. Wall 접속과 최초 로그인

1. Cube 화면에서 모니터링센터 구성 단계가 **완료**로 표시되는지 확인합니다.
2. **관리 페이지 바로가기 → 모니터링센터**를 클릭합니다. Wall은 CCVM의 관리 IP와 HTTPS 포트 `18081`을 사용합니다. 위 예시에서 로그인 주소는 `https://192.168.0.10:18081/login`입니다.
3. **ABLESTACK Wall** 로그인 화면에서 **이메일 또는 사용자 이름**에 `ablestack`, **비밀번호**에 초기 비밀번호 `password`를 입력하고 **로그인**을 누릅니다.
4. 최초 로그인 시 **비밀번호 업데이트** 화면이 열립니다. **새 비밀번호**와 **새 비밀번호 확인**에 같은 값을 입력하고 **제출**을 클릭합니다. 이후에는 변경한 비밀번호로 로그인합니다.

### 6. 종합 대시보드와 수집 상태 확인

1. Wall에서 **대시보드 목록 → 01. 종합 대시보드**를 엽니다. 시간 범위를 최근 구간으로 설정하고 새로고침합니다.
2. **Mold 상태**, **Cube 상태**, **Glue 상태**를 확인합니다. **호스트 현황**의 전체·실행 대수가 Mold와 일치하는지 확인합니다. 이 가이드의 예시는 전체 3대, 실행 3대입니다. 시스템 VM과 사용자 VM의 수는 배포 현황과 비교합니다.
3. **02. 호스트 종합**과 **03. 호스트 상세**에서 `ablecube1`~`ablecube3`을 각각 찾고, CPU와 메모리 지표에 구성 이후의 값이 들어오는지 확인합니다.
4. **05. 스토리지센터**와 **06. 클라우드센터**에서 스토리지 사용률·장치 상태와 클라우드센터의 상태·최근 지표를 확인합니다. 이메일 알림을 설정했다면 지정한 수신자에게 시험 알림이 도착하는지도 확인합니다.

[![Mold, Cube, Glue 상태와 호스트 3대가 표시된 Wall 종합 대시보드](../assets/images/getting-started/hci-wall-setup/dashboard-light.jpg){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-wall-setup/dashboard-light.jpg){ .glightbox data-type="image" data-width="min(80vw, 1200px)" data-gallery="hci-wall-light" }
[![Mold, Cube, Glue 상태와 호스트 3대가 표시된 Wall 종합 대시보드](../assets/images/getting-started/hci-wall-setup/dashboard-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-wall-setup/dashboard-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1200px)" data-gallery="hci-wall-dark" }

최초 수집 전에는 일부 패널이 비어 있을 수 있습니다. 잠시 뒤 최근 시간 범위에서 다시 확인합니다. 특정 호스트만 표시되지 않으면 그 호스트와 SCVM의 관리 IP 및 연결 상태를 확인합니다. 전체 패널의 데이터가 갱신되지 않으면 대시보드 시간 범위와 Wall 수집 서비스 상태를 확인합니다.

Wall의 수집 상태를 확인한 뒤 [ABLESTACK 구성 체크리스트](checklist.md#operational-handover)와 [시험 VM 배포](checklist.md#test-vm)를 진행합니다. 패널별 지표는 [종합 대시보드 화면 안내](../administration/wall/userinterface-guide.md)에서 확인할 수 있습니다.

## 공용 Wall에 HCI 연결 { #hci-shared-wall }

1. [기존 Mold 등록](install-guide-mold.md#hci-existing-mold)을 완료한 새 HCI의 Cube에서 **모니터링센터 구성**을 엽니다. 클러스터 표시 이름과 Cube·SCVM 관리 IP를 대조하고 **수집 대상 프로필 다운로드**로 `wall-monitoring-profile.json`을 받습니다.
2. 공용 Wall을 운영하는 Cube에서 **ABLESTACK → 관리 도구 → 모니터링 대상 클러스터 추가**를 엽니다. 받은 프로필을 첨부하고 Cube·SCVM 관리 IP를 대조한 뒤 **수집 대상 등록**을 누릅니다.
3. **Wall에서 클러스터 지표 수집을 확인했습니다.**가 표시되면 **등록 확인서 다운로드**로 `wall-monitoring-receipt.json`을 받습니다. 새 HCI의 Cube 모니터링센터 구성 화면에 확인서를 첨부하고 **구성 완료**를 누릅니다.
4. 운영 Wall에서 추가한 Cube 호스트와 스토리지센터의 최신 지표가 표시되는지 확인하고 [ABLESTACK 구성 체크리스트](checklist.md#operational-handover)의 인수 점검을 진행합니다.
