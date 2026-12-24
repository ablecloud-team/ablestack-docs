# HCI용 Mold 설치와 Zone 구성 { .getting-started-guide }

Mold는 호스트, 네트워크와 스토리지를 등록해 VM을 배치하는 관리 서비스입니다. HCI에서는 [Glue 스토리지 구성](install-guide-glue.md#glue-storage-ready)을 완료한 뒤 진행합니다. 새 클라우드센터를 배포하는 환경은 Glue의 `rbd` 풀을 기본 스토리지로, CCVM이 제공하는 NFS를 2차 스토리지로 등록합니다. 준비 단계에서 기존 클라우드센터를 선택했다면 [기존 Mold에 HCI 클러스터 등록](#hci-existing-mold)으로 이동합니다.

## 클라우드센터 가상머신(CCVM) 배포 { #deploy-ccvm }

ABLESTACK 4.10 Europa의 HCI 클러스터에 새 클라우드센터를 배포합니다. Cube에서 클라우드센터 가상머신(CCVM)을 만든 뒤, 별도의 **클라우드센터 구성**을 실행해 Mold 웹 서비스를 준비합니다.

### 배포 전 확인 { #ccvm-prerequisites }

- Cube의 **ABLESTACK 설치 및 구성 단계**에서 **스토리지센터 구성**과 **스토리지 클러스터 상세 구성**이 모두 **완료**인지 확인합니다. [스토리지 구성 완료 확인](install-guide-glue.md#glue-storage-ready)에서 Glue 상태와 `rbd` 풀을 확인합니다. CCVM의 루트 디스크는 이 풀에 배치됩니다.
- [클러스터 구성 준비](install-guide-cube-cluster.md)에서 **이 클러스터에 클라우드센터 배포**로 준비한 프로파일을 확인합니다. 작업표에서 CCVM에 예약한 관리 IP, 접두 길이, 게이트웨이와 DNS를 확인하고, Cube 및 SCVM에 이미 배정한 IP 주소와 겹치지 않는지 대조합니다.
- CCVM을 실행할 호스트에서 [관리 네트워크 브리지](install-guide-cube-network.md#management-bridge)가 연결되어 있는지 확인합니다. 별도 서비스망으로도 Mold에 접속하는 구성이라면 해당 브리지와 서비스 NIC의 IP 주소도 준비합니다.

### 1. CCVM 배포 마법사 열기 { #ccvm-wizard }

1. 클라우드센터를 배포할 Cube 호스트의 웹 콘솔에서 **ABLESTACK**을 엽니다.
2. **구성 및 배포 단계**에서 **클라우드센터 가상머신 배포**가 **다음 단계**로 표시되면 해당 항목을 누릅니다.
3. 마법사의 **개요**에서 필요한 정보를 확인하고 **다음**을 누릅니다. 클라우드센터의 장애조치(HA)는 프로파일의 **호스트 PN IP**를 기준으로 자동 구성됩니다.

이 단계에서 배포 방식을 바꾸려면 **개요 → 기존 클라우드센터 연결**에서 운영 중인 Mold의 HTTPS 접속 URL을 입력하고 [기존 Mold 등록](#hci-existing-mold)으로 이동합니다.

### 2. 컴퓨트 자원 지정 { #ccvm-compute }

**클라우드센터 VM 설정 → 컴퓨트**에서 **CPU**와 **Memory**를 선택합니다. 관리할 호스트 수에 따라 화면에 안내된 값을 선택합니다.

| 관리 호스트 수 | CPU | Memory |
| --- | --- | --- |
| 10대 미만 | 8 vCore | 16 GiB |
| 10~20대 | 16 vCore 이상 | 32 GiB |
| 21대 이상 | 16 vCore 이상 | 64 GiB |

**ROOT Disk**가 **650 GiB (THIN Provisioning)**으로 표시되는지 확인합니다. 디스크 용량은 마법사에서 고정되며, 실제 데이터 사용량에 따라 `rbd` 풀의 공간을 사용합니다. 값을 확인한 뒤 **다음**을 누릅니다.

[![CCVM의 CPU, Memory와 650 GiB 루트 디스크를 확인하는 화면](../assets/images/getting-started/hci-ccvm-deploy/ccvm-compute-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-ccvm-deploy/ccvm-compute-light.png){ .glightbox data-type="image" data-width="min(80vw, 1015px)" data-gallery="hci-ccvm-cube-light" }
[![CCVM의 CPU, Memory와 650 GiB 루트 디스크를 확인하는 화면](../assets/images/getting-started/hci-ccvm-deploy/ccvm-compute-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-ccvm-deploy/ccvm-compute-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1015px)" data-gallery="hci-ccvm-cube-dark" }

### 3. 관리 네트워크와 서비스 네트워크 선택 { #ccvm-network }

1. **클라우드센터 VM 설정 → 네트워크**에서 필수 항목인 **관리네트워크**에 Cube 호스트가 사용하는 관리망 브리지를 선택합니다. 예시 관리 브리지는 **bridge0 (bridge · connected)**입니다. OVS로 관리망을 구성했다면 실제 관리망에 연결된 OVS 브리지를 선택합니다.
2. 별도 서비스망을 통해 클라우드센터에 접속해야 하면 **서비스네트워크**를 선택하고 해당 망에 연결된 별도의 브리지를 지정합니다. 관리망으로만 연결할 때는 **서비스네트워크**를 선택 해제한 상태로 둡니다.
3. 선택할 브리지가 목록에 없으면 호스트의 [네트워크 설정](install-guide-cube-network.md)에서 브리지가 만들어져 있고 올바른 망에 연결되어 있는지 확인합니다. 필요한 브리지를 선택한 뒤 **다음**을 누릅니다.

[![관리네트워크의 bridge0과 선택 해제된 서비스네트워크 항목](../assets/images/getting-started/hci-ccvm-deploy/ccvm-network-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-ccvm-deploy/ccvm-network-light.png){ .glightbox data-type="image" data-width="min(80vw, 1015px)" data-gallery="hci-ccvm-cube-light" }
[![관리네트워크의 bridge0과 선택 해제된 서비스네트워크 항목](../assets/images/getting-started/hci-ccvm-deploy/ccvm-network-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-ccvm-deploy/ccvm-network-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1015px)" data-gallery="hci-ccvm-cube-dark" }

### 4. 클러스터 프로파일과 CCVM IP 주소 대조 { #ccvm-profile }

**클러스터 및 네트워크 정보**에서 Cube에 저장된 `cluster.json` 프로파일과 자동으로 채워진 CCVM 관리망 정보를 확인합니다.

1. **클러스터 구성 프로파일**의 호스트 수와 행 순서를 확인합니다. 각 행의 **호스트명**, **호스트 IP**, **SCVM MNGT IP**, **호스트 PN IP**, **SCVM PN IP**, **SCVM CN IP**를 작업표와 대조합니다. 장애조치가 통신에 사용하는 **호스트 PN IP** 열을 특히 확인합니다.
2. **호스트명(CCVM)**, **관리 NIC IP**, **관리 NIC Gateway**, **관리 NIC DNS**를 확인합니다. 관리 NIC IP는 IP 주소와 접두 길이를 합친 CIDR 형식입니다. 문서 예시 `192.168.0.10/24`처럼 사이트에 예약한 실제 IP 주소와 접두 길이를 사용합니다. 관리망 입력값이 잠겨 있고 작업표와 다르면 배포를 시작하기 전에 [클러스터 구성 준비](install-guide-cube-cluster.md)에서 저장한 프로파일을 확인합니다.
3. 서비스네트워크를 선택했다면 **서비스 NIC IP**에 IP 주소와 접두 길이, **서비스 NIC Gateway**에 서비스망 게이트웨이, **서비스 NIC DNS**에는 설계에 따라 DNS를 입력합니다. 프로파일과 네트워크 값의 대조를 마친 뒤 **다음**을 누릅니다.

[![클러스터 구성 프로파일의 호스트별 IP 주소 열과 CCVM 관리 NIC 항목](../assets/images/getting-started/hci-ccvm-deploy/ccvm-profile-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-ccvm-deploy/ccvm-profile-light.png){ .glightbox data-type="image" data-width="min(80vw, 1400px)" data-gallery="hci-ccvm-cube-light" }
[![클러스터 구성 프로파일의 호스트별 IP 주소 열과 CCVM 관리 NIC 항목](../assets/images/getting-started/hci-ccvm-deploy/ccvm-profile-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-ccvm-deploy/ccvm-profile-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1400px)" data-gallery="hci-ccvm-cube-dark" }

### 5. 설정 검토와 배포 실행 { #ccvm-run-deploy }

1. **설정확인**에서 **클라우드센터 VM 설정**을 펼쳐 CPU·메모리·루트 디스크와 브리지를 확인합니다. **클러스터 및 네트워크 정보**에서 프로파일과 관리·서비스 NIC를 다시 대조합니다. 수정이 필요하면 **이전**으로 이동합니다.
2. **구성**을 누른 뒤 **클라우드센터 가상머신 배포 진행** 확인 창에서 **실행**을 누릅니다.

**구성** 화면에서 다음 작업이 순서대로 완료되는지 확인합니다.

1. **호스트 및 SCVM 상태 체크**와 **클라우드센터 초기화**
2. **가상머신 초기 설정 이미지 생성**과 **클라우드센터 가상머신 생성**
3. **OS 이미지 적재 및 가상머신 시작**
4. **가상머신 초기 설정 확인 및 라이선스 등록**

OS 이미지를 Glue의 `rbd` 풀에 적재하고 가상머신을 시작하는 동안 진행 로그를 확인할 수 있습니다. 오류가 표시되면 실패한 단계와 로그부터 확인합니다. VM 시작이 완료되고 마지막 라이선스 등록만 실패해 **라이선스 다시 등록**이 표시되면 해당 버튼으로 이어서 진행합니다.

**클라우드센터 가상머신 배포가 완료되었습니다.**가 표시되면 **완료**를 누릅니다. 후속 작업 안내가 열리면 **닫기**를 눌러 Cube로 돌아옵니다. **클라우드센터 가상머신 배포**는 **완료**, **클라우드센터 구성**은 **다음 단계**로 표시됩니다. **클라우드센터 가상머신 상태**에서 가상머신이 **실행 중**인지 확인합니다.

[![라이선스 등록 로그와 클라우드센터 가상머신 배포 완료 메시지](../assets/images/getting-started/hci-ccvm-deploy/ccvm-deploy-complete-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-ccvm-deploy/ccvm-deploy-complete-light.png){ .glightbox data-type="image" data-width="min(80vw, 1015px)" data-gallery="hci-ccvm-cube-light" }
[![라이선스 등록 로그와 클라우드센터 가상머신 배포 완료 메시지](../assets/images/getting-started/hci-ccvm-deploy/ccvm-deploy-complete-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-ccvm-deploy/ccvm-deploy-complete-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1015px)" data-gallery="hci-ccvm-cube-dark" }

## 클라우드센터 구성 및 접속 { #configure-cloud-center }

### 6. Cube에서 클라우드센터 구성 실행 { #ccvm-bootstrap }

1. 배포를 마친 Cube 호스트의 **ABLESTACK** 화면에서 **클라우드센터 구성**을 열고 확인 창에서 **구성**을 누릅니다. 클러스터에서 한 번 실행하는 초기 구성입니다.
2. 진행 로그에서 데이터베이스 초기화, Mold 서비스 시작, 시스템 가상머신 템플릿 등록 등 초기 작업을 확인합니다.
3. **클라우드센터 구성이 완료되었습니다.**가 표시되면 **닫기**를 누릅니다. Cube의 **클라우드센터 구성** 단계가 **완료**인지 확인합니다.

### 7. 클라우드센터 바로가기에서 로그인 화면 확인 { #ccvm-open-mold }

1. Cube의 **관리 페이지 바로가기 → 클라우드센터**를 선택합니다.
2. 새 탭에서 Mold의 **포털 로그인** 화면이 열리는지 확인합니다. 관리망 예시의 접속 주소는 `https://192.168.0.10:18443/`입니다. 로그인 화면이 열리면 [Mold 초기 로그인과 Zone 구성](#register-mold-infrastructure)으로 이동합니다.

!!! note "구성 완료 직후 접속이 지연되는 경우"
    **클라우드센터 구성**이 **완료**로 표시된 후에도 서버 및 네트워크 성능에 따라 웹 서비스가 응답하기까지 시간이 걸릴 수 있습니다. 바로가기를 눌렀을 때 **클라우드센터 웹 서비스에 연결할 수 없습니다**라는 안내가 나오면 잠시 기다린 뒤 바로가기를 다시 선택합니다.

    지연이 계속되면 Cube의 **클라우드센터 가상머신 상태**에서 가상머신과 **MOLD 서비스**의 상태를 확인합니다. 관리 단말에서 접속할 수 있는 망인지 확인하고, 예약한 CCVM IP 주소와 브리지 설정을 대조합니다.

[![클라우드센터 구성 완료와 관리 페이지 바로가기 및 접속 지연 안내](../assets/images/getting-started/hci-ccvm-deploy/ccvm-mold-link-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-ccvm-deploy/ccvm-mold-link-light.png){ .glightbox data-type="image" data-width="min(80vw, 1569px)" data-gallery="hci-ccvm-cube-light" }
[![클라우드센터 구성 완료와 관리 페이지 바로가기 및 접속 지연 안내](../assets/images/getting-started/hci-ccvm-deploy/ccvm-mold-link-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-ccvm-deploy/ccvm-mold-link-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1569px)" data-gallery="hci-ccvm-cube-dark" }

## Mold 초기 로그인과 Zone 구성 { #register-mold-infrastructure }

ABLESTACK 4.10 Europa에서 새 HCI 환경을 Mold에 등록합니다. Zone은 관리할 데이터센터 범위입니다. Zone 아래에 Pod와 클러스터를 만들고 Cube 호스트와 Glue 기본 스토리지를 연결합니다. 2차 스토리지는 같은 Zone에서 템플릿과 ISO 등을 공유하는 데 사용합니다.

### 구성 전 확인 { #mold-zone-prerequisites }

- Cube에서 [클라우드센터 구성](#configure-cloud-center)이 **완료**이고 **관리 페이지 바로가기 → 클라우드센터**로 Mold의 로그인 화면을 열 수 있는지 확인합니다.
- [Glue의 스토리지 구성](install-guide-glue.md#glue-storage-ready)이 정상인지 확인합니다. 생성한 `rbd` 풀, Glue 모니터 이름, Cube 호스트의 현재 관리자 로그인 정보를 준비합니다.
- [HCI IP 주소 작업표](getting-started-overview.md#network-plan)에 호스트별 관리 IP 주소, CCVM 관리 IP 주소, 브리지와 VLAN, DNS와 게이트웨이를 기록합니다. **서비스용 IP 범위**와 **Pod의 시스템 VM 관리 IP 범위**를 구분해 예약합니다. 이미 사용 중인 호스트·SCVM·CCVM IP 주소, 게이트웨이와 DHCP 범위가 예약 구간과 겹치지 않는지 확인합니다.

이 가이드의 예시 관리망은 `192.168.0.0/24`이고 넷마스크는 `255.255.255.0`입니다. 접두 길이와 넷마스크는 설치 환경마다 달라질 수 있으므로 실제로 배정된 값을 사용합니다. 호스트·DNS·게이트웨이와 서비스용·Pod용 IP 범위는 작업표에서 확인합니다. 서비스망을 분리했다면 서비스용 트래픽에는 그 망의 넷마스크와 게이트웨이를 적용합니다.

### 1. 첫 로그인과 관리자 비밀번호 변경 { #mold-first-login }

1. Cube에서 **관리 페이지 바로가기 → 클라우드센터**를 열고 **포털 로그인**을 선택합니다. **사용자 이름**에 `ablestack`, **비밀번호**에 초기 비밀번호 `password`를 입력합니다. **도메인**은 비워 둔 채 **로그인**을 누릅니다. 비밀번호를 이미 변경했다면 변경한 값으로 로그인합니다.
2. 최초 로그인 시 **비밀번호 변경** 화면이 열립니다. 새 비밀번호를 두 입력란에 동일하게 입력하고 **확인**을 누릅니다. 로그인 화면으로 돌아오면 변경한 비밀번호로 다시 로그인합니다.
3. **ABLESTACK 마법사**가 열리면 오른쪽 아래의 **설치 계속**을 누릅니다. 대시보드가 바로 열리면 왼쪽 메뉴에서 **인프라스트럭처 → Zone → Zone 추가**로 시작합니다.

[![Mold의 초기 설치 마법사와 설치 계속 버튼](../assets/images/getting-started/hci-mold-zone/zone-setup-wizard.jpg){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-setup-wizard.jpg){ .glightbox data-type="image" data-width="min(80vw, 943px)" data-gallery="hci-mold-zone-light" }
[![Mold의 초기 설치 마법사와 설치 계속 버튼](../assets/images/getting-started/hci-mold-zone/zone-setup-wizard-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-setup-wizard-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1616px)" data-gallery="hci-mold-zone-dark" }

### 2. Zone 유형과 기본 정보 선택 { #mold-zone-type }

1. **Zone 유형**에서 **Core**를 선택하고 **다음**을 누릅니다.
2. **Core Zone 유형**에서 **확장(Advanced)**을 선택합니다. 이 HCI 구성에서는 **보안그룹**을 끈 상태로 두고 **다음**을 누릅니다.
3. **Zone 상세**에서 다음 값을 입력한 뒤 **다음**을 누릅니다.

| 항목 | 입력 기준 |
| --- | --- |
| 이름 | 운영 환경에서 Zone을 구분하는 이름을 입력합니다. 예시는 `Zone`입니다. |
| IPv4 DNS1·DNS2 | 가상머신과 시스템 VM이 사용할 DNS 서버를 지정합니다. 보조 서버를 운영하면 DNS2도 입력합니다. |
| 내부 DNS 1·2 | 시스템 VM이 관리망에서 사용할 DNS 서버를 지정합니다. 보조 서버는 해당 경로에서 사용할 수 있을 때 입력합니다. |
| 하이퍼바이저 | **KVM**을 선택합니다. |
| 격리 네트워크의 기본 게스트 CIDR | 보안 그룹을 사용하지 않는 확장 Zone에서 새 격리 게스트망에 사용할 기본 대역을 확인합니다. 화면은 `10.1.1.0/24`을 예로 사용하며, 실제 설정에는 관리망·스토리지망·사내 라우팅과 겹치지 않는 대역을 사용합니다. |

폐쇄망에서는 해당 망에서 접근 가능한 내부 DNS를 사용합니다. 게이트웨이를 DNS로 입력하는 경우 DNS 전달 또는 재귀 질의를 제공하는지 확인합니다.

[![Core Zone 유형에서 확장을 선택하고 보안그룹을 끈 화면](../assets/images/getting-started/hci-mold-zone/zone-type-advanced.jpg){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-type-advanced.jpg){ .glightbox data-type="image" data-width="min(80vw, 1041px)" data-gallery="hci-mold-zone-light" }
[![Core Zone 유형에서 확장을 선택하고 보안그룹을 끈 화면](../assets/images/getting-started/hci-mold-zone/zone-type-advanced-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-type-advanced-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1123px)" data-gallery="hci-mold-zone-dark" }
[![Zone 이름, DNS, KVM 하이퍼바이저와 기본 게스트 CIDR을 확인하는 화면](../assets/images/getting-started/hci-mold-zone/zone-details.jpg){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-details.jpg){ .glightbox data-type="image" data-width="min(80vw, 1040px)" data-gallery="hci-mold-zone-light" }
[![Zone 이름, DNS, KVM 하이퍼바이저와 기본 게스트 CIDR을 확인하는 화면](../assets/images/getting-started/hci-mold-zone/zone-details-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-details-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1123px)" data-gallery="hci-mold-zone-dark" }

### 3. 물리 네트워크와 트래픽 레이블 확인 { #mold-zone-physical-network }

**네트워크 → 물리 네트워크**에서 각 트래픽의 **KVM 트래픽 레이블**을 확인합니다. 레이블은 Zone에 등록할 Cube 호스트에 구성된 브리지 이름과 일치해야 합니다.

| 화면의 트래픽 유형 | 확인할 연결 |
| --- | --- |
| **MANAGEMENT** | Mold, Cube 및 시스템 VM의 관리 통신 경로를 연결합니다. |
| **PUBLIC** | 콘솔 프록시 등 시스템 VM이 서비스망과 통신할 브리지를 연결합니다. |
| **GUEST** | 업무 가상머신이 사용할 브리지와 VLAN 경로를 연결합니다. |
| **STORAGE** | 별도 스토리지 트래픽을 사용하는 설계에서 시스템 VM의 템플릿·ISO 전송 경로를 연결합니다. |

문서 예시는 **MANAGEMENT**, **PUBLIC**, **GUEST**에 `bridge0`을 사용하고 격리 방식은 **VLAN**을 적용합니다. 실제 환경에서 망을 분리했다면 해당 트래픽 유형 옆의 편집 아이콘에서 각 브리지를 지정합니다. OVS를 사용한다면 호스트에 구성한 OVS 브리지 이름과 설계에 맞는 격리 방식을 선택합니다. 호스트 전체에서 레이블의 이름과 연결 망이 일치하면 **다음**을 누릅니다.

[![물리 네트워크에서 MANAGEMENT, PUBLIC, GUEST 트래픽과 bridge0 레이블을 확인하는 화면](../assets/images/getting-started/hci-mold-zone/zone-physical-network.jpg){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-physical-network.jpg){ .glightbox data-type="image" data-width="min(80vw, 1038px)" data-gallery="hci-mold-zone-light" }
[![물리 네트워크에서 MANAGEMENT, PUBLIC, GUEST 트래픽과 bridge0 레이블을 확인하는 화면](../assets/images/getting-started/hci-mold-zone/zone-physical-network-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-physical-network-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1123px)" data-gallery="hci-mold-zone-dark" }

### 4. 서비스용 IP 범위 등록 { #mold-zone-public-traffic }

1. **네트워크 → 서비스용 트래픽**에서 서비스망의 **게이트웨이**, **넷마스크**, **시작 IP 주소**, **종료 IP 주소**를 입력합니다. 태그가 필요한 경우 승인된 **VLAN/VNI**를 입력합니다. 서비스망을 태그 없이 연결하는 구성에서는 이 항목을 비워 둡니다. 이 단계의 Public 서비스용 IP 주소 범위는 [CCVM 서비스 NIC](#ccvm-network)의 IP 주소 설정과 용도가 다릅니다.
2. 문서 예시는 게이트웨이 `192.168.0.254`, 넷마스크 `255.255.255.0`, 범위 `192.168.0.4`~`192.168.0.5`입니다. 범위의 양 끝이 서비스망에 속하고 다른 장비에 배정한 IP 주소와 겹치지 않는지 확인합니다.
3. **추가**를 눌러 목록에 범위를 등록합니다. Source NAT를 쓰는 격리 게스트망을 만들 경우 가상 라우터가 사용할 Public IP 주소도 등록합니다. 추가 예시 범위는 `192.168.0.8`~`192.168.0.9`입니다. 목록의 게이트웨이와 예약 범위를 확인한 뒤 **다음**을 누릅니다.

[![서비스용 게이트웨이와 넷마스크 및 IP 범위를 등록하는 화면](../assets/images/getting-started/hci-mold-zone/zone-public-traffic.jpg){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-public-traffic.jpg){ .glightbox data-type="image" data-width="min(80vw, 1038px)" data-gallery="hci-mold-zone-light" }
[![서비스용 게이트웨이와 넷마스크 및 IP 범위를 등록하는 화면](../assets/images/getting-started/hci-mold-zone/zone-public-traffic-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-public-traffic-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1123px)" data-gallery="hci-mold-zone-dark" }

### 5. Pod의 시스템 VM 관리 IP 주소 예약 { #mold-zone-pod }

1. **네트워크 → Pod**에서 **Pod 이름**에 화면의 `Pod`처럼 사용할 이름을 입력합니다.
2. **예약된 시스템 게이트웨이**와 **예약된 시스템 넷마스크**에는 호스트 관리망의 실제 값을 입력합니다. 예시처럼 관리망 접두 길이가 `/24`이면 넷마스크는 `255.255.255.0`입니다.
3. **예약된 시스템 시작 IP 주소**와 **예약된 시스템 종료 IP 주소**에는 2차 스토리지 VM(SSVM)과 콘솔 프록시 VM(CPVM)이 관리 통신에 사용할 범위를 입력합니다. 문서 예시는 `192.168.0.6`~`192.168.0.7`입니다. 두 시스템 VM에 각각 IP를 배정할 수 있어야 하며, 이 범위는 앞서 등록한 Public 서비스용 IP 주소 범위와 겹치지 않아야 합니다. 입력값을 확인한 뒤 **다음**을 누릅니다.

[![Pod 이름과 예약된 시스템 게이트웨이, 넷마스크 및 관리 IP 범위 입력 화면](../assets/images/getting-started/hci-mold-zone/zone-pod.jpg){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-pod.jpg){ .glightbox data-type="image" data-width="min(80vw, 1040px)" data-gallery="hci-mold-zone-light" }
[![Pod 이름과 예약된 시스템 게이트웨이, 넷마스크 및 관리 IP 범위 입력 화면](../assets/images/getting-started/hci-mold-zone/zone-pod-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-pod-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1123px)" data-gallery="hci-mold-zone-dark" }

### 6. 가상머신용 VLAN 범위 지정 { #mold-zone-guest-vlan }

1. **네트워크 → 가상머신용 트래픽**에서 게스트 브리지와 스위치에 허용된 **VLAN 범위**를 입력합니다. 화면의 예시는 시작 `201`, 끝 `250`입니다.
2. 실제 현장에서는 게스트용으로 배정한 VLAN 범위를 사용합니다. 스위치 포트와 게스트 브리지에서 해당 VLAN을 전달하는지 확인한 뒤 **다음**을 누릅니다.

[![가상머신용 트래픽의 VLAN 시작과 종료 번호 입력 화면](../assets/images/getting-started/hci-mold-zone/zone-guest-vlan-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-guest-vlan-light.png){ .glightbox data-type="image" data-width="min(80vw, 1040px)" data-gallery="hci-mold-zone-light" }
[![가상머신용 트래픽의 VLAN 시작과 종료 번호 입력 화면](../assets/images/getting-started/hci-mold-zone/zone-guest-vlan-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-guest-vlan-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1123px)" data-gallery="hci-mold-zone-dark" }

### 7. 클러스터와 첫 Cube 호스트 등록 { #mold-zone-first-host }

1. **리소스 추가 → 클러스터**에서 **클러스터 이름**을 입력합니다. 예시는 `Cluster1`입니다. **CPU 아키텍처**를 지정하는 경우 실제 Cube 호스트의 아키텍처와 맞춥니다. **다음**을 누릅니다.
2. **호스트**의 **호스트 이름**에 첫 Cube 호스트의 관리 IP 또는 CCVM에서 확인할 수 있는 호스트명을 입력합니다. 이름을 입력하는 경우 관리망의 IP로 이름이 해석되는지 확인합니다.
3. **사용자 이름**에 해당 Cube 호스트의 관리자 계정을 입력합니다. 이전 절차대로 설치한 경우 `root`입니다. **인증 방법**을 **비밀번호**로 선택했다면 해당 호스트에서 최초 로그인 후 변경한 현재 비밀번호를 입력합니다. 배치에 호스트 태그를 쓰는 환경은 운영 정책에 맞게 **태그**를 입력하고 **다음**을 누릅니다.

마법사에서는 첫 호스트를 등록합니다. Zone 구성을 마친 뒤 이미 준비한 나머지 Cube 호스트를 [같은 클러스터에 등록](#mold-zone-remaining-hosts)합니다.

[![첫 Cube 호스트의 호스트명과 관리자 인증 정보을 입력하는 화면](../assets/images/getting-started/hci-mold-zone/zone-first-host.jpg){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-first-host.jpg){ .glightbox data-type="image" data-width="min(80vw, 1040px)" data-gallery="hci-mold-zone-light" }
[![첫 Cube 호스트의 호스트명과 관리자 인증 정보을 입력하는 화면](../assets/images/getting-started/hci-mold-zone/zone-first-host-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-first-host-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1123px)" data-gallery="hci-mold-zone-dark" }

### 8. Glue Block 기본 스토리지 등록 { #mold-zone-primary-storage }

**리소스 추가 → 기본 스토리지**에서 [앞서 만든 Glue 풀](install-guide-glue.md#glue-create-rbd)을 연결합니다.

| 항목 | 입력 기준 |
| --- | --- |
| 이름 | 풀을 식별할 이름을 지정합니다. 예시는 `Primary Storage Glue RBD`입니다. |
| 범위 | 선택할 수 있으면 저장소를 공유할 범위를 확인합니다. 해당 HCI 클러스터에 한정할 경우 **클러스터**를 선택합니다. |
| 제공자 · 프로토콜 | **ABLESTACK** · **Glue Block**을 선택합니다. |
| Glue Block 모니터 | Cube **ABLESTACK → 스토리지센터 클러스터 상태 → 게이트웨이**에서 확인한 Glue 모니터의 SCVM 이름을 입력합니다. 여러 모니터는 공백 없이 쉼표로 연결합니다. 화면의 예시는 `scvm1,scvm2,scvm3`입니다. |
| Glue Block 풀 · 사용자 | 풀에 `rbd`, 사용자에 `admin`을 입력합니다. |
| Glue Block 시크릿 | 현재 Glue 클러스터의 `client.admin` 키를 입력합니다. |
| Glue Block 경로 | 입력란 아래로 스크롤해 `/dev/rbd`를 입력합니다. |

Glue 클러스터에 대한 관리 권한이 있는 Cube 터미널에서 다음 명령으로 키를 확인합니다. 출력값을 **Glue Block 시크릿** 입력란에만 붙여넣습니다.

```bash
glue auth get-key client.admin
```

모니터 이름이 관리 서버와 참여 호스트에서 해석되고 Glue에 연결되는지 확인합니다. 풀 이름과 경로를 대조한 뒤 **다음**을 누릅니다.

[![ABLESTACK 제공자와 Glue Block 프로토콜, rbd 풀을 지정한 기본 스토리지 화면](../assets/images/getting-started/hci-mold-zone/zone-primary-storage-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-primary-storage-light.png){ .glightbox data-type="image" data-width="min(80vw, 1045px)" data-gallery="hci-mold-zone-light" }
[![ABLESTACK 제공자와 Glue Block 프로토콜, rbd 풀을 지정한 기본 스토리지 화면](../assets/images/getting-started/hci-mold-zone/zone-primary-storage-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-primary-storage-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1123px)" data-gallery="hci-mold-zone-dark" }

### 9. CCVM의 NFS 2차 스토리지 등록 { #mold-zone-secondary-storage }

1. **리소스 추가 → 2차 스토리지**에서 **제공자**를 **NFS**로 선택합니다. **이름**에 `Secondary Storage`처럼 저장소를 구분할 이름을 입력합니다.
2. **서버**에는 [CCVM의 관리 NIC IP](#ccvm-profile)를 입력합니다. 화면의 예시는 `192.168.0.10`입니다. **경로**는 CCVM이 NFS로 제공하는 **`/nfs/secondary`**로 고정합니다.
3. 시스템 VM에서 CCVM의 관리 IP 주소와 NFS 경로에 접근할 수 있는지 네트워크 및 방화벽 설계와 대조합니다. **다른 스토리지에서 템플릿 복사**가 표시되면 처음 등록하는 환경에서는 기본값을 유지하고 **다음**을 누릅니다.

[![NFS 제공자와 CCVM 서버 및 /nfs/secondary 경로 입력 화면](../assets/images/getting-started/hci-mold-zone/zone-secondary-storage-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-secondary-storage-light.png){ .glightbox data-type="image" data-width="min(80vw, 1045px)" data-gallery="hci-mold-zone-light" }
[![NFS 제공자와 CCVM 서버 및 /nfs/secondary 경로 입력 화면](../assets/images/getting-started/hci-mold-zone/zone-secondary-storage-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-secondary-storage-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1123px)" data-gallery="hci-mold-zone-dark" }

### 10. Zone 생성과 활성화 { #mold-zone-activate }

1. **시작** 단계에서 **Zone 시작**을 누릅니다. 진행 목록에서 네트워크, Pod·클러스터, 첫 호스트, 기본·2차 스토리지 등록이 완료되는지 확인합니다.
2. 작업에 실패하면 표시된 항목과 오류 메시지를 확인합니다. **인프라스트럭처** 메뉴에서 이미 등록된 자원을 먼저 확인하고, 입력값을 수정한 뒤 실패한 단계의 작업을 이어갑니다.
3. Zone 생성 완료 메시지가 표시되면 **Zone 활성화**를 누릅니다. **인프라스트럭처 → Zone**에서 새 Zone의 할당이 활성화되었는지, 기본 스토리지와 2차 스토리지 목록에 해당 Zone의 저장소가 표시되는지 확인합니다.

[![Zone을 시작할 준비가 됐다는 메시지와 Zone 시작 버튼](../assets/images/getting-started/hci-mold-zone/zone-start.jpg){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-start.jpg){ .glightbox data-type="image" data-width="min(80vw, 1039px)" data-gallery="hci-mold-zone-light" }
[![Zone을 시작할 준비가 됐다는 메시지와 Zone 시작 버튼](../assets/images/getting-started/hci-mold-zone/zone-start-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-start-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1123px)" data-gallery="hci-mold-zone-dark" }

### 11. 시스템 VM 상태와 남은 호스트 확인 { #mold-zone-verify }

1. **인프라스트럭처 → 시스템 VM**에서 해당 Zone에 **2차 스토리지 VM**(`secondarystoragevm`)과 **콘솔 프록시 VM**(`consoleproxy`)이 모두 만들어졌는지 확인합니다.
2. 두 VM의 **상태**와 **Agent 상태**가 모두 **실행 중**인지 확인합니다. 각 항목의 **콘솔 보기**를 열어 콘솔이 표시되는지 확인할 수 있습니다.
3. Zone 활성화 직후에는 시스템 VM이 실행되기까지 시간이 걸릴 수 있습니다. 상태가 계속 바뀌지 않으면 이벤트에서 해당 VM의 오류를 확인하고, 템플릿 상태와 CCVM의 NFS 연결, Pod·서비스용 IP 주소 범위와 브리지를 대조합니다.

[![콘솔 프록시와 2차 스토리지 VM의 상태 및 Agent 상태가 모두 실행 중인 화면](../assets/images/getting-started/hci-mold-zone/zone-system-vms-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-system-vms-light.png){ .glightbox data-type="image" data-width="min(80vw, 1200px)" data-gallery="hci-mold-zone-light" }
[![콘솔 프록시와 2차 스토리지 VM의 상태 및 Agent 상태가 모두 실행 중인 화면](../assets/images/getting-started/hci-mold-zone/zone-system-vms-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-system-vms-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1200px)" data-gallery="hci-mold-zone-dark" }

#### 나머지 Cube 호스트 등록 { #mold-zone-remaining-hosts }

1. **인프라스트럭처 → 호스트 → 호스트 추가**를 엽니다. 이번에 만든 **Zone**, **Pod**, **클러스터**를 선택합니다.
2. 아직 등록하지 않은 Cube 호스트의 관리 IP 또는 호스트명과 해당 호스트의 관리자 인증 정보를 입력합니다. **확인**을 누르고 계획된 나머지 호스트에 대해 한 대씩 반복합니다.
3. 호스트 목록에서 대상 호스트가 모두 표시되고 **상태**가 **실행 중**, **리소스 상태**가 **활성화** 또는 **정상**인지 확인합니다. 등록에 실패하면 CCVM에서 해당 호스트의 관리망으로 연결되는지와 관리자 인증 정보를 확인합니다.

[![정상 등록된 Cube 호스트 세 대의 가상머신 수가 각각 0 / 0으로 표시된 Mold 호스트 목록](../assets/images/getting-started/hci-mold-zone/zone-registered-hosts-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-registered-hosts-light.png){ .glightbox data-type="image" data-width="min(80vw, 1200px)" data-gallery="hci-mold-zone-light" }
[![Cube 호스트 세 대가 실행 중이고 리소스가 활성화된 Mold 호스트 목록](../assets/images/getting-started/hci-mold-zone/zone-registered-hosts-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-registered-hosts-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1200px)" data-gallery="hci-mold-zone-dark" }

Zone과 시스템 VM 및 Cube 호스트 확인을 마치면 [HCI용 Wall 모니터링센터 구성](install-guide-wall.md#configure-wall)으로 이동합니다.

## 기존 Mold에 HCI 클러스터 등록 { #hci-existing-mold }

1. [클러스터 구성 준비](install-guide-cube-cluster.md#create-cluster-profile)에서 **기존 클라우드센터 연결**을 선택했는지, [Glue의 `rbd` 풀](install-guide-glue.md#glue-storage-ready)이 정상인지 확인합니다.
2. Cube의 **기존 Mold에 클러스터 등록 → 기존 클라우드센터 열기**를 누릅니다. 운영 계정으로 로그인하고 등록할 **Zone**과 **Pod**, 관리·Public·게스트 브리지와 트래픽 레이블을 확인합니다.
3. **인프라스트럭처 → 클러스터 → 클러스터 추가**에서 대상 Zone과 Pod를 선택하고 **KVM** 클러스터를 추가합니다. 호스트에 맞는 CPU 아키텍처를 선택한 뒤, [Cube 호스트 등록](#mold-zone-remaining-hosts)의 입력 기준으로 이 HCI의 호스트를 모두 추가합니다.
4. **인프라스트럭처 → 기본 스토리지 → 기본 스토리지 추가**에서 새 HCI 클러스터를 선택합니다. [Glue Block 기본 스토리지](#mold-zone-primary-storage)의 입력값을 적용합니다. 운영 Mold와 새 호스트에서 해당 SCVM 모니터 이름이 해석되고 접근할 수 있는지 확인합니다. 기존 Zone의 2차 스토리지와 시스템 VM도 정상이어야 합니다.
5. Cube로 돌아가 **기존 Mold에서 이 클러스터의 등록을 확인했습니다.**를 선택한 뒤 **등록 완료**를 누릅니다. 등록 단계가 완료되면 [공용 Wall에 HCI 연결](install-guide-wall.md#hci-shared-wall)로 이동합니다.
