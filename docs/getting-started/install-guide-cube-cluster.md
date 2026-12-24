# 5. HCI 클러스터 구성 준비 { .getting-started-guide }

ABLESTACK 4.10 Europa에서는 첫 Cube 호스트에서 클러스터 전체의 호스트 프로파일과 공통 SSH KEY를 준비합니다. 두 번째 호스트부터는 첫 호스트에서 내려받은 공통 파일과 현재 호스트용 통신 등록 파일을 적용합니다. 모든 호스트의 준비가 끝나면 스토리지센터 가상머신(SCVM)을 배포할 수 있습니다.

## 실행 전 확인 { #before-cluster-setup }

- 새 HCI에 참여할 호스트를 3대 이상 준비합니다. 각 호스트에서 [Cube OS 설치](install-guide-cube-os.md), [관리망과 호스트 스토리지망 설정](install-guide-cube-network.md), [HCI 라이선스 등록](install-guide-cube-license.md)을 마칩니다.
- [HCI IP 주소 작업표](getting-started-overview.md#network-plan)에 실제 호스트명, Cube 관리 IP, 호스트 스토리지망(HPN) IP 주소와 각 SCVM의 관리·PN·CN IP 주소를 기록합니다. 새 클라우드센터 가상머신(CCVM)을 배포할 경우 CCVM 관리 IP와 관리망 접두 길이·게이트웨이·DNS도 준비합니다.
- 관리 단말에서 모든 Cube에 접속하고 호스트 간 클러스터 통신 경로를 확인합니다. [시간 동기화 방식](getting-started-overview.md#hci-ntp-plan)을 정한 뒤 사용할 NTP 서버의 주소와 호스트 구성 순서를 작업표에 기록합니다.

## 1. 첫 호스트에서 마법사 시작 { #start-cluster-setup }

1. 작업표의 1번 호스트로 Cube에 접속하고 왼쪽 **ABLESTACK** 메뉴를 엽니다. **라이선스 등록**이 **완료**로 표시되는지 확인하고 **클러스터 구성 준비**를 누릅니다.
2. **개요**에서 준비할 항목을 확인하고 **다음**을 누릅니다.
3. **클러스터 종류**에서 **ABLESTACK-HCI**를 선택하고 **다음**을 누릅니다.
4. **SSH KEY 파일**에서 **신규 생성**을 선택하고 **다음**을 누릅니다. 공통 키는 첫 호스트의 구성이 완료되면 마지막 **완료** 화면에서 내려받습니다. 두 번째 호스트부터는 이 공통 키를 가져옵니다.

[![클러스터 종류 화면에서 ABLESTACK-HCI를 선택한 상태](../assets/images/getting-started/hci-cube-cluster/cluster-type-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-type-light.png){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-cluster-light" }
[![클러스터 종류 화면에서 ABLESTACK-HCI를 선택한 상태](../assets/images/getting-started/hci-cube-cluster/cluster-type-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-type-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-cluster-dark" }

[![첫 호스트의 SSH KEY 파일을 신규 생성으로 설정한 화면](../assets/images/getting-started/hci-cube-cluster/cluster-ssh-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-ssh-light.png){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-cluster-light" }
[![첫 호스트의 SSH KEY 파일을 신규 생성으로 설정한 화면](../assets/images/getting-started/hci-cube-cluster/cluster-ssh-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-ssh-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-cluster-dark" }

## 2. 클러스터 구성 파일 만들기 { #create-cluster-profile }

### 호스트 구분과 배포 방식 설정

1. **클러스터 호스트 구분**은 **신규 클러스터 호스트**, **구성 파일 준비 방식**은 **신규 생성**을 선택합니다. **현재 호스트**의 자동 표시 값이 작업표의 1번 호스트명과 일치하는지 확인합니다.
2. **클라우드센터 구성 방식**은 설치 계획에 맞춰 선택합니다. 새 Mold를 이 HCI에 배포할 때는 **이 클러스터에 클라우드센터 배포**를 선택합니다. 다른 클러스터에서 이미 운영 중인 클라우드센터에 연결하는 설계라면 **기존 클라우드센터 연결**을 선택하고, 화면에 표시되는 연결 항목에 승인된 기존 환경 정보를 입력합니다.
3. 새 클라우드센터를 배포할 때 표시되는 **클러스터 관리 네트워크**는 PCS가 호스트 간 통신에 사용할 망에 맞춰 선택합니다. **관리 네트워크**는 프로파일의 **호스트 IP**, **스토리지 네트워크**는 프로파일의 **호스트 PN IP**를 사용합니다. 선택한 경로에서 모든 호스트가 서로 통신할 수 있는지 확인합니다.
4. **클러스터 구성 호스트 수**에 이번 설치에 참여할 전체 호스트 수를 지정합니다. 이 가이드의 예시는 3대입니다. 아래 프로파일에 지정한 호스트 수만큼 행이 표시되는지 확인합니다.

[![신규 클러스터 호스트에서 구성 파일과 클라우드센터 배포 방식을 지정하는 화면](../assets/images/getting-started/hci-cube-cluster/cluster-options-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-options-light.png){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-cluster-light" }
[![신규 클러스터 호스트에서 구성 파일과 클라우드센터 배포 방식을 지정하는 화면](../assets/images/getting-started/hci-cube-cluster/cluster-options-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-options-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-cluster-dark" }

### 호스트와 SCVM IP 주소 입력 { #scvm }

**클러스터 구성 프로파일**의 각 행은 Cube 호스트 한 대와 그 호스트에 배포할 SCVM 한 대에 대응합니다. 첫 호스트부터 작업표 순서대로 실제 값을 입력합니다.

| 화면 항목 | 입력 기준 |
| --- | --- |
| 호스트명 | Cube OS에 설정한 이름을 입력합니다. 목록에 **현재 호스트**와 같은 이름이 한 번 들어가야 합니다. |
| 호스트 IP | 각 Cube의 관리 브리지에 설정된 관리 IP를 넣습니다. |
| SCVM MNGT IP | 해당 호스트에 배포할 SCVM의 관리 IP를 넣습니다. |
| 호스트 PN IP | [Cube에서 설정한 호스트 HPN IP 주소](install-guide-cube-network.md#storage-network)를 넣습니다. HPN을 PN 브리지와 공유하면 `bridge-PN`에 설정한 호스트 IP 주소를 사용합니다. |
| SCVM PN IP | SCVM이 스토리지 요청을 받는 IP 주소를 넣습니다. 호스트 HPN과 같은 스토리지 서브넷에서 별도 IP 주소를 배정합니다. |
| SCVM CN IP | SCVM 간 스토리지 복제·복구에 사용할 별도 CN 서브넷의 IP 주소를 넣습니다. |

다음 표는 같은 행에 들어갈 값을 대조하기 위한 문서용 예시입니다. 실제 설치에서는 작업표에 배정된 호스트명과 IP를 입력합니다.

| 항목 | 호스트 1 | 호스트 2 | 호스트 3 |
| --- | --- | --- | --- |
| 호스트명 | `ablecube1` | `ablecube2` | `ablecube3` |
| 호스트 IP | `192.168.0.1` | `192.168.0.2` | `192.168.0.3` |
| SCVM MNGT IP | `192.168.0.11` | `192.168.0.12` | `192.168.0.13` |
| 호스트 PN IP | `198.51.100.11` | `198.51.100.12` | `198.51.100.13` |
| SCVM PN IP | `198.51.100.21` | `198.51.100.22` | `198.51.100.23` |
| SCVM CN IP | `203.0.113.21` | `203.0.113.22` | `203.0.113.23` |

### CCVM과 관리 NIC 정보 입력

새 클라우드센터를 배포하는 경우 프로파일 아래의 **CCVM 관리 IP**에 예약한 IP 주소를 넣습니다. **관리 NIC CIDR**에는 관리망의 접두 길이를 숫자로 입력합니다. 관리망이 `192.168.0.0/24`라면 접두 길이는 `24`입니다. **관리 NIC Gateway**와 **관리 NIC DNS**에는 실제 관리망의 게이트웨이와 DNS IP 주소를 입력합니다.

문서 예시에서는 CCVM에 `192.168.0.10`, 게이트웨이에 `192.168.0.254`, DNS에 `192.168.0.53`을 배정합니다. 각 IP 주소의 용도를 작업표와 대조한 뒤 **다음**을 누릅니다.

## 3. 시간서버 지정 { #configure-cluster-time }

모든 Cube 호스트가 같은 기준으로 동기화되도록 **시간서버** 화면을 설정합니다. 마법사의 **외부 시간서버**는 Cube 호스트 밖에 있는 별도 NTP 서버의 호스트명 또는 IP 주소를 넣는 항목입니다. 폐쇄망의 내부 NTP 서버도 이 항목에 지정합니다.

### 사이트에 맞는 NTP 서버 선택

| 설치 환경 | **외부 시간서버**에 입력할 값 |
| --- | --- |
| 외부 NTP에 접속 가능 | 조직에서 승인한 **외부 NTP 서버**의 호스트명 또는 IP |
| 폐쇄망에 내부 NTP 서버가 있음 | 모든 Cube 호스트에서 접근할 수 있는 **내부 NTP 서버**의 호스트명 또는 IP. 화면 예시는 `192.168.0.54`입니다. |
| 별도 NTP 서버가 없음 | 첫 호스트에서는 이 항목을 비워 두고 아래 **시간서버 #1**, **#2**에 로컬 NTP 호스트를 지정합니다. |

### 각 호스트의 역할과 로컬 NTP IP 주소 지정 { #ntp_1 }

1. **현재 Host**에서 1번 호스트는 **Master Server**, 2번 호스트는 **Second Server**, 3번 이후 호스트는 **Other Server**로 지정합니다.
2. **시간서버 #1**에는 Master의 관리 IP, **시간서버 #2**에는 Second의 관리 IP를 입력합니다. 문서 예시는 `ablecube1`의 `192.168.0.1`과 `ablecube2`의 `192.168.0.2`입니다. 자동으로 들어간 IP 주소는 실제 작업표와 대조합니다.
3. 별도 NTP 서버가 없는 사이트는 마법사를 적용하기 전에 두 로컬 시간서버의 시스템 시각을 같은 현장 기준으로 맞춥니다. Master와 Second 순서로 구성한 뒤 나머지 호스트가 **시간서버 #1** 또는 **#2**를 참조하도록 설정합니다. 호스트 로컬 NTP는 클러스터 안의 시각을 맞추는 방식입니다. 외부 표준시와의 오차는 운영 시 따로 확인합니다.
4. 각 호스트에서 지정한 NTP 서버의 UDP 123으로 통신할 수 있는지 확인하고 **다음**을 누릅니다. 이름을 사용하면 Cube에서 DNS로 해석되는 값인지 함께 확인합니다.

아래 예시는 폐쇄망의 내부 NTP 서버 IP 주소와 로컬 NTP 역할을 맡은 두 Cube의 관리 IP 주소를 입력한 화면입니다.

[![첫 호스트를 Master Server로 선택한 시간서버 화면](../assets/images/getting-started/hci-cube-cluster/cluster-time-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-time-light.png){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-cluster-light" }
[![첫 호스트를 Master Server로 선택한 시간서버 화면](../assets/images/getting-started/hci-cube-cluster/cluster-time-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-time-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-cluster-dark" }

## 4. 첫 호스트 구성 실행 및 파일 저장 { #save-cluster-files }

### 설정확인과 구성 실행

1. **설정확인**에서 **클러스터 종류**, **SSH KEY 파일**, **클러스터 구성 파일**, **시간서버** 항목을 펼쳐 검토합니다. 새 HCI 설정인지 확인하고 프로파일의 호스트 수·순서, 각 망의 IP 주소, CCVM 배포 방식과 NTP 역할을 작업표와 대조합니다. 잘못된 항목은 **이전** 또는 해당 단계로 돌아가 수정합니다.
2. **구성**을 누릅니다. 마법사가 현재 호스트에 구성 작업을 실행합니다.
3. **구성** 화면에서 **배포 작업 시작**, **Cluster Config 및 Hosts 파일 생성**, **시간서버 설정 적용 및 구성 결과 확인**이 모두 **완료**인지 봅니다. 진행 중에는 창을 열어 두고 결과를 기다립니다. 실패한 항목이 있으면 해당 항목의 상세 메시지를 확인하고 원인을 수정합니다.
4. 세 항목이 모두 완료되면 **완료**를 누릅니다.

### 완료 화면에서 파일 다운로드

마법사의 마지막 **완료** 화면에서 나머지 호스트에 쓸 파일을 내려받습니다. **호스트 통신 등록 파일**에는 호스트별 다운로드 링크가 표시됩니다.

| 다운로드 항목 | 파일 | 사용 대상 |
| --- | --- | --- |
| SSH KEY 파일 다운로드 | `ssh-key.dat` | 2번 이후 호스트의 **SSH KEY 파일** 단계에서 공통으로 사용합니다. |
| 클러스터 구성 프로파일 다운로드 | `cluster.json` | 2번 이후 호스트에서 같은 프로파일을 불러올 때 사용합니다. |
| 호스트 통신 등록 파일 | `<호스트명>.cube-agent.json` | 파일 이름과 **현재 호스트**가 일치하는 호스트에서 사용합니다. 첫 호스트에서 내려받고 대상 호스트별로 구분해 보관합니다. |

[![완료 화면의 호스트별 통신 등록 파일과 공통 파일 다운로드 위치](../assets/images/getting-started/hci-cube-cluster/cluster-download-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-download-light.png){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-cluster-light" }
[![완료 화면의 호스트별 통신 등록 파일과 공통 파일 다운로드 위치](../assets/images/getting-started/hci-cube-cluster/cluster-download-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-download-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-cluster-dark" }

SSH KEY 파일과 통신 등록 파일은 인증에 사용됩니다. 관리자만 접근할 수 있는 위치에 보관하고, 파일 이름과 적용할 호스트의 대응을 기록합니다. 공통 SSH KEY와 프로파일은 스토리지센터 및 클라우드센터 가상머신을 배포할 때도 사용할 수 있도록 보관합니다.

## 5. 두 번째 이후 호스트에 같은 구성 적용 { #configure-remaining-hosts }

### 첫 호스트의 파일 불러오기

1. 2번 호스트의 Cube에 접속하고 **ABLESTACK → 클러스터 구성 준비**를 엽니다. **개요**를 넘긴 뒤 **클러스터 종류 → ABLESTACK-HCI**를 선택합니다.
2. **SSH KEY 파일 → 기존 파일 사용**을 고릅니다. **파일 첨부**를 눌러 첫 호스트에서 내려받은 `ssh-key.dat`를 선택하고 **다음**을 누릅니다.
3. **클러스터 구성 파일**에서 **클러스터 호스트 구분 → 신규 클러스터 호스트**, **구성 파일 준비 방식 → 기존 파일 사용**을 선택합니다. 여기서 **신규 클러스터 호스트**는 처음 만드는 클러스터에 참여하는 모든 호스트에 적용됩니다. 운영 중인 클러스터를 증설할 때는 [호스트 추가 절차](install-guide-add-host.md)를 따릅니다.
4. **호스트 통신 등록 파일**에는 2번 호스트의 이름과 일치하는 `<호스트명>.cube-agent.json`을, **클러스터 구성 파일 (cluster.json)**에는 첫 호스트의 공통 `cluster.json`을 첨부합니다.
5. 아래로 스크롤해 불러온 프로파일을 확인합니다. 호스트 수와 행 순서가 작업표와 같고, **현재 호스트**의 이름과 해당 행의 관리 IP·호스트 PN IP가 실제 설정과 일치하면 **다음**을 누릅니다.

[![신규 클러스터의 두 번째 호스트에서 통신 등록 파일과 공통 cluster.json을 첨부한 상태](../assets/images/getting-started/hci-cube-cluster/cluster-secondary-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-secondary-light.png){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-cluster-light" }
[![신규 클러스터의 두 번째 호스트에서 통신 등록 파일과 공통 cluster.json을 첨부한 상태](../assets/images/getting-started/hci-cube-cluster/cluster-secondary-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-secondary-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-cluster-dark" }

### 시간서버 역할 지정과 구성 실행

1. **시간서버**에서 2번 호스트는 **Second Server**, 3번 이후 호스트는 **Other Server**를 선택합니다. 화면을 처음 열 때 **Master Server**가 선택되어 있더라도 현재 호스트의 순서에 해당하는 역할을 확인한 후 진행합니다. 첫 호스트와 같은 **시간서버 #1**, **#2**를 사용하고, 별도 NTP 서버가 있는 경우 **외부 시간서버**에도 앞서 지정한 호스트명 또는 IP 주소를 입력합니다. 로컬 NTP 구성에서 프로파일을 불러온 화면의 **외부 시간서버**에 **시간서버 #1**의 IP 주소가 표시되면 작업표의 Master 관리 IP와 일치하는지 확인합니다.
2. **설정확인 → 구성**을 누르고 세 항목이 완료되면 **완료**를 선택합니다. 3번 이후 호스트에서도 같은 절차를 반복하고, 각 호스트에는 그 호스트용 통신 등록 파일을 사용합니다.

## 6. 모든 호스트에서 준비 완료 확인 { #verify-cluster-setup }

각 Cube의 **ABLESTACK** 화면에서 **클러스터 구성 준비**가 **완료**이고 **스토리지센터 가상머신 배포**가 **다음 단계**로 표시되는지 확인합니다. 아직 SCVM과 Glue 스토리지 클러스터를 구성하기 전에는 화면 하단의 스토리지 상태나 노드 정보가 조회되지 않을 수 있습니다. 이 단계의 완료 여부는 **ABLESTACK 설치 및 구성 단계**의 표시와 각 호스트의 마법사 결과에서 확인합니다.

[![클러스터 구성 준비 완료 후 스토리지센터 가상머신 배포가 다음 단계로 표시된 Cube 전체 화면](../assets/images/getting-started/hci-cube-cluster/cluster-ready-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-ready-light.png){ .glightbox data-type="image" data-width="min(80vw, 1920px)" data-gallery="hci-cluster-light" }
[![클러스터 구성 준비 완료 후 스토리지센터 가상머신 배포가 다음 단계로 표시된 Cube 전체 화면](../assets/images/getting-started/hci-cube-cluster/cluster-ready-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-cube-cluster/cluster-ready-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1920px)" data-gallery="hci-cluster-dark" }

| 확인이 필요한 상태 | 점검할 항목 |
| --- | --- |
| 프로파일에서 현재 호스트를 찾지 못함 | Cube 상단의 호스트명과 프로파일 행의 호스트명이 같은지 확인합니다. 공통 `cluster.json`을 사용했는지 대조합니다. |
| 통신 등록 파일을 적용하지 못함 | 현재 호스트용 파일인지 확인하고, 그 호스트의 관리 IP와 준비 단계에서 사용한 IP 주소가 일치하는지 대조합니다. |
| 시간서버 설정 단계에서 실패함 | 마법사의 오류 메시지와 [각 호스트의 동기화 상태](#verify-hci-time-sync)를 확인합니다. 시간서버의 호스트명 또는 IP 주소, 호스트의 역할, DNS 해석, 서버의 UDP 123 접근 상태를 대조합니다. |
| 후속 호스트의 구성 파일 입력값이 작업표와 다름 | 첫 호스트에서 만든 공통 파일과 현재 호스트 이름을 대조합니다. 값이 일치한 뒤 **구성**을 실행합니다. |

### 모든 Cube 호스트의 시간 동기화 확인 { #verify-hci-time-sync }

클러스터 구성 마법사를 모두 마친 뒤 각 호스트의 Cube **터미널**에서 아래 명령으로 동기화 상태를 조회합니다.

```bash
systemctl is-active chronyd
chronyc sources -v
chronyc tracking
date -u '+%F %T UTC'
```

- **공통 확인** · `chronyd`가 `active`여야 합니다. `tracking`의 `Leap status`와 시간 오차를 확인하고, 각 호스트의 UTC 시각이 운영 기준 안에서 일치하는지 대조합니다. 서비스가 실행 중이어도 `Not synchronised`라면 시간 동기화 상태를 다시 확인합니다.
- **외부·내부 NTP 사용 시** · `sources -v`에서 `^*`로 선택된 서버를 확인합니다. Cube 호스트를 거쳐 동기화하는 경우 그 Cube도 계획한 별도 NTP 서버를 사용 중인지 확인합니다.
- **Cube 로컬 NTP 사용 시** · 나머지 호스트에서 `^*`가 Master 또는 Second의 관리 IP 주소인지 확인합니다. 기준을 제공하는 Cube의 `tracking`에서 `Reference ID`가 `7F7F0101`로 표시되면 해당 호스트의 로컬 시계를 시간 기준으로 사용 중입니다. 로컬 서버의 시각과 나머지 호스트의 시각을 함께 비교합니다.

다른 NTP 서버를 참조해야 하는 호스트에서 `^?`가 계속 표시되거나 선택된 서버가 없으면 지정한 시간서버의 호스트명 또는 IP 주소, DNS 해석, UDP 123 연결과 해당 서버의 동기화 상태를 확인합니다. [chronyc 상태 필드 설명](https://chrony-project.org/doc/4.6/chronyc.html)

모든 참여 호스트에서 계획한 방식으로 시간이 동기화되면 [Glue 설치의 스토리지센터 가상머신 배포 단계](install-guide-glue.md#before-scvm-deploy)로 이동합니다.
