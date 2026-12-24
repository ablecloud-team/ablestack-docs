# VM용 Mold 설치와 Zone 구성 { .getting-started-guide }

Cube에서 GFS2 공유 스토리지를 준비한 뒤 Mold를 구성합니다. 새 클라우드센터를 배포하는 환경에서는 CCVM을 만든 후 Mold에 Zone을 구성합니다. 준비 단계에서 기존 Mold를 선택했다면 [기존 Mold에 클러스터 등록](#vm-existing-mold)으로 이동합니다.

## 1. 클라우드센터 가상머신 배포 { #vm-ccvm-deploy }

### 배포 전 확인

- [GFS2 공유 스토리지](install-guide-general-virtualization-gfs.md#vm-gfs-ready)에서 모든 예정 호스트의 펜스·잠금·마운트 상태와 `/mnt/glue-gfs`의 여유 공간을 확인합니다. CCVM의 루트 디스크는 이 공유 경로에 배치됩니다.
- 첫 호스트의 [클러스터 구성 파일](install-guide-general-virtualization-cube.md#vm-cluster-first-host)에서 **이 클러스터에 클라우드센터 배포**를 선택했는지 확인합니다. 작업표에서 CCVM의 관리망 IP·접두 길이·게이트웨이·DNS를 확인하고 다른 장비 IP 주소와 겹치지 않는지 대조합니다.
- CCVM을 실행할 호스트에서 [관리 브리지](install-guide-general-virtualization-cube.md#vm-cube-network)가 활성 상태인지 확인합니다. 별도 서비스망으로 클라우드센터에 접속하는 경우 서비스 브리지와 IP 주소도 준비합니다.

### 마법사 열기와 클러스터 민감도 지정

1. 첫 Cube 호스트에서 **ABLESTACK 설치 및 구성 단계 → 클라우드센터 가상머신 배포**를 엽니다. 개요에서 준비 항목을 확인하고 **다음**을 누릅니다.
2. **클라우드센터 VM 설정 → 클러스터 민감도**를 확인합니다. 기본값은 **30초**입니다. 조정이 필요한 경우 승인된 장애 감지 기준에 맞춰 **5~300초** 범위에서 입력합니다. 이 값은 클러스터가 노드 간 통신이 끊겼다고 판단하는 데 영향을 줍니다.

[![클러스터 민감도 단계와 기본값 30초](../assets/images/getting-started/vm-install/ccvm-sensitivity-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/vm-install/ccvm-sensitivity-light.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-light" }
[![클러스터 민감도 단계와 기본값 30초](../assets/images/getting-started/vm-install/ccvm-sensitivity-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/vm-install/ccvm-sensitivity-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-dark" }

### CPU·메모리와 네트워크 지정

**컴퓨트**에서 관리할 호스트 수에 따라 아래와 같이 **CPU**와 **Memory**를 선택합니다. **ROOT Disk**는 **650 GiB (THIN Provisioning)**입니다. 실제 데이터 사용량만큼 GFS2의 공간을 사용하므로 여유 용량을 확인합니다.

| 관리 호스트 수 | CPU | Memory |
| --- | --- | --- |
| 10대 미만 | 8 vCore | 16 GiB |
| 10~20대 | 16 vCore 이상 | 32 GiB |
| 21대 이상 | 16 vCore 이상 | 64 GiB |

1. **네트워크 → 관리네트워크**에서 호스트의 관리 브리지를 지정합니다. 예시는 `bridge0`입니다. OVS로 구성한 호스트에서는 실제 관리망에 연결한 OVS 브리지를 선택합니다.
2. 별도 서비스망을 통해 Mold에 접속할 경우 **서비스네트워크**를 활성화하고 해당 망의 브리지를 선택합니다. 관리망으로만 접속할 경우 **서비스네트워크**는 선택 해제 상태로 둡니다.
3. 브리지가 선택 목록에 없으면 [VM 호스트 네트워크](install-guide-general-virtualization-cube.md#vm-cube-network)에서 브리지와 업링크의 상태를 확인한 뒤 목록을 다시 엽니다.

### 호스트 프로파일과 CCVM IP 주소 확인 { #ccvm }

**클러스터 및 네트워크 정보**에서 Cube가 `cluster.json`을 불러온 결과를 확인합니다. 표의 호스트 수가 실제 대수와 일치하는지 확인합니다. 아래 화면은 `ablecube1`~`ablecube3`을 사용하는 3대 예시입니다. 각 호스트의 이름과 관리 IP를 [작업표](install-guide-general-virtualization-overview.md#vm-network-plan)와 대조합니다.

| 화면 항목 | 확인할 값 |
| --- | --- |
| 호스트명(CCVM) | 예시 `ccvm` |
| 관리 NIC IP | 예시 `192.168.0.10/24`. 호스트, 예약 IP 주소 및 DHCP 범위와 겹치지 않는 실제 CCVM IP 주소를 사용합니다. |
| 관리 NIC Gateway / DNS | 예시 `192.168.0.254` / `192.168.0.53`. 작업표와 같은지 확인합니다. |
| 서비스 NIC IP / Gateway / DNS | 별도 서비스망을 선택한 경우 해당 망의 IP 주소 계획을 적용합니다. |

[![Cube 호스트 프로파일 세 행과 CCVM 관리 IP·게이트웨이·DNS](../assets/images/getting-started/vm-install/ccvm-profile-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/vm-install/ccvm-profile-light.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-light" }
[![Cube 호스트 프로파일 세 행과 CCVM 관리 IP·게이트웨이·DNS](../assets/images/getting-started/vm-install/ccvm-profile-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/vm-install/ccvm-profile-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-dark" }

### 배포 실행과 완료 확인

1. **설정확인**에서 민감도, CPU·메모리, 관리 브리지, 호스트 프로파일과 CCVM IP 주소를 대조합니다. 잘못된 값이 있으면 해당 단계로 돌아가 수정합니다.
2. **배포**를 누르고 확인 창에서 실행합니다. **구성**에서 **호스트 상태 체크**, **클라우드센터 초기화**, **가상머신 초기 설정 이미지 생성**, **클라우드센터 가상머신 생성**, **OS 이미지 적재 및 가상머신 시작**, **가상머신 초기 설정 확인 및 라이선스 등록**을 확인합니다.
3. 이미지 복제와 최초 부팅에는 시간이 걸릴 수 있습니다. **로그 보기**에서 복제 진행률이나 현재 작업을 확인합니다. 라이선스 등록에서만 실패하고 **라이선스 다시 등록**이 표시되면 대상 호스트 라이선스와 CCVM 접속 상태를 확인한 뒤 해당 단계부터 이어서 진행합니다.
4. **클라우드센터 가상머신 배포가 완료되었습니다.**라는 완료 안내와 각 항목의 **완료** 상태를 확인하고 **완료**를 누릅니다. Cube의 **클라우드센터 가상머신 상태**에서 CCVM이 실행 중인지 확인합니다.

## 2. 클라우드센터 구성과 최초 로그인 { #vm-mold-login }

1. Cube의 **ABLESTACK 설치 및 구성 단계 → 클라우드센터 구성**을 열고 확인 창에서 **구성**을 누릅니다. 클러스터당 한 번 실행합니다. 진행 로그에서 데이터베이스 초기화, Mold 서비스 시작 및 시스템 가상머신 템플릿 등록을 확인합니다. **클라우드센터 구성이 완료되었습니다.**가 표시되면 **닫기**를 누릅니다.
2. **관리 페이지 바로가기 → 클라우드센터**로 접속합니다. 예시 주소는 `https://192.168.0.10:18443/`입니다. 구성 완료 직후에도 서버와 네트워크 성능에 따라 웹 서비스가 응답하기까지 시간이 걸릴 수 있습니다. 접속 안내가 나타나면 잠시 기다렸다가 다시 열고, 계속 지연되면 CCVM의 실행 상태와 관리 브리지, 관리 단말에서 CCVM의 `18443` 포트로 연결할 수 있는지 확인합니다.
3. **포털 로그인**에서 사용자 이름 `ablestack`과 초기 비밀번호 `password`를 입력합니다. **도메인**은 비워 둡니다. 최초 로그인 시 표시되는 변경 화면에서 새 비밀번호를 두 번 입력한 뒤 변경된 비밀번호로 다시 로그인합니다.
4. **ABLESTACK 마법사**가 표시되면 **설치 계속**을 누릅니다. 대시보드가 바로 열리면 **인프라스트럭처 → Zone → Zone 추가**를 선택합니다.

![Mold의 초기 설치 마법사에서 설치 계속을 선택하는 화면](../assets/images/getting-started/hci-mold-zone/zone-setup-wizard.jpg){ .cube-capture-light loading=lazy }
![Mold의 초기 설치 마법사에서 설치 계속을 선택하는 화면](../assets/images/getting-started/hci-mold-zone/zone-setup-wizard-dark.jpg){ .cube-capture-dark loading=lazy }

## 3. Zone 유형, 물리 네트워크와 IP 주소 범위 구성 { #vm-mold-zone-network }

아래 단계는 **Core → 확장** Zone을 구성하는 예시입니다. 실제로 승인받은 DNS, 게이트웨이, 서브넷과 브리지 이름은 [IP 주소 작업표](install-guide-general-virtualization-overview.md#vm-network-plan)에서 확인합니다.

1. **Zone 유형**에서 **Core**, **Core Zone 유형**에서 **확장**을 선택합니다.
2. **Zone 상세**에서 Zone 이름(예시 `VM-Zone`), **IPv4 DNS 1**, **내부 DNS 1**과 필요한 보조 DNS를 입력합니다. **하이퍼바이저**는 **KVM**을 선택합니다. **격리 네트워크의 기본 게스트 CIDR**이 표시되면 기존 관리·스토리지·업무망과 겹치지 않는 계획된 대역을 적용합니다. 이 가이드의 예시는 `10.1.1.0/24`입니다.
3. **물리 네트워크**에서 트래픽 유형 옆의 편집 버튼을 열고 **KVM 트래픽 레이블**을 실제 브리지 이름으로 지정합니다. 예시처럼 Management, Public, Guest가 한 브리지를 사용하면 세 항목에 `bridge0`을 입력합니다. 망을 분리한 경우에는 아래 표처럼 각 브리지를 나눠 지정하고 모든 참여 호스트에서 실제 브리지 이름과 VLAN을 대조합니다.

| 트래픽 유형 | 브리지 연결 기준 |
| --- | --- |
| **MANAGEMENT** | Cube, Mold 및 시스템 VM의 관리망입니다. 예시는 `bridge0`입니다. |
| **PUBLIC** | 콘솔 프록시 등 시스템 VM이 서비스 트래픽에 사용하는 네트워크입니다. 별도 서비스망이면 해당 브리지를 지정합니다. |
| **GUEST** | 업무 VM 통신을 전달하는 망입니다. 스위치와 브리지에서 설계에 사용한 게스트 VLAN을 전달할 수 있어야 합니다. |
| **STORAGE** | 별도의 템플릿·ISO 전송망을 사용하는 경우 해당 브리지를 지정합니다. 외장 FC 또는 iSCSI LUN은 Cube에서 GFS2로 연결합니다. |

[![MANAGEMENT·PUBLIC·GUEST 트래픽과 KVM 브리지 레이블 입력 위치](../assets/images/getting-started/hci-mold-zone/zone-physical-network.jpg){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-physical-network.jpg){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-mold-network-light" }
[![MANAGEMENT·PUBLIC·GUEST 트래픽과 KVM 브리지 레이블 입력 위치](../assets/images/getting-started/hci-mold-zone/zone-physical-network-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-physical-network-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-mold-network-dark" }

### 서비스용·시스템 VM·게스트 IP 주소 지정 { #vm }

1. **서비스용 트래픽**에 Public 망의 게이트웨이, 넷마스크와 시작·종료 IP를 입력하고 **추가**를 클릭합니다. 예시는 `192.168.0.254`, `255.255.255.0`, `192.168.0.4`~`192.168.0.5`입니다. 태그가 필요한 망은 지정된 VLAN/VNI를 함께 입력합니다. Source NAT를 사용하는 격리 게스트망을 만들 경우 시스템 VM이 사용할 범위와 별도로 가상 라우터에 배정할 여유 Public IP를 확보합니다. 예시 사이트는 같은 서비스망에 `192.168.0.8`~`192.168.0.9`를 추가로 등록합니다.
2. **Pod**에서 이름(예시 `VM-Pod`), **예약된 시스템 게이트웨이**와 **예약된 시스템 넷마스크**에 실제 관리망 값을 입력합니다. **예약된 시스템 시작 IP 주소**와 **예약된 시스템 종료 IP 주소**는 콘솔 프록시 VM과 2차 스토리지 VM의 관리 통신에 사용됩니다. 예시 범위는 `192.168.0.6`~`192.168.0.7`입니다. 앞에서 추가한 Public 범위와 겹치지 않는지 확인합니다.
3. VLAN으로 격리하는 설계라면 **가상머신용 트래픽**에서 실제로 허용된 게스트 VLAN 시작·끝 번호를 입력합니다. 예시는 `201`~`250`입니다. 스위치와 호스트 설정을 대조하고 다음 단계로 이동합니다.

## 4. 클러스터와 첫 Cube 호스트 등록 { #vm-zone-first-host }

1. **리소스 추가 → 클러스터**에서 클러스터 이름(예시 `VM-Cluster`)과 호스트 CPU 아키텍처를 지정합니다. x86-64 서버는 **AMD 64 bits (x86_64)**를 선택합니다.
2. **호스트**에서 첫 호스트의 관리 IP 또는 Mold에서 해석 가능한 이름을 입력합니다. 예시는 `192.168.0.1`(`ablecube1`)입니다.
3. 사용자 이름에는 `root`를 입력합니다. 인증 방법을 **비밀번호**로 선택했다면 설치 후 변경한 현재 호스트 비밀번호를 입력합니다. 호스트 태그를 사용하는 환경은 배치 정책에 맞게 지정합니다.
4. [GFS2 확인](install-guide-general-virtualization-gfs.md#vm-gfs-ready)에서 이 호스트에 기본 스토리지 경로가 마운트된 것을 확인한 뒤 **다음**을 누릅니다.

## 5. GFS2 기본 스토리지와 NFS 2차 스토리지 등록 { #vm-mold-storage }

**리소스 추가 → 기본 스토리지**에서 다음 항목을 지정합니다. Mold는 이 공유 경로에 가상머신의 디스크 볼륨을 저장합니다.

| 입력 항목 | 값 |
| --- | --- |
| 이름 | 운영에서 사용할 표시 이름. 예시 `Primary Storage Glue GFS2` |
| 범위 | 이 단계에서 만든 클러스터에 연결합니다. 범위를 선택하는 화면에서는 **클러스터(Cluster)**를 지정합니다. |
| 제공자 | **DefaultPrimary** |
| 프로토콜 | **SharedMountPoint** |
| 경로 | **`/mnt/glue-gfs`**. Cube의 GFS2 기본 마운트 경로이며, 예정 호스트 전체에서 같은 공유 파일시스템을 가리키는지 확인합니다. |
| 스토리지 태그 | 오퍼링에서 태그로 스토리지를 지정하는 환경은 같은 태그를 적용합니다. 예시 `gfs2` |

입력하기 전에 Cube의 [GFS 디스크 정보](install-guide-general-virtualization-gfs.md#vm-gfs-ready)에서 **마운트 경로**를 확인합니다. Mold에서 **제공자 → 프로토콜 → 경로** 순서로 지정하고 **다음**을 누릅니다.

[![Mold 기본 스토리지 입력 예시의 DefaultPrimary, SharedMountPoint와 /mnt/glue-gfs](../assets/images/getting-started/vm-install/mold-primary-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/vm-install/mold-primary-light.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-light" }
[![Mold 기본 스토리지 입력 예시의 DefaultPrimary, SharedMountPoint와 /mnt/glue-gfs](../assets/images/getting-started/vm-install/mold-primary-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/vm-install/mold-primary-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-dark" }

**리소스 추가 → 2차 스토리지**에는 템플릿과 ISO를 제공할 저장소를 등록합니다. **제공자**에서 **NFS**를 선택하고 **이름**은 예를 들어 `Secondary Storage`로 지정합니다. **서버**에는 CCVM 관리 IP 주소(예시 `192.168.0.10`)를, **경로**에는 CCVM이 제공하는 고정 경로 **`/nfs/secondary`**를 입력합니다. 시스템 VM이 사용하는 네트워크에서 이 NFS에 접근할 수 있는지 확인합니다. **다른 스토리지에서 템플릿 복사**가 표시되면 처음 등록하는 환경에서는 기본값을 유지하고 **다음**을 누릅니다.

![CCVM 관리 IP 주소와 /nfs/secondary를 입력한 Mold 2차 스토리지 화면](../assets/images/getting-started/hci-mold-zone/zone-secondary-storage-light.png){ .cube-capture-light loading=lazy }
![CCVM 관리 IP 주소와 /nfs/secondary를 입력한 Mold 2차 스토리지 화면](../assets/images/getting-started/hci-mold-zone/zone-secondary-storage-dark.png){ .cube-capture-dark loading=lazy }

## 6. Zone 활성화, 나머지 호스트와 시스템 VM 확인 { #vm-zone-verify }

1. **시작 → Zone 시작**을 누르고 네트워크, Pod, 클러스터, 첫 호스트와 두 저장소의 생성 결과를 확인합니다. **호스트를 추가하는 중**에 시간이 걸릴 수 있습니다. 실패하면 해당 단계의 오류와 Mold 이벤트를 먼저 확인합니다. 첫 호스트의 관리망 접속, 이름 해석, 등록 자격 증명과 GFS2 마운트를 대조합니다. 이미 생성된 자원을 확인한 뒤 실패한 작업을 이어갑니다.
2. 완료 화면에서 **Zone 활성화**를 누릅니다. 첫 호스트만 구성하는 환경은 [Zone 구성 결과 확인](#vm-mold-health)으로 이동합니다. 나머지 호스트가 있으면 아래 절차로 등록합니다.

### 나머지 호스트 등록 { #vm-mold-add-hosts }

1. **인프라스트럭처 → 호스트 → 호스트 추가**에서 대상 **Zone**, **Pod**, **클러스터**를 선택합니다.
2. **호스트 이름**에 관리 IP 또는 Mold에서 해석되는 호스트명을 입력합니다. **사용자 이름**은 `root`입니다. **비밀번호** 인증을 선택할 때는 그 호스트의 최초 로그인 이후 변경된 비밀번호를 입력합니다.
3. **확인**을 누르고 같은 클러스터에 나머지 호스트를 한 대씩 등록합니다. 2대 구성에서는 예시 `ablecube2`(`192.168.0.2`)만 추가합니다. 3대 구성의 예시는 `ablecube2`와 `ablecube3`(`192.168.0.3`)입니다.

### Zone 구성 결과 확인 { #vm-mold-health }

1. 호스트가 실제 대수만큼 모두 표시되고 **실행 중**이며 리소스 상태가 정상인지 확인합니다. **기본 스토리지**의 GFS2와 **2차 스토리지**의 NFS가 해당 범위에 표시되고 활성 상태인지 확인합니다.
2. **인프라스트럭처 → 시스템 VM**에서 **콘솔 프록시 VM**과 **2차 스토리지 VM**의 상태와 Agent가 모두 **실행 중**인지 확인합니다. 시간이 지나도 실행되지 않으면 이벤트와 템플릿 등록 상태를 확인하고, NFS 서버의 IP 주소와 공유 경로 및 Pod·Public IP 주소와 브리지를 대조합니다.

## 기존 Mold에 클러스터 등록 { #vm-existing-mold }

1. [클러스터 구성 준비](install-guide-general-virtualization-cube.md#vm-cluster-first-host)에서 **기존 클라우드센터 연결**을 지정했는지 확인합니다. [이 VM 클러스터의 GFS2](install-guide-general-virtualization-gfs.md#vm-gfs-ready)가 모든 참여 호스트에서 정상일 때 진행합니다.
2. Cube에서 **기존 Mold에 클러스터 등록**을 열고 **기존 클라우드센터 열기**로 승인된 Mold에 로그인합니다. 해당 VM 클러스터를 추가할 기존 **Zone**과 **Pod**를 확인합니다.
3. Mold의 **인프라스트럭처 → 클러스터 → 클러스터 추가**에서 대상 **Zone**과 **Pod**를 지정합니다. 새 클러스터 이름과 **KVM** 하이퍼바이저, 호스트에 맞는 CPU 아키텍처를 지정하고 추가합니다.
4. [호스트 추가](#vm-mold-add-hosts)의 입력 기준에 따라 새 클러스터에 이 환경의 호스트를 모두 등록합니다. 기존 Zone의 다른 클러스터와 대상을 구분해 선택합니다.
5. **인프라스트럭처 → 기본 스토리지 → 기본 스토리지 추가**에서 **클러스터** 범위와 이번에 만든 클러스터를 선택합니다. [GFS2 기본 스토리지 입력값](#vm-mold-storage)에 따라 **DefaultPrimary → SharedMountPoint**를 선택하고 **경로**에 `/mnt/glue-gfs`를 입력합니다. 모든 새 호스트가 이 경로를 마운트하며, 기존 Zone의 **2차 스토리지**와 **시스템 VM**이 정상인지 확인합니다.
6. Cube로 돌아와 **기존 Mold에서 이 클러스터의 등록을 확인했습니다.**를 선택하고 **등록 완료**를 누릅니다. 이 VM 클러스터의 **기존 Mold에 클러스터 등록**이 완료로 표시되는지 확인합니다.

새 Mold를 배포한 환경은 [VM용 Wall 모니터링센터 구성](install-guide-general-virtualization-wall.md#vm-wall-setup), 기존 Mold를 사용하는 환경은 [공용 Wall 연결](install-guide-general-virtualization-wall.md#vm-shared-wall)로 이동합니다.
