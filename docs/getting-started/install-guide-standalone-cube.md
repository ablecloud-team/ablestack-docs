# Standalone 호스트 설치 후 설정 { .getting-started-guide }

Cube가 처음 부팅되면 초기 비밀번호를 변경하고 관리망과 라이선스를 설정합니다. 이어 **ABLESTACK-STANDALONE** 프로파일을 적용하고 시간 동기화를 확인합니다.

## 1. 첫 웹 콘솔 로그인과 비밀번호 변경 { #standalone-cube-login }

설치할 호스트에서 [ISO 부팅](install-guide-standalone-ipmi.md)과 [Cube OS 설치](install-guide-standalone-os.md)를 완료한 뒤 진행합니다.

1. 자동 재부팅이 끝나면 IPMI 콘솔의 **Web console:** 줄에 표시된 접속 URL을 브라우저에서 엽니다. 호스트의 예시 주소는 `https://192.168.0.1:19090/`입니다.
2. **사용자 이름**에 `root`, **비밀번호**에 초기 비밀번호 `password`를 넣고 로그인합니다. 최초 로그인 시 표시되는 화면에서 **Current password**에 초기 비밀번호를 입력하고, **New password**와 **Retype new password**에 새 비밀번호를 같은 값으로 입력합니다.
3. 변경한 비밀번호로 로그인해 **시스템 → 개요**에서 호스트명과 버전을 확인합니다. **네트워킹 → 연결장치**에서 OS를 설치할 때 관리 IP를 지정한 NIC를 찾습니다. 이후 Cube 로그인과 Mold의 호스트 등록에는 변경한 비밀번호를 사용합니다.
4. 접속이 되지 않으면 IPMI 콘솔에서 `ip -br addr`과 `ip route`로 현재 관리 IP와 기본 경로를 확인합니다. 관리 단말에서 Cube 웹 콘솔 포트(`19090`)에 연결할 수 있는지 대조합니다.

## 2. 관리 네트워크 구성 { #standalone-cube-network }

!!! warning "관리망 변경 중 원격 콘솔 유지"
    본드와 브리지에 업링크를 옮기면 웹 콘솔 접속이 끊길 수 있습니다. 호스트의 IPMI 콘솔을 열어 두고 원래 관리 IP, 접두 길이, 게이트웨이, DNS와 스위치 포트를 기록합니다.

### 관리 NIC를 본드에 연결

1. **Cube → 네트워킹 → 연결장치 → 본드 추가**를 열고 **이름**에 `bond0`을 입력합니다.
2. 관리망 이중화를 구성하려면 **연결장치**에서 관리 NIC 두 개를 선택합니다. 두 포트의 관리 VLAN을 대조하고, 활성·대기 방식에는 **활성 백업**, 링크 집성을 사용하면 스위치 LACP와 일치하는 **802.3ad**를 선택합니다. 단일 NIC 환경은 관리 포트 하나를 선택합니다. 이 경우 링크 장애가 나면 관리 접속이 끊깁니다.
3. **추가**를 누르고 `bond0`의 하위 포트에 계획한 NIC가 표시되는지 확인합니다.

아래 화면은 관리 NIC를 한 개 선택한 예시입니다. 이중화 환경에서는 같은 본드에 두 번째 관리 NIC가 포함됐는지 확인합니다.

![본드 추가 화면에서 이름과 관리 NIC를 선택하는 위치](../assets/images/getting-started/hci-cube-network/management-bond-light.png){ .cube-capture-light loading=lazy }
![본드 추가 화면에서 이름과 관리 NIC를 선택하는 위치](../assets/images/getting-started/hci-cube-network/management-bond-dark.jpg){ .cube-capture-dark loading=lazy }

### 관리 브리지에 IP 설정

1. **네트워킹 → 연결장치 → 브릿지 추가**를 선택합니다. **이름**에 `bridge0`을 넣고 **포트**에 `bond0`을 지정한 뒤 **추가**를 클릭합니다.
2. `bridge0`을 열어 포트가 `bond0`인지 확인합니다. **IPv4 → 편집**에서 설치 때 사용한 실제 관리 IP와 접두 길이, 게이트웨이, DNS를 확인합니다. 자동으로 옮겨오지 않은 값은 작업표에서 확인해 입력합니다. 이전 NIC나 본드에 같은 IP 주소와 기본 경로가 중복으로 남아 있으면 IPMI 콘솔에서 해당 프로파일을 정리합니다.
3. IPv4 전용 환경은 **IPv6 → 편집 → 사용 안 함**으로 지정합니다. IPv6 관리망을 사용하는 환경은 승인된 설정을 입력합니다.
4. 별도 브라우저 탭에서 관리 IP로 다시 접속해 기본 경로, DNS 조회와 NTP 접근을 확인합니다. 이중화 구성은 두 포트의 링크 상태를 확인하고, 승인된 점검 시간에 한쪽 링크가 끊겨도 관리 접속이 유지되는지 확인합니다.
5. IPMI 콘솔 또는 Cube 터미널에서 `ip -br addr`과 `ip route show default`를 실행합니다. 예시에서는 관리 IP `192.168.0.1/24`가 `bridge0`에 있고 기본 경로가 `via 192.168.0.254 dev bridge0`입니다. 변경한 프로파일이 활성 상태이고 호스트의 관리 IP와 기본 경로가 각각 한 번씩만 표시되는지 확인합니다.

![관리 브리지 bridge0의 포트로 bond0을 지정하는 화면](../assets/images/getting-started/hci-cube-network/management-bridge-light.png){ .cube-capture-light loading=lazy }
![관리 브리지 bridge0의 포트로 bond0을 지정하는 화면](../assets/images/getting-started/hci-cube-network/management-bridge-dark.jpg){ .cube-capture-dark loading=lazy }

### Mold 서비스망과 게스트망 확인

Public 또는 게스트 트래픽을 분리한다면 호스트의 각 브리지에 대응하는 업링크를 연결하고 스위치가 필요한 VLAN을 전달하는지 확인합니다. Mold에서 쓸 KVM 트래픽 레이블에 실제 브리지 이름을 입력할 수 있도록 [IP 주소 작업표](install-guide-standalone-overview.md#standalone-network-plan)에 기록합니다. Broadcom NIC로 격리 게스트망을 구성하는 환경은 사이트의 Open vSwitch(OVS) 브리지 구성을 적용합니다. OVS를 쓰는 호스트는 승인된 업링크와 실제 브리지 이름을 확인합니다. 예를 들어 `ovsbr0`가 관리 브리지라면 CCVM의 **관리네트워크**와 Mold의 **MANAGEMENT** 트래픽 레이블에 그 이름을 사용합니다. Mold에 호스트를 추가하기 전에 [OVS용 호스트 에이전트](install-guide-standalone-mold.md#standalone-ovs-agent)도 설정합니다.

## 3. 호스트 라이선스 등록 { #standalone-license }

Cube 호스트에서 관리망 연결을 확인한 뒤 제조사 **ABLECLOUD가 발급한 라이선스 파일**을 등록합니다. 발급 방법, 적용 대상과 사용 기간은 ABLECLOUD 고객 지원에 문의합니다. 발급 파일을 등록할 호스트와 대응시켜 작업표에 기록합니다.

1. 대상 호스트의 Cube 웹 콘솔에서 **ABLESTACK**을 엽니다. 상단 **라이선스 관리** 또는 **ABLESTACK 설치 및 구성 단계 → 라이선스 등록**을 누릅니다.
2. **라이선스 관리 → 파일 선택**에서 대상 호스트에 적용할 파일을 선택합니다. 파일 선택 창을 닫으면 **라이선스 파일** 옆에 올바른 파일명이 표시되는지 확인한 뒤 **등록**을 누릅니다.
3. **라이선스가 성공적으로 등록되었습니다.**가 표시되면 **시작일**과 **만료일**을 확인하고 **완료**를 누릅니다. Cube에서 **라이선스 등록**은 **완료**, **라이선스 상태**는 **정상**으로 표시됩니다.
4. 등록에 실패하면 오류 메시지와 발급 안내를 보고 대상 호스트, 파일, 유효 기간과 호스트 시간을 대조합니다.

[![등록 완료 메시지와 라이선스 시작일·만료일](../assets/images/getting-started/hci-cube-license/license-success-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-cube-license/license-success-light.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="standalone-license-light" }
[![등록 완료 메시지와 라이선스 시작일·만료일](../assets/images/getting-started/hci-cube-license/license-success-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-cube-license/license-success-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="standalone-license-dark" }

## 4. Standalone 클러스터 구성 준비 { #standalone-cluster-prepare }

1. Cube에서 **ABLESTACK → 클러스터 구성 준비**를 열고 개요에서 **다음**을 누릅니다.
2. **클러스터 종류**에서 **ABLESTACK-STANDALONE**을 선택합니다. **SSH KEY 파일**에서 **신규 생성**을 선택하고 **다음**을 누릅니다.

    ![클러스터 종류에서 ABLESTACK-STANDALONE을 선택한 화면](../assets/images/getting-started/standalone-install/cluster-type-light.png){ .cube-capture-light loading=lazy }
    ![클러스터 종류에서 ABLESTACK-STANDALONE을 선택한 화면](../assets/images/getting-started/standalone-install/cluster-type-dark.png){ .cube-capture-dark loading=lazy }

3. **클러스터 구성 파일**에서 **클러스터 호스트 구분 → 신규 클러스터 호스트**, **구성 파일 준비 방식 → 신규 생성**을 선택합니다. **현재 호스트**가 Cube의 실제 이름과 같은지 확인합니다.
4. **클러스터 구성 호스트 수**가 **1대**인지 확인합니다. 호스트 행에 현재 Cube의 호스트명과 관리 IP를 지정합니다. 예시는 `ablecube1`, `192.168.0.1`입니다.
5. **CCVM 관리 IP**, **관리 NIC CIDR**, **관리 NIC Gateway**, **관리 NIC DNS**에 [IP 주소 작업표](install-guide-standalone-overview.md#standalone-network-plan)의 실제 값을 입력합니다. 예시는 각각 `192.168.0.10`, `24`, `192.168.0.254`, `192.168.0.53`입니다. CCVM IP와 Cube IP는 서로 달라야 합니다.

### 시간서버 지정 { #standalone-cluster-time }

1. **시간서버** 화면에서 **현재 Host → Other Server**를 선택합니다.
2. **외부 시간서버**와 필수 입력인 **시간서버 #1**에 같은 주 NTP 호스트명 또는 IP를 지정합니다. 외부 연결이 허용된 사이트는 승인된 외부 NTP를, 폐쇄망은 [별도로 준비한 내부 NTP](install-guide-standalone-overview.md#standalone-ntp-plan)를 사용합니다. 내부 NTP 예시는 두 칸 모두 `192.168.0.54`입니다. Cube 자신의 관리 IP가 자동 입력됐다면 주 NTP 서버의 호스트명 또는 IP 주소로 교체합니다.
3. **시간서버 #2**는 승인된 보조 NTP가 있을 때만 입력합니다. 보조 서버가 없으면 자동 입력값을 지워 빈 칸으로 둡니다.

![호스트 한 대에서 Other Server와 별도 NTP 서버의 IP 주소를 지정한 화면](../assets/images/getting-started/standalone-install/time-server-light.png){ .cube-capture-light loading=lazy }
![호스트 한 대에서 Other Server와 별도 NTP 서버의 IP 주소를 지정한 화면](../assets/images/getting-started/standalone-install/time-server-dark.png){ .cube-capture-dark loading=lazy }

### 구성 실행과 파일 보관

1. **설정확인**에서 제품 유형, 호스트명과 IP 주소, CCVM 네트워크, 시간서버와 역할을 대조한 뒤 **구성**을 누릅니다. SSH KEY, 호스트 프로파일과 시간서버 설정이 완료될 때까지 기다립니다.
2. **완료** 화면에서 **SSH KEY 파일**(`ssh-key.dat`)과 **클러스터 구성 프로파일**(`cluster.json`)을 내려받아 접근이 제한된 곳에 보관합니다. 이후 Cube의 CCVM과 Wall 마법사는 호스트에 적용한 프로파일의 IP 주소를 불러옵니다.
3. Cube에서 **클러스터 구성 준비**가 **완료**이고 **로컬 스토리지 구성**이 다음 단계인지 확인합니다.

## 5. 시간 동기화 확인 { #standalone-time-verify }

Cube의 **터미널**에서 서비스 상태와 선택된 시간서버를 확인합니다.

```bash
systemctl is-active chronyd
chronyc sources -v
chronyc tracking
date -u '+%F %T UTC'
```

`chronyd`가 `active`이고, `sources -v`에 `^*`로 표시되는 서버가 작업표의 주 또는 보조 NTP인지 확인합니다. 시스템 시각이 사이트 기준과 일치하는지도 확인합니다. `Leap status`가 `Not synchronised`이거나 `^?` 표시가 지속되면 NTP 서버의 호스트명 또는 IP 주소, DNS 해석, UDP 123 연결과 시간서버 자체의 상태를 확인합니다. [chronyc 상태 필드 설명](https://chrony-project.org/doc/4.6/chronyc.html)

시간 동기화가 확인되면 [로컬 스토리지 구성](install-guide-standalone-storage.md)으로 이동합니다.
