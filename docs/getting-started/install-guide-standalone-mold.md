# Standalone용 Mold 설치와 Zone 구성 { .getting-started-guide }

[로컬 스토리지 `/mnt/glue`](install-guide-standalone-storage.md#standalone-storage-ready)를 준비한 뒤 같은 Cube에서 클라우드센터 가상머신(CCVM)을 배포합니다. 이어 Mold에 로그인해 Cube 호스트와 스토리지를 Zone에 등록합니다.

## 1. 클라우드센터 가상머신 배포 { #standalone-ccvm-deploy }

1. Cube에서 `/mnt/glue` 마운트와 가용 공간, 관리 브리지 상태를 확인합니다. [IP 주소 작업표](install-guide-standalone-overview.md#standalone-network-plan)의 CCVM IP 주소를 사용하고 다른 장비에 할당되지 않았는지 대조합니다.
2. **ABLESTACK 설치 및 구성 단계 → 클라우드센터 가상머신 배포**를 열고 개요에서 **다음**을 누릅니다.
3. **컴퓨트**에서 호스트 한 대 기준으로 **CPU 8 vCore**, **Memory 16 GiB**를 선택합니다. **ROOT Disk**는 **650 GiB (THIN Provisioning)**로 표시됩니다. CCVM 루트 디스크는 `/mnt/glue/ccvm.qcow2`에 배치됩니다. 초기 이미지 복사와 운영 중 디스크 사용량을 감당할 여유 공간을 확인합니다.
4. **네트워크 → 관리네트워크**에서 [Cube에서 구성한 관리 브리지](install-guide-standalone-cube.md#standalone-cube-network)를 선택합니다. 예시는 `bridge0`입니다. 별도 서비스망에서 Mold에 접속하도록 설계한 경우 **서비스네트워크**를 켜고 해당 망의 브리지를 선택합니다.

### 프로파일과 관리 IP 주소 확인 { #_1 }

**클러스터 및 네트워크 정보**에서 `cluster.json`으로부터 불러온 값을 대조합니다.

| 화면 항목 | Standalone 입력 예시 |
| --- | --- |
| Cube 호스트 | `ablecube1` 한 행, 관리 IP `192.168.0.1` |
| 호스트명(CCVM) | `ccvm` |
| 관리 NIC IP | `192.168.0.10/24`. CCVM 마법사는 IP 주소와 접두 길이를 한 칸에 표시합니다. |
| 관리 NIC Gateway·DNS | `192.168.0.254`와 `192.168.0.53` |
| 서비스 NIC | 서비스네트워크를 켠 경우 해당 망에서 예약한 IP, 접두 길이, 게이트웨이, DNS를 입력합니다. |

![Standalone CCVM 프로파일에 Cube 호스트 한 대와 CCVM 관리 IP 주소를 표시한 화면](../assets/images/getting-started/standalone-install/ccvm-profile-light.png){ .cube-capture-light loading=lazy }
![Standalone CCVM 프로파일에 Cube 호스트 한 대와 CCVM 관리 IP 주소를 표시한 화면](../assets/images/getting-started/standalone-install/ccvm-profile-dark.png){ .cube-capture-dark loading=lazy }

### 배포를 실행하고 결과 확인

1. **설정확인**에서 CPU·메모리, 브리지, 호스트와 CCVM IP 주소를 확인합니다. **배포**를 누르고 확인 창에서 실행합니다.
2. **구성** 화면에서 **호스트 상태 체크**, **클라우드센터 초기화**, **가상머신 초기 설정 이미지 생성**, **클라우드센터 가상머신 생성**, **OS 이미지 적재 및 가상머신 시작**, **가상머신 초기 설정 확인 및 라이선스 등록**을 확인합니다.
3. 이미지 복제와 최초 부팅이 지연되면 **로그 보기**에서 진행률과 마지막 작업을 확인합니다. 라이선스 단계에서 실패해 **라이선스 다시 등록**이 표시되면 Cube의 라이선스 상태와 CCVM 관리망 연결을 확인한 뒤 해당 단계부터 진행합니다.
4. **클라우드센터 가상머신 배포가 완료되었습니다.**가 표시되면 **완료**를 누릅니다. Cube에서 CCVM이 실행 중이고 **클라우드센터 구성**이 다음 단계인지 확인합니다.

## 2. 클라우드센터 구성과 최초 로그인 { #standalone-mold-login }

1. Cube의 **ABLESTACK 설치 및 구성 단계 → 클라우드센터 구성**을 열고 확인 창에서 **구성**을 누릅니다. 진행 로그에서 데이터베이스 초기화, Mold 서비스 시작 및 시스템 가상머신 템플릿 등록을 확인합니다. **클라우드센터 구성이 완료되었습니다.**가 표시되면 **닫기**를 누릅니다.
2. **관리 페이지 바로가기 → 클라우드센터**로 접속합니다. 예시 주소는 `https://192.168.0.10:18443/`입니다. 구성 완료 직후에도 서버와 네트워크 성능에 따라 웹 서비스가 응답하기까지 시간이 걸릴 수 있습니다. 접속 안내가 나타나면 잠시 기다렸다가 다시 열고, 계속 지연되면 CCVM이 실행 중인지, 관리 IP와 브리지가 프로파일과 일치하는지, 관리 단말에서 CCVM의 `18443` 포트로 연결할 수 있는지 확인합니다.
3. **포털 로그인**에서 사용자 이름 `ablestack`과 초기 비밀번호 `password`를 입력합니다. **도메인**은 비워 둡니다. 최초 로그인 시 표시되는 변경 화면에서 새 비밀번호를 두 번 입력한 뒤 변경된 비밀번호로 다시 로그인합니다.
4. **ABLESTACK 마법사**가 표시되면 **설치 계속**을 누릅니다. 대시보드가 바로 열리면 **인프라스트럭처 → Zone → Zone 추가**를 선택합니다.

![Mold의 초기 설치 마법사에서 설치 계속을 선택하는 화면](../assets/images/getting-started/hci-mold-zone/zone-setup-wizard.jpg){ .cube-capture-light loading=lazy }
![Mold의 초기 설치 마법사에서 설치 계속을 선택하는 화면](../assets/images/getting-started/hci-mold-zone/zone-setup-wizard-dark.jpg){ .cube-capture-dark loading=lazy }

## 3. Zone 유형, 물리 네트워크와 IP 주소 범위 구성 { #standalone-zone-network }

아래 단계는 **Core → 확장** Zone을 구성하는 예시입니다. 실제로 승인받은 DNS, 게이트웨이, 서브넷과 브리지 이름은 [IP 주소 작업표](install-guide-standalone-overview.md#standalone-network-plan)에서 확인합니다.

1. **Zone 유형**에서 **Core**, **Core Zone 유형**에서 **확장**을 선택합니다.
2. **Zone 상세**에서 Zone 이름(예시 `Standalone-Zone`)을 입력합니다. **IPv4 DNS 1**에는 게스트가 사용할 DNS를, **내부 DNS 1**에는 시스템 VM의 관리망에서 접근할 DNS를 입력합니다. 이 예시는 두 항목 모두 `192.168.0.53`을 사용합니다. **하이퍼바이저**는 **KVM**을 선택합니다. **격리 네트워크의 기본 게스트 CIDR**이 표시되면 기존 망과 겹치지 않는 값(예시 `10.1.1.0/24`)을 입력합니다. 클러스터 범위의 **SharedMountPoint**에 VM 디스크를 배치할 수 있도록 **사용자 VM에 로컬 스토리지 사용**과 **시스템 VM용 로컬 스토리지**는 선택 해제 상태로 둡니다. **공용 Zone**을 끈 환경은 다음 단계에서 시험 계정이 Zone을 사용할 수 있도록 대상 도메인을 지정합니다.
3. **물리 네트워크**에서 트래픽 유형 옆의 편집 버튼을 열고 **KVM 트래픽 레이블**을 실제 브리지 이름으로 지정합니다. 예시처럼 Management, Public, Guest가 한 브리지를 사용하면 세 항목에 `bridge0`을 입력합니다. 망을 분리한 경우 아래 표에 따라 각 브리지를 지정하고 Cube의 실제 브리지 이름과 스위치 VLAN을 대조합니다.

| 트래픽 유형 | 브리지 연결 기준 |
| --- | --- |
| **MANAGEMENT** | Cube, Mold 및 시스템 VM의 관리망입니다. 예시는 `bridge0`입니다. |
| **PUBLIC** | 콘솔 프록시 등 시스템 VM이 서비스 트래픽에 사용하는 네트워크입니다. 별도 서비스망이면 해당 브리지를 지정합니다. |
| **GUEST** | 업무 VM 통신을 전달하는 망입니다. 스위치와 브리지에서 설계에 사용한 게스트 VLAN을 전달할 수 있어야 합니다. |
| **STORAGE** | 별도의 템플릿·ISO 전송망을 사용하는 경우 해당 브리지를 지정합니다. |

[![MANAGEMENT·PUBLIC·GUEST 트래픽과 KVM 브리지 레이블 입력 위치](../assets/images/getting-started/hci-mold-zone/zone-physical-network.jpg){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-physical-network.jpg){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="standalone-mold-network-light" }
[![MANAGEMENT·PUBLIC·GUEST 트래픽과 KVM 브리지 레이블 입력 위치](../assets/images/getting-started/hci-mold-zone/zone-physical-network-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-mold-zone/zone-physical-network-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="standalone-mold-network-dark" }

### 서비스용·시스템 VM·게스트 IP 주소 지정 { #standalone-zone-ip-ranges }

1. **서비스용 트래픽**에 Public 망의 게이트웨이, 넷마스크와 시작·종료 IP를 입력하고 **추가**를 클릭합니다. 예시는 `192.168.0.254`, `255.255.255.0`, `192.168.0.4`~`192.168.0.5`입니다. Public 망을 태그 없이 연결한 예시에서는 VLAN/VNI를 비워 둡니다. 태그가 필요한 사이트는 지정된 VLAN/VNI를 넣습니다. Source NAT를 사용하는 격리 게스트망을 만들 경우 시스템 VM이 사용할 범위와 별도로 가상 라우터에 배정할 여유 Public IP를 확보합니다. 예시 사이트는 같은 서비스망에 `192.168.0.8`~`192.168.0.9`를 추가로 등록합니다.
2. **Pod**에서 이름(예시 `Standalone-Pod`), **예약된 시스템 게이트웨이**와 **예약된 시스템 넷마스크**에 실제 관리망 값을 입력합니다. **예약된 시스템 시작 IP 주소**와 **예약된 시스템 종료 IP 주소**는 콘솔 프록시 VM과 2차 스토리지 VM의 관리 통신에 사용됩니다. 예시 범위는 `192.168.0.6`~`192.168.0.7`입니다. 앞에서 추가한 Public 범위와 겹치지 않는지 확인합니다.
3. **가상머신용 트래픽**의 VLAN 범위는 게스트 네트워크 설계에 맞게 지정합니다. 태그를 쓰는 경우 스위치와 브리지에서 허용한 범위(예시 `201`~`250`)를 입력합니다. 태그를 할당하지 않는 L2 구성은 시험용 게스트망을 만들 때 사이트에서 확인한 물리 네트워크와 태그 미사용 설정을 적용합니다. Zone에서 VLAN 범위 입력이 필수이면 해당 물리 네트워크에 승인된 범위를 지정합니다.

## 4. 클러스터와 Cube 호스트 등록 { #standalone-zone-host }

### OVS를 사용하는 호스트의 에이전트 설정 { #standalone-ovs-agent }

사이트에서 OVS 브리지를 사용하도록 구성한 경우, 호스트를 등록하기 전에 Cube 터미널에서 에이전트 설정을 적용합니다. `/etc/mold/agent/agent.properties` 또는 설치 환경의 `/etc/cloudstack/agent/agent.properties` 중 실제 파일을 확인해 백업한 뒤 아래 값을 적용합니다. 같은 키가 이미 있으면 기존 항목을 수정합니다. [KVM 호스트 등록 전 OVS 설정](https://docs.cloudstack.apache.org/en/4.22.2.0/installguide/configuration.html#adding-a-host)

```properties
network.bridge.type=openvswitch
libvirt.vif.driver=com.cloud.hypervisor.kvm.resource.OvsVifDriver
```

`ovs-vsctl show`로 실제 브리지와 포트를 확인하고, 에이전트가 이미 실행 중이면 `systemctl restart mold-agent.service`로 설정을 적용합니다. 설치된 서비스 이름이 `cloudstack-agent.service`인 서버는 그 이름으로 재시작합니다. Mold의 KVM 트래픽 레이블은 승인된 OVS 브리지 이름과 일치해야 합니다. Linux 브리지를 쓰는 예시 환경은 아래 호스트 등록부터 진행합니다.

### 호스트 등록

1. **리소스 추가 → 클러스터**에서 클러스터 이름(예시 `Standalone-Cluster`)과 호스트 CPU 아키텍처를 지정합니다. x86-64 서버는 **AMD 64 bits (x86_64)**를 선택합니다.
2. **호스트**에서 Cube 호스트의 관리 IP 또는 Mold에서 해석 가능한 이름을 입력합니다. 예시는 `192.168.0.1`(`ablecube1`)입니다.
3. 예시의 호스트 등록은 **인증 방법 → 비밀번호**를 선택하고, 사용자 이름 `root`와 [Cube 첫 로그인에서 변경한 호스트 비밀번호](install-guide-standalone-cube.md#standalone-cube-login)를 사용합니다. CCVM에서 이 호스트의 관리 IP로 SSH가 도달해야 합니다. 호스트 태그를 사용하는 환경은 배치 정책과 오퍼링의 태그를 대조합니다.
4. [로컬 스토리지 상태](install-guide-standalone-storage.md#standalone-storage-ready)에서 `/mnt/glue`가 마운트된 것을 확인한 뒤 **다음**을 누릅니다.

## 5. 기본 스토리지와 NFS 2차 스토리지 등록 { #standalone-zone-storage }

**리소스 추가 → 기본 스토리지**에 Cube의 로컬 파일시스템을 아래와 같이 등록합니다. Mold는 이 저장소에 가상머신 루트와 데이터 볼륨을 배치합니다.

| 항목 | 입력값 |
| --- | --- |
| 이름 | 예시 `Primary Storage Local` |
| 범위 | **클러스터(Cluster)** |
| 제공자 | **DefaultPrimary** |
| 프로토콜 | **SharedMountPoint** |
| 경로 | **`/mnt/glue`**. Cube에 마운트된 Standalone 로컬 스토리지 경로입니다. |
| 스토리지 태그 | 오퍼링에서 태그로 이 저장소를 선택하는 경우만 같은 태그를 입력합니다. 예시는 `glue`입니다. |

Mold에 입력한 경로를 [Cube에서 확인한 마운트 지점](install-guide-standalone-storage.md#standalone-storage-ready)과 대조하고 **다음**을 누릅니다. 이 프로토콜은 Cube에 이미 마운트된 경로를 사용합니다. [SharedMountPoint의 동작 방식](https://docs.cloudstack.apache.org/en/4.22.2.0/installguide/configuration.html#add-primary-storage)

**리소스 추가 → 2차 스토리지**에서 **제공자**는 **NFS**, **이름**은 예를 들어 `Secondary Storage`를 지정합니다. **서버**에는 CCVM의 관리 IP(예시 `192.168.0.10`), **경로**에는 CCVM이 제공하는 고정 경로 **`/nfs/secondary`**를 입력합니다. Cube와 시스템 VM이 사용하는 망에서 이 NFS에 접근할 수 있어야 합니다. **다른 스토리지에서 템플릿 복사**가 표시되면 기본값을 유지합니다. 첫 Zone에서는 복사할 기존 저장소가 없으므로 [시험 VM용 이미지](install-guide-standalone-verify.md#standalone-test-image)는 Zone 활성화 후 별도로 등록합니다. 입력을 확인하고 **다음**을 누릅니다.

![CCVM 관리 IP 주소와 /nfs/secondary를 입력한 Mold 2차 스토리지 화면](../assets/images/getting-started/hci-mold-zone/zone-secondary-storage-light.png){ .cube-capture-light loading=lazy }
![CCVM 관리 IP 주소와 /nfs/secondary를 입력한 Mold 2차 스토리지 화면](../assets/images/getting-started/hci-mold-zone/zone-secondary-storage-dark.png){ .cube-capture-dark loading=lazy }

## 6. Zone 활성화와 시스템 VM 확인 { #standalone-zone-verify }

1. **시작 → Zone 시작**을 누릅니다. 네트워크, Pod, 클러스터, 호스트와 두 저장소의 생성 결과를 확인합니다. 호스트 등록이 지연되거나 실패하면 Mold의 이벤트에서 실패 지점을 확인하고, Cube의 관리망 접속, 변경한 `root` 비밀번호와 `/mnt/glue` 마운트를 대조합니다. 다시 진행하기 전에 이미 생성된 자원을 확인합니다.
2. 완료 화면에서 **Zone 활성화**를 누릅니다. **인프라스트럭처 → Zone**에서 대상 Zone이 활성 상태인지 확인합니다. 이어 **인프라스트럭처 → 호스트**에서 이 Zone의 Pod·클러스터에 Cube 호스트 `ablecube1` 한 대가 등록됐고 **실행 중**인지 확인합니다. 호스트 상세에서 리소스와 라이선스 상태를 확인합니다.
3. **인프라스트럭처 → 기본 스토리지**에서 클러스터에 등록한 `SharedMountPoint`가 연결됐는지, **2차 스토리지**에서 CCVM NFS가 등록됐는지 확인합니다.
4. **인프라스트럭처 → 시스템 VM**에서 **콘솔 프록시 VM**과 **2차 스토리지 VM**이 **실행 중**이며 Agent가 연결됐는지 확인합니다. 기동이 계속 지연되면 시스템 VM 이벤트, 시스템 템플릿 등록 상태, NFS 서버의 IP 주소와 공유 경로, Public·Pod 예약 IP 주소와 브리지 연결을 확인합니다.

Mold에서 Zone과 시스템 VM을 확인했으면 [Wall 모니터링센터 구성](install-guide-standalone-wall.md)으로 이동합니다.
