# Standalone 호스트 IPMI 원격 콘솔과 ISO 부팅 { .getting-started-guide }

Standalone으로 설치할 서버의 관리 포트에 접속해 Cube 설치 매체로 한 번만 부팅합니다. 이 가이드에서는 Lenovo 서버의 IPMI(BMC)를 사용했습니다. 서버 제조사에 따라 관리 화면의 이름, 가상 매체 기능과 부팅 단축키가 다를 수 있습니다.

## 접속 전에 확인

| 항목 | 준비할 내용 |
| --- | --- |
| 대상 서버 | 설치할 장비의 자산 번호나 랙 위치, [IPMI 관리 IP 주소](install-guide-standalone-overview.md#standalone-network-plan)와 [OS용 디스크 식별자](install-guide-standalone-overview.md#standalone-hardware-plan)를 장비 목록과 대조합니다. |
| 설치 매체 | 승인된 Europa ISO를 준비합니다. 배포처가 체크섬을 제공하면 ISO의 해시를 대조합니다. |
| 콘솔 접근 | 관리 단말에서 대상 서버의 BMC 관리망에 접속할 수 있고, 원격 콘솔과 전원을 제어할 권한이 있어야 합니다. |
| 작업 영향 | 새 서버 또는 재설치를 승인한 장비인지 확인합니다. 서비스가 실행 중인 서버는 먼저 정비 절차를 적용합니다. |

## IPMI로 원격 콘솔 열기

1. 관리 단말의 브라우저에 작업표의 **IPMI 관리 IP 주소**를 입력해 접속합니다. Cube 설치를 마친 뒤에는 **호스트 관리 IP**로 Cube 웹 콘솔에 접속합니다.
2. XClarity Controller 로그인 화면에 장비 관리 계정으로 로그인합니다. 로그인 후 장비 모델과 일련번호 또는 자산 번호를 대조해 작업 대상이 맞는지 확인합니다.
3. **Home → Remote Console Preview**에서 콘솔 실행 아이콘을 누릅니다. 새 콘솔에서 화면을 볼 수 있고 키보드 입력이 전달되는지 확인합니다.

![Lenovo XClarity Controller의 원격 콘솔 실행 위치](../assets/images/getting-started/hci-cube-install/ipmi-remote-console.jpg){ loading=lazy }

## 설치 매체 연결과 일회성 부팅

1. **물리 USB를 사용할 때**는 승인된 Europa ISO가 들어 있는 부팅 USB를 대상 서버에 연결합니다.
2. **가상 매체를 사용할 때**는 BMC에 해당 기능이 있는지 확인하고, 원격 콘솔의 Media 또는 Virtual Media에서 ISO를 읽기 전용 CD/DVD로 연결합니다. 연결 상태가 표시되는지 확인한 뒤 부팅합니다.
3. 서버를 정비 절차에 따라 켜거나 재부팅합니다. Lenovo 화면에서 **F12: One Time Boot Device**가 보이면 콘솔에 초점을 두고 F12를 누릅니다. 키가 브라우저에 잡히면 콘솔의 키보드 메뉴를 사용합니다.
4. 일회성 부팅 장치 목록에서 연결한 **UEFI USB 또는 가상 CD/DVD**를 선택합니다. 운영 디스크나 PXE 항목은 작업표에 지정한 경우에만 선택합니다. 일회성 부팅을 쓰면 설치 후 서버의 기본 부팅 순서를 유지하기 쉽습니다.
5. ISO 선택 메뉴가 표시되면 승인된 설치 이미지를 선택합니다. 화면 예시의 파일명은 **ABLESTACK-Europa-v4.10.0.iso**입니다. ISO의 설치 메뉴가 표시되면 Europa 설치 항목을 선택합니다.

![ABLESTACK Europa 4.10.0 ISO를 선택한 부팅 메뉴 예시](../assets/images/getting-started/hci-cube-install/europa-iso-boot.jpg){ loading=lazy }

!!! tip "빈 화면이나 No Signal"
    POST와 해상도 전환 과정에서는 원격 화면이 잠시 비거나 다시 연결될 수 있습니다. 전원 상태와 부팅 경과를 확인하세요. 부팅 메뉴에 설치 매체가 없거나 기존 OS가 부팅된 경우에는 매체 연결과 일회성 부팅 장치를 먼저 확인합니다.

**ABLESTACK EUROPA INSTALLATION** 화면이 표시되면 [Cube OS 설치](install-guide-standalone-os.md)로 진행합니다.
