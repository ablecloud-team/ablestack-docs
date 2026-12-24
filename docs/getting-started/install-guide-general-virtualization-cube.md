# VM 호스트 설치 후 설정 { .getting-started-guide }

Cube 설치를 마친 호스트에서 관리 네트워크와 라이선스를 준비하고, **ABLESTACK-VM** 클러스터 프로파일을 적용합니다. 신규 설치에서는 첫 호스트에서 공통 파일을 만든 뒤 나머지 호스트에 적용합니다.

## 1. 첫 웹 콘솔 로그인과 비밀번호 변경 { #vm-cube-os }

각 호스트에서 [ISO 부팅](install-guide-general-virtualization-ipmi.md)과 [Cube OS 설치](install-guide-general-virtualization-os.md)를 완료한 뒤 진행합니다.

1. 자동 재부팅이 끝나면 IPMI 콘솔의 **Web console:** 줄에 표시된 접속 URL을 브라우저에서 엽니다. 예시 첫 호스트의 주소는 `https://192.168.0.1:19090/`입니다.
2. **사용자 이름**에 `root`, **비밀번호**에 초기 비밀번호 `password`를 넣고 로그인합니다. 각 호스트에서 최초 로그인 시 표시되는 화면에서 **Current password**에 초기 비밀번호를 입력하고, **New password**와 **Retype new password**에 새 비밀번호를 같은 값으로 입력합니다.
3. 변경한 비밀번호로 로그인해 **시스템 → 개요**에서 호스트명과 버전을 확인합니다. **네트워킹 → 연결장치**에서 OS를 설치할 때 관리 IP를 지정한 NIC를 찾습니다. 이후 Cube 로그인과 Mold의 호스트 등록에는 변경한 비밀번호를 사용합니다.
4. 접속이 되지 않으면 IPMI 콘솔에서 현재 IP와 기본 경로를 확인합니다. 관리 단말이 해당 관리망과 포트에 연결할 수 있는지 대조합니다.

## 2. 관리 네트워크와 스토리지 연결 { #vm-cube-network }

!!! warning "관리망 변경 중 원격 콘솔 유지"
    본드와 브리지에 업링크를 옮기면 웹 콘솔 접속이 끊길 수 있습니다. 각 호스트의 IPMI 콘솔을 열어 두고 원래 관리 IP, 접두 길이, 게이트웨이, DNS와 스위치 포트를 기록합니다. 한 호스트의 관리 접속을 확인한 뒤 다음 호스트로 이동합니다.

### 관리 NIC를 본드에 연결

1. **Cube → 네트워킹 → 연결장치 → 본드 추가**를 열고 **이름**에 `bond0`을 입력합니다.
2. 관리망 이중화를 구성하려면 **연결장치**에서 관리 NIC 두 개를 선택합니다. 두 포트의 관리 VLAN을 대조하고, 활성·대기 방식에는 **활성 백업**, 링크 집성을 사용하면 스위치 LACP와 일치하는 **802.3ad**를 선택합니다. 단일 NIC 환경은 관리 포트 하나를 선택합니다. 이 경우 링크 장애가 나면 관리 접속이 끊깁니다.
3. **추가**를 누르고 `bond0`의 하위 포트에 계획한 NIC가 표시되는지 확인합니다. 전용 iSCSI 포트는 해당 스토리지 망에서 사용하도록 분리합니다.

아래 화면은 관리 NIC를 한 개 선택한 예시입니다. 이중화 환경에서는 같은 본드에 두 번째 관리 NIC가 포함됐는지 확인합니다.

![본드 추가 화면에서 이름과 관리 NIC를 선택하는 위치](../assets/images/getting-started/hci-cube-network/management-bond-light.png){ .cube-capture-light loading=lazy }
![본드 추가 화면에서 이름과 관리 NIC를 선택하는 위치](../assets/images/getting-started/hci-cube-network/management-bond-dark.jpg){ .cube-capture-dark loading=lazy }

### 관리 브리지에 IP 설정

1. **네트워킹 → 연결장치 → 브릿지 추가**를 선택합니다. **이름**에 `bridge0`을 넣고 **포트**에 `bond0`을 지정한 뒤 **추가**를 클릭합니다.
2. `bridge0`을 열어 포트가 `bond0`인지 확인합니다. **IPv4 → 편집**에서 설치 때 사용한 실제 관리 IP와 접두 길이, 게이트웨이, DNS를 확인합니다. 자동으로 옮겨오지 않은 값은 작업표에서 확인해 입력합니다. 이전 NIC나 본드에 같은 IP 주소와 기본 경로가 중복으로 남아 있으면 IPMI 콘솔에서 해당 프로파일을 정리합니다.
3. IPv4 전용 환경은 **IPv6 → 편집 → 사용 안 함**으로 지정합니다. IPv6 관리망을 사용하는 환경은 승인된 설정을 입력합니다.
4. 별도 브라우저 탭에서 관리 IP로 다시 접속해 기본 경로, DNS 조회와 NTP 접근을 확인합니다. 이중화 구성은 두 포트의 링크 상태를 확인하고, 승인된 점검 시간에 한쪽 링크가 끊겨도 관리 접속이 유지되는지 확인합니다.
5. OVS로 이미 구성된 호스트에서는 관리망에 연결된 실제 OVS 브리지 이름, 업링크와 관리 IP를 같은 기준으로 확인합니다. 예를 들어 해당 브리지 이름이 `ovsbr0`이면 이후 CCVM의 관리네트워크와 Mold의 관리 트래픽 레이블에 `ovsbr0`을 지정합니다.

![관리 브리지 bridge0의 포트로 bond0을 지정하는 화면](../assets/images/getting-started/hci-cube-network/management-bridge-light.png){ .cube-capture-light loading=lazy }
![관리 브리지 bridge0의 포트로 bond0을 지정하는 화면](../assets/images/getting-started/hci-cube-network/management-bridge-dark.jpg){ .cube-capture-dark loading=lazy }

### 게스트망과 외장 스토리지 연결 확인

1. Public 또는 게스트 네트워크를 별도로 구성했다면 각 호스트의 브리지에 설계한 업링크가 연결됐는지, 스위치에서 필요한 VLAN을 전달하는지 확인합니다. Mold에 입력할 KVM 트래픽 레이블과 실제 브리지 이름을 [VM 작업표](install-guide-general-virtualization-overview.md#vm-network-plan)에 기록합니다.
2. 전용 iSCSI 망을 사용하는 경우 **네트워킹 → 연결장치**에서 스토리지 NIC 또는 본드의 **IPv4 → 편집**을 엽니다. 수동 IP 설정에서 해당 호스트에 배정한 전용 IP와 접두 길이를 입력합니다. 게이트웨이 항목은 스토리지 망 설계에 따라 적용하고 기본 경로는 관리망에 유지합니다.
3. [FC 또는 iSCSI 연결](install-guide-general-virtualization-gfs.md#vm-san-connect)에서 해당하는 연결과 LUN 인식 절차를 진행합니다. GFS2 파일시스템은 라이선스와 클러스터 구성 준비, 시간 동기화 확인을 마친 뒤 생성합니다.

!!! note "Broadcom NIC에서 격리 게스트망을 사용하는 경우"
    OVS가 필요한 환경은 사이트에서 승인한 브리지와 드라이버 조합을 사전에 준비합니다. OVS의 업링크가 확인되면 이후의 CCVM 관리 브리지 및 Mold KVM 트래픽 레이블에도 같은 이름을 적용합니다.

## 3. 호스트별 라이선스 등록 { #vm-license }

각 Cube 호스트에서 관리망 연결을 확인한 뒤 제조사 **ABLECLOUD가 발급한 라이선스 파일**을 등록합니다. 발급 방법, 적용 대상과 사용 기간은 ABLECLOUD 고객 지원에 문의합니다. 발급 파일을 등록할 호스트와 대응시켜 작업표에 기록합니다.

1. 대상 호스트의 Cube 웹 콘솔에서 **ABLESTACK**을 엽니다. 상단 **라이선스 관리** 또는 **ABLESTACK 설치 및 구성 단계 → 라이선스 등록**을 누릅니다.
2. **라이선스 관리 → 파일 선택**에서 대상 호스트에 적용할 파일을 선택합니다. 파일 선택 창을 닫으면 **라이선스 파일** 옆에 올바른 파일명이 표시되는지 확인한 뒤 **등록**을 누릅니다.
3. **라이선스가 성공적으로 등록되었습니다.**가 표시되면 **시작일**과 **만료일**을 확인하고 **완료**를 누릅니다. Cube에서 **라이선스 등록**은 **완료**, **라이선스 상태**는 **정상**으로 표시됩니다.
4. 클러스터에 참여하는 나머지 호스트에도 적용합니다. 등록에 실패하면 오류 메시지와 발급 안내를 보고 대상 호스트, 파일, 유효 기간과 호스트 시간을 대조합니다.

[![등록 완료 메시지와 라이선스 시작일·만료일](../assets/images/getting-started/hci-cube-license/license-success-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-cube-license/license-success-light.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-license-light" }
[![등록 완료 메시지와 라이선스 시작일·만료일](../assets/images/getting-started/hci-cube-license/license-success-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-cube-license/license-success-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-license-dark" }

## 4. 첫 호스트에서 클러스터 구성 준비 { #vm-cluster-first-host }

1. 예시의 1번 호스트 `ablecube1`에서 **ABLESTACK → 클러스터 구성 준비**를 열고 개요에서 **다음**을 누릅니다.
2. **클러스터 종류**에서 **ABLESTACK-VM**을 선택합니다. **SSH KEY 파일**에서 **신규 생성**을 선택하고 **다음**을 누릅니다.
3. **클러스터 구성 파일**에서 **클러스터 호스트 구분**을 **신규 클러스터 호스트**, **구성 파일 준비 방식**을 **신규 생성**으로 선택합니다. **현재 호스트**가 웹 콘솔에 접속한 장비 이름과 같은지 확인합니다.
4. **스토리지 네트워크 전용**은 분리된 iSCSI 망을 사용하는 경우 켭니다. 해당 호스트 행의 **스토리지 전용 IP**에는 실제 스토리지 인터페이스의 IP를 입력합니다. FC로 연결하거나 별도 IP 스토리지망을 사용하지 않는 경우 이 설정은 **미사용**으로 둡니다.
5. **클라우드센터 구성 방식**에서 새 Mold는 **이 클러스터에 클라우드센터 배포**를 선택합니다. 기존 Mold를 사용하는 경우 **기존 클라우드센터 연결**을 선택하고 **기존 클라우드센터 HTTPS 주소**와 필요 시 운영 클러스터 이름을 입력합니다.
6. **클러스터 구성 호스트 수**에 실제 설치 대수를 입력합니다. 예시 순서는 `ablecube1` `192.168.0.1`, `ablecube2` `192.168.0.2`, `ablecube3` `192.168.0.3`입니다. 1대 구성은 첫 호스트만, 2대 구성은 처음 두 호스트만 입력합니다. 실제 호스트명과 IP가 각 서버 설정과 일치해야 합니다.
7. 로컬 CCVM을 배포하는 경우 **CCVM 관리 IP**에 예약 IP 주소를 입력합니다. **관리 NIC CIDR**, **Gateway**, **DNS**를 실제 관리망의 값으로 지정합니다. 예시는 각각 `192.168.0.10`, `24`, `192.168.0.254`, `192.168.0.53`입니다.

[![클러스터 종류에서 ABLESTACK-VM을 선택한 화면](../assets/images/getting-started/vm-install/cube-vm-type-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/vm-install/cube-vm-type-light.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-light" }
[![클러스터 종류에서 ABLESTACK-VM을 선택한 화면](../assets/images/getting-started/vm-install/cube-vm-type-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/vm-install/cube-vm-type-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-dark" }

### 시간서버 지정 { #vm-cluster-time }

**시간서버** 화면에서 [사이트의 NTP 계획](install-guide-general-virtualization-overview.md#vm-ntp-plan)을 적용합니다. **외부 시간서버**는 클러스터 밖에 있는 NTP 서버의 호스트명 또는 IP 주소를 넣는 항목이므로, 폐쇄망의 내부 NTP 서버도 여기에 입력합니다.

- **외부 NTP 접속이 가능한 사이트**는 **외부 시간서버**에 승인된 외부 NTP의 호스트명 또는 IP를 입력합니다.
- **폐쇄망에 내부 NTP 서버가 있는 사이트**는 같은 칸에 내부 NTP의 호스트명 또는 IP를 입력합니다. 문서의 예시는 `192.168.0.54`입니다.
- **별도 서버 없이 Cube 로컬 NTP를 사용하는 사이트**는 첫 호스트에서 **외부 시간서버**를 비워 두고 다음의 3대 이상 구성을 적용합니다.

#### Cube 호스트가 3대 이상인 경우

1. **현재 Host**에서 1번 호스트를 **Master Server**, 2번 호스트를 **Second Server**, 3번 이후 호스트를 **Other Server**로 지정합니다.
2. **시간서버 #1**에는 Master의 관리 IP, **시간서버 #2**에는 Second의 관리 IP를 입력합니다. 예시는 `ablecube1`의 `192.168.0.1`과 `ablecube2`의 `192.168.0.2`입니다. 자동 입력된 값이 실제 관리 IP와 일치하는지 확인합니다.
3. 별도 NTP가 없는 경우에는 두 로컬 시간서버의 시스템 시각을 같은 현장 기준으로 먼저 맞춥니다. Master와 Second를 차례로 준비한 뒤 나머지 호스트가 두 로컬 서버를 참조하도록 구성합니다. 로컬 NTP를 사용하는 동안에는 외부 표준시와의 오차도 운영 시 확인합니다.

아래 화면은 별도 내부 NTP를 사용할 수 있는 3대 구성의 입력 예시입니다.

[![시간서버 화면에서 Master Server와 내부 NTP 및 Cube 관리 IP 주소를 지정한 예시](../assets/images/getting-started/hci-cube-cluster/cluster-time-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-time-light.png){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="vm-ntp-light" }
[![시간서버 화면에서 Master Server와 내부 NTP 및 Cube 관리 IP 주소를 지정한 예시](../assets/images/getting-started/hci-cube-cluster/cluster-time-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-time-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="vm-ntp-dark" }

#### Cube 호스트가 1~2대인 경우 { #vm-ntp-fewer-than-three }

호스트가 3대 미만이면 마법사의 Cube 로컬 NTP 구성을 사용할 수 없습니다. 모든 호스트에서 접근할 수 있는 별도 시간서버를 먼저 준비합니다.

1. 외부 NTP가 허용된 사이트는 승인된 외부 NTP를 사용합니다. 폐쇄망은 관리망의 기존 사내 NTP를 사용합니다. 사내 NTP도 없다면 별도 관리 서버 또는 NTP를 제공하는 장비에 내부 NTP 서비스를 준비합니다. 이 서비스는 **신규 VM 클러스터나 CCVM이 아직 배포되지 않았을 때도** 동작해야 합니다.
2. 같은 NTP 서버에 각 Cube 호스트에서 접근할 수 있는지 확인합니다. 서버 이름을 입력할 경우 이름 해석을 확인하고, 네트워크와 방화벽에서 Cube 관리망의 NTP 요청이 서버의 UDP 123에 도달할 수 있도록 설정합니다.
3. 각 호스트의 **현재 Host**를 **Other Server**로 선택합니다. **외부 시간서버**와 필수 입력인 **시간서버 #1**에는 확보한 주 NTP의 호스트명 또는 IP를 입력합니다. 예를 들어 내부 NTP를 사용한다면 두 칸에 모두 `192.168.0.54`를 입력합니다. 기존 설정에서 Cube의 관리 IP가 자동으로 들어오면 해당 NTP 서버의 호스트명 또는 IP 주소로 교체합니다.
4. 별도 보조 NTP가 있으면 **시간서버 #2**에 지정합니다. 보조 서버가 없으면 자동으로 들어간 Cube 관리 IP를 지우고 칸을 비웁니다. **설정확인**에서 첫 번째와 두 번째 시간서버 값, **Other Server** 역할을 한 번 더 확인합니다.

아래 예시는 주 NTP가 한 개이고 보조 NTP가 없는 구성입니다.

[![VM 호스트 1~2대의 Other Server 설정과 별도 NTP 서버의 IP 주소 입력 예시](../assets/images/getting-started/vm-install/ntp-small-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/vm-install/ntp-small-light.png){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="vm-ntp-light" }
[![VM 호스트 1~2대의 Other Server 설정과 별도 NTP 서버의 IP 주소 입력 예시](../assets/images/getting-started/vm-install/ntp-small-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/vm-install/ntp-small-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="vm-ntp-dark" }

### 구성 실행과 파일 내려받기

1. **설정확인**에서 제품 유형, 호스트 순서와 IP, CCVM 구성 방식과 시간서버를 대조합니다. **구성**을 실행하고 SSH KEY, 호스트 프로파일과 시간서버 설정이 모두 완료되는지 확인합니다.
2. 마지막 **완료** 화면에서 공통 **SSH KEY 파일**(`ssh-key.dat`), **클러스터 구성 프로파일**(`cluster.json`), 나머지 호스트 각각의 **통신 등록 파일**(`<호스트명>.cube-agent.json`)을 내려받습니다. 어느 파일이 어느 호스트에 해당하는지 기록하고 접근이 제한된 곳에 보관합니다.

완료 화면에서 내려받은 파일은 아래 호스트에 맞춰 사용합니다.

| 파일 | 적용할 위치 |
| --- | --- |
| `ssh-key.dat` | 나머지 호스트의 **SSH KEY 파일 → 기존 파일 사용**에 공통으로 적용합니다. |
| `cluster.json` | 나머지 호스트의 **클러스터 구성 파일 → 기존 파일 사용**에서 같은 프로파일을 적용합니다. |
| `<호스트명>.cube-agent.json` | **호스트 통신 등록 파일**에 이 호스트의 파일만 첨부합니다. |

## 5. 두 번째 이후 호스트에 공통 구성 적용 { #vm-cluster-other-hosts }

호스트 한 대만 설치한 경우 [시간 동기화 확인](#verify-vm-time-sync)으로 이동합니다. 두 대 구성에서는 아래 절차를 두 번째 호스트에 한 번 적용합니다.

1. 나머지 호스트 각각에서 **ABLESTACK → 클러스터 구성 준비**를 열고 **ABLESTACK-VM**을 선택합니다.
2. **SSH KEY 파일 → 기존 파일 사용**에 첫 호스트의 `ssh-key.dat`를 첨부합니다.
3. **클러스터 구성 파일**에서 **신규 클러스터 호스트 → 기존 파일 사용**을 선택합니다. 공통 `cluster.json`과 현재 호스트명에 해당하는 통신 등록 파일을 첨부합니다. 예를 들어 `ablecube2`에는 `ablecube2.cube-agent.json`을 사용합니다.
4. **현재 호스트**와 프로파일 행이 일치하고 관리 IP, 전용 스토리지 IP 및 CCVM 방식이 첫 호스트에서 작성한 값으로 표시되는지 확인합니다.
5. **시간서버**에서 [호스트 수에 맞춰 지정한 설정](#vm-cluster-time)을 다시 확인합니다. 3대 이상에서는 두 번째 호스트를 **Second Server**, 이후 호스트를 **Other Server**로 지정합니다. 2대 구성에서는 두 번째 호스트도 **Other Server**로 선택하고, **외부 시간서버**와 **시간서버 #1**에 같은 주 NTP 서버의 호스트명 또는 IP 주소를 다시 입력합니다. **시간서버 #2**는 보조 NTP가 있을 때만 채웁니다. 공통 파일을 적용한 뒤에도 시간서버 입력값을 대조합니다.
6. **설정확인**에서 값을 대조하고 **구성**을 실행합니다.

각 호스트의 **ABLESTACK 설치 및 구성 단계**에서 **클러스터 구성 준비**가 **완료**인지 확인합니다. 파일을 적용한 호스트가 목록에 없거나 현재 호스트명이 프로파일과 다르면 해당 호스트의 이름과 통신 등록 파일을 먼저 확인합니다. 첫 호스트에서는 준비 완료 후 **GFS 스토리지 구성**이 다음 단계로 표시됩니다.

## 6. 모든 VM 호스트의 시간 동기화 확인 { #verify-vm-time-sync }

마법사 적용을 마친 뒤 각 Cube의 **터미널**에서 서비스 상태, 동기화 원본과 시각을 확인합니다.

```bash
systemctl is-active chronyd
chronyc sources -v
chronyc tracking
date -u '+%F %T UTC'
```

- **공통 확인** · `chronyd`가 `active`인지 확인합니다. `tracking`에서 `Leap status`가 `Not synchronised`이면 시간서버의 호스트명 또는 IP 주소, 네트워크와 NTP 서버 상태를 확인합니다. 각 호스트의 UTC 시각과 오차가 사이트의 운영 기준 안에 있는지도 대조합니다.
- **별도 외부·내부 NTP 사용 시** · `sources -v`의 `^*`에서 실제로 선택된 NTP를 확인합니다. 1~2대 구성에서는 이 값이 작업표의 주 또는 보조 NTP 서버의 호스트명이나 IP 주소와 일치해야 합니다. 3대 이상에서 선택된 서버가 다른 Cube라면 해당 Cube도 계획한 별도 NTP를 참조하는지 확인합니다.
- **Cube 로컬 NTP 사용 시** · 나머지 호스트에서 `^*`가 Master 또는 Second의 관리 IP 주소인지 확인합니다. 기준을 제공하는 Cube의 `tracking`에서 `Reference ID`가 `7F7F0101`이면 그 Cube가 로컬 시계를 기준으로 사용 중입니다. 기준을 제공하는 호스트와 나머지 호스트의 시각을 함께 비교합니다.

참조해야 할 서버가 `^?`로 계속 표시되면 NTP 서버의 호스트명 또는 IP 주소, DNS 해석, UDP 123 경로와 해당 서버의 동기화 상태를 점검합니다. [chronyc 상태 필드 설명](https://chrony-project.org/doc/4.6/chronyc.html)

모든 호스트의 라이선스와 클러스터 구성 준비가 완료되고 시간 동기화가 확인되면 [GFS2 공유 스토리지 구성](install-guide-general-virtualization-gfs.md)으로 이동합니다.
