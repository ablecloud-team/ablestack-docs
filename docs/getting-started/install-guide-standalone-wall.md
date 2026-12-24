# Standalone용 Wall 모니터링센터 구성 { .getting-started-guide }

[Mold Zone을 활성화](install-guide-standalone-mold.md#standalone-zone-verify)한 뒤 Cube 호스트 한 대와 CCVM의 상태를 Wall에서 수집합니다. Wall 서비스는 배포한 CCVM에서 실행됩니다.

## 1. Cube에서 모니터링 대상 지정 { #standalone-wall-setup }

1. **ABLESTACK 설치 및 구성 단계 → 모니터링센터 구성**을 열고 개요에서 **다음**을 누릅니다. 단계가 대기 중이면 **클라우드센터 구성**이 완료됐는지 확인하고 **상태 새로고침**을 누릅니다.
2. **모니터링 대상 IP 설정**에서 `cluster.json`의 자동 적용 결과를 확인합니다. **호스트 수**는 **1대**입니다. **CCVM 관리 IP**와 **Cube1 관리 IP**가 [IP 주소 작업표](install-guide-standalone-overview.md#standalone-network-plan)와 같은지 대조합니다. 예시는 각각 `192.168.0.10`과 `192.168.0.1`입니다. 프로파일 자동 적용에 실패했다면 실제 IP 주소를 직접 입력합니다.

    ![Wall 모니터링 대상에 CCVM과 Cube 호스트 한 대를 지정한 화면](../assets/images/getting-started/standalone-install/wall-targets-light.png){ .cube-capture-light loading=lazy }
    ![Wall 모니터링 대상에 CCVM과 Cube 호스트 한 대를 지정한 화면](../assets/images/getting-started/standalone-install/wall-targets-dark.png){ .cube-capture-dark loading=lazy }

3. **알림 SMTP 설정**은 이메일 알림을 사용할 때만 적용합니다. **SMTP 구성 하기**를 선택하고 CCVM에서 접근할 수 있는 **SMTP 서버**, **SMTP Port**, **관리자 이메일 주소**, **이메일 비밀번호**를 입력합니다. SMTP 서버에서 TLS가 필수이거나 이메일을 나중에 설정할 경우 여기서는 선택을 해제하고 **다음**을 누릅니다.
4. **설정확인**에서 두 대상 IP와 SMTP 적용 여부를 확인하고 **구성 → 실행**을 누릅니다.
5. **구성** 화면에서 대상 연결 확인, 수집 대상 설정과 완료 상태 반영을 확인합니다. 실패하면 CCVM 실행 상태, 대상 IP 주소와 관리망 연결을 확인하고 **다시 구성**을 누릅니다.
6. **Wall 모니터링센터 구성이 완료되었습니다.**가 표시되면 **완료**를 클릭하고 마법사를 닫습니다. Cube에서 **모니터링센터 구성**이 **완료**인지 확인합니다.

## 2. Wall 첫 로그인과 지표 확인 { #standalone-wall-login }

1. Cube의 **관리 페이지 바로가기 → 모니터링센터**를 엽니다. CCVM 관리 IP가 `192.168.0.10`이면 접속 주소는 `https://192.168.0.10:18081/login`입니다.
2. 사용자 이름 `ablestack`과 초기 비밀번호 `password`로 로그인합니다. 최초 로그인에 표시되는 **비밀번호 업데이트**에서 새 비밀번호를 입력하고 **제출**합니다.

    ![Wall 최초 로그인 후 새 비밀번호를 입력하는 화면](../assets/images/getting-started/hci-wall-setup/password-light.png){ .cube-capture-light loading=lazy }
    ![Wall 최초 로그인 후 새 비밀번호를 입력하는 화면](../assets/images/getting-started/hci-wall-setup/password-dark.png){ .cube-capture-dark loading=lazy }

3. **대시보드 목록 → 01. 종합 대시보드**에서 Mold 상태, Cube 상태와 호스트 수를 확인합니다. **02. 호스트 종합 현황** 또는 호스트 상세 대시보드에서 `ablecube1`의 최근 CPU·메모리 지표를, **06. 클라우드센터 가상머신 상세 현황**에서 CCVM의 최신 지표를 확인합니다.
4. 첫 수집까지 시간이 걸릴 수 있습니다. 지표가 계속 비어 있으면 CCVM에서 Cube 관리 IP로 접근할 수 있는지 확인합니다. Cube의 **모니터링센터 수집 정보 업데이트**에서 대상 IP 주소를 대조합니다.
5. SMTP를 구성했다면 Wall의 **경고 → 콘택트 포인트**에서 수신 이메일 주소를 설정하고 시험 알림이 전달되는지 확인합니다.

Cube와 CCVM 지표를 확인했으면 [설치 완료 확인과 시험 VM 배포](install-guide-standalone-verify.md)로 이동합니다.
