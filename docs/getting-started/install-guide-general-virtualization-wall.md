# VM용 Wall 모니터링센터 구성 { .getting-started-guide }

[Mold에 VM 클러스터를 등록](install-guide-general-virtualization-mold.md#vm-zone-verify)한 뒤 Wall에서 클라우드센터와 Cube 호스트의 상태를 수집합니다. 새 CCVM을 배포한 경우 아래 모니터링센터 구성 절차를 사용하고, [기존 Mold를 연결한 경우](install-guide-general-virtualization-mold.md#vm-existing-mold)에는 [공용 Wall 연결](#vm-shared-wall)로 이동합니다. GFS2 펜싱, 잠금과 마운트 상태는 Cube의 **VM 스토리지(GFS2)**에서 확인합니다.

## 1. Cube에서 모니터링 대상 등록 { #vm-wall-setup }

1. 로컬 CCVM을 배포한 환경에서는 Cube의 **ABLESTACK 설치 및 구성 단계 → 모니터링센터 구성**을 열고 개요에서 **다음**을 누릅니다. 구성 항목이 나타나지 않으면 클라우드센터 구성 완료 여부를 확인하고 **상태 새로고침**을 클릭합니다.
2. **모니터링 대상 IP 설정**에서 `cluster.json`의 자동 적용 결과를 검토합니다. **호스트 수**를 실제 대수로 지정하고, **CCVM 관리 IP**와 각 **Cube 호스트**의 관리 IP가 작업표와 일치하는지 확인합니다. 호스트 수를 변경하면 입력값이 초기화될 수 있으므로 IP 주소를 다시 확인합니다. 아래는 CCVM `192.168.0.10`과 Cube `192.168.0.1`~`192.168.0.3`의 3대 예시입니다.
3. **알림 SMTP 설정**은 이메일 알림을 쓸 때만 선택합니다. **SMTP 구성 하기**를 선택한 경우 CCVM에서 접근 가능한 SMTP 서버, 포트, 발신에 사용할 관리자 이메일과 인증 비밀번호를 지정합니다. SMTP 서버에서 TLS가 필수이거나 이메일을 나중에 설정할 경우에는 이 화면에서 선택을 해제하고 **다음**을 누릅니다. 이메일 설정은 Wall 구성 후 운영 환경에 맞게 적용합니다.
4. **설정확인**에서 대상 IP 주소와 SMTP 적용 여부를 확인한 뒤 **구성**을 누릅니다. 확인 창에서 **실행**을 클릭합니다.
5. **구성**에서 대상의 네트워크 연결, 모니터링 서비스의 수집 대상 설정, 호스트에 완료 상태 반영이 모두 성공했는지 확인합니다. 실패한 경우 대상의 IP와 관리망 연결, CCVM 실행 상태부터 확인한 뒤 **다시 구성**을 실행합니다.
6. 진행 화면에서 **Wall 모니터링센터 구성이 완료되었습니다.**를 확인한 뒤 **완료**를 클릭합니다. 마지막 **완료** 화면을 닫고, Cube의 설치 및 구성 단계에서 **모니터링센터 구성**이 **완료**인지 확인합니다.

[![CCVM과 Cube 호스트 세 대의 관리 IP를 불러온 모니터링 대상 입력 화면](../assets/images/getting-started/vm-install/wall-targets-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/vm-install/wall-targets-light.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-light" }
[![CCVM과 Cube 호스트 세 대의 관리 IP를 불러온 모니터링 대상 입력 화면](../assets/images/getting-started/vm-install/wall-targets-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/vm-install/wall-targets-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-dark" }

### 기존 Mold와 공용 Wall에 연결하는 경우 { #vm-shared-wall }

1. 새 VM 클러스터에서 **모니터링센터 구성**을 엽니다. **클러스터 표시 이름**과 **Cube 관리 IP**를 확인하고 **수집 대상 프로필 다운로드**를 클릭합니다.
2. 공용 Wall을 운영하는 클러스터의 Cube 웹 콘솔에서 **관리 도구 → 모니터링 대상 클러스터 추가**를 엽니다. 새 VM 클러스터에서 받은 **수집 대상 프로필**(`wall-monitoring-profile.json`)을 첨부합니다.
3. 표시 이름과 관리 IP가 맞는지 확인하고 **수집 대상 등록**을 클릭합니다. **Wall에서 클러스터 지표 수집을 확인했습니다.**가 표시되면 **등록 확인서 다운로드**를 클릭합니다.
4. 새 VM 클러스터의 **모니터링센터 구성**에서 **운영 클러스터에서 받은 등록 확인서**(`wall-monitoring-receipt.json`)를 첨부하고 **구성 완료**를 누릅니다. 공용 Wall에 등록한 클러스터의 최신 지표가 표시되는지 확인합니다.

## 2. Wall 최초 로그인과 수집 확인 { #vm-wall-login }

1. Cube에서 **관리 페이지 바로가기 → 모니터링센터**를 선택합니다. 로컬 CCVM을 사용하는 예시 주소는 `https://192.168.0.10:18081/login`입니다.
2. 처음 배포한 Wall의 기본 사용자 이름은 `ablestack`, 초기 비밀번호는 `password`입니다. **로그인** 후 **비밀번호 업데이트** 화면에서 새 비밀번호를 입력하고 **제출**을 누릅니다. 이미 운영 중인 공용 Wall에는 기존 모니터링센터 주소와 운영 계정으로 로그인합니다.
3. **대시보드 목록 → 01. 종합 대시보드**에서 **Mold 상태**, **Cube 상태**와 호스트 수를 확인합니다. **02. 호스트 종합** 또는 **03. 호스트 상세**에서 설치에 참여한 실제 호스트를 찾아 CPU와 메모리의 최근 수집 시각을 확인합니다.
4. **06. 클라우드센터**에서 CCVM의 상태와 최근 지표를 확인합니다. GFS2의 디스크 경로가 의심되면 Cube에서 [공유 스토리지 상태](install-guide-general-virtualization-gfs.md#vm-gfs-ready)를 확인하고 외장 스토리지 화면에서 설계한 경로 수와 대조합니다.
5. SMTP를 구성한 경우 Wall에서 **경고 → 콘택트 포인트**를 열어 이메일 수신자를 지정합니다. 시험 알림이 수신되는지 확인합니다.

![Wall 최초 로그인 후 새 비밀번호를 입력하는 화면](../assets/images/getting-started/hci-wall-setup/password-light.png){ .cube-capture-light loading=lazy }
![Wall 최초 로그인 후 새 비밀번호를 입력하는 화면](../assets/images/getting-started/hci-wall-setup/password-dark.png){ .cube-capture-dark loading=lazy }

Cube와 Mold 설치 직후에는 Mold에 Wall 연결 또는 지표 수집 대기 메시지가 표시될 수 있습니다. Wall 구성 완료 후 **관리 페이지 바로가기 → 모니터링센터**를 열고 최근 시각의 지표를 조회합니다. 이미 등록한 호스트의 지표가 비어 있으면 CCVM에서 호스트 관리 IP로 연결되는지 확인한 뒤 Cube의 **모니터링센터 수집 정보 업데이트**에서 대상을 대조합니다.

## 3. VM 설치 완료 확인 { #vm-installation-check }

Wall에서 최신 지표를 확인했다면 [VM 설치 완료 확인과 시험 VM 배포](install-guide-general-virtualization-verify.md)로 이동합니다.
