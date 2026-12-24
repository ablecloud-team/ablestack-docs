# HCI용 Glue 설치와 스토리지센터 구성 { .getting-started-guide }

ABLESTACK 4.10 Europa에서 Cube 호스트마다 **스토리지센터 가상머신(SCVM)**을 배포합니다. 각 SCVM에 해당 호스트의 스토리지 디바이스와 네트워크를 연결한 뒤, Glue에서 여러 SCVM을 하나의 스토리지 클러스터로 구성합니다.

## SCVM 배포 전에 확인 { #before-scvm-deploy }

| 준비 항목 | 확인 기준 |
| --- | --- |
| Cube 호스트 | 예정된 모든 호스트에서 [클러스터 구성 준비 완료 확인](install-guide-cube-cluster.md#verify-cluster-setup)을 마쳤습니다. Cube의 **ABLESTACK 설치 및 구성 단계**에 **스토리지센터 가상머신 배포**가 **다음 단계**로 표시됩니다. |
| 호스트 시간 | 모든 Cube에서 [시간 동기화 상태](install-guide-cube-cluster.md#verify-hci-time-sync)를 확인했습니다. |
| 스토리지 디바이스 | 호스트별로 Glue에 제공할 디스크 또는 PCI 장치의 모델과 식별자를 기록했습니다. Cube 부팅 디스크, 운영 중인 VM 디스크, 데이터를 보존해야 할 디스크는 작업 대상에서 제외합니다. |
| IP 주소와 포트 | [HCI IP 주소 작업표](getting-started-overview.md#network-plan)에 SCVM 관리·PN·CN IP 주소, 물리 NIC 또는 브리지, 스위치 포트와 MTU를 기록했습니다. |
| 컴퓨트 자원 | SCVM에 할당할 CPU와 메모리, SCVM의 ROOT Disk를 저장할 호스트 공간을 확인했습니다. |

## 1. 배포 마법사를 열고 컴퓨트 자원 지정 { #scvm-compute }

1. 배포할 호스트의 Cube 웹 콘솔에 접속합니다. 왼쪽 **ABLESTACK**에서 **스토리지센터 가상머신 배포**를 열고, **개요**에서 준비 항목을 확인한 뒤 **다음**을 누릅니다.
2. **가상머신 장치 구성 → 컴퓨트**에서 **CPU**와 **Memory**를 선택합니다. SCVM이 관리할 디스크 수와 총 용량에 따라 아래 표의 기준을 적용합니다.
3. **ROOT Disk**에 **150 GiB (THIN Provisioning)**이 표시되는지 확인하고 **다음**을 누릅니다. ROOT Disk는 SCVM 운영체제용입니다. Glue의 스토리지 디바이스는 이후 디스크 단계에서 선택합니다.

| 컴퓨트 항목 | 마법사 권장 기준 |
| --- | --- |
| CPU | SCVM이 관리할 디스크가 10개 이하면 8 vCore, 10개를 초과하면 16 vCore 이상을 선택합니다. |
| Memory | 디스크 총 용량이 10 TB 이하면 16 GiB, 10 TB 초과~30 TB 이하면 32 GiB, 30 TB를 초과하면 64 GiB를 선택합니다. |

## 2. 기존 파티션 확인과 디스크 초기화 { #scvm-disk-initialize }

**가상머신 장치 구성 → 디스크 초기화** 화면에서는 호스트의 디스크와 파티션·파일시스템 유무가 표시됩니다. 기존 파티션, 파일시스템 또는 LVM이 있는 디스크는 이후 **디스크** 단계에서 스토리지 디바이스로 선택할 수 없습니다. 사용할 디스크에 초기화가 필요 없으면 **건너뛰기**를 눌러 디스크 선택으로 이동합니다.

!!! danger "디스크 초기화 후에는 데이터를 복구할 수 없습니다"
    **데이터 삭제 및 초기화**를 실행하면 선택한 디스크의 파티션, LVM 및 모든 데이터가 삭제됩니다. 이 작업은 되돌릴 수 없습니다. 스토리지용으로 배정했고 기존 데이터를 삭제해도 되는 디스크인지 호스트명·장치명·모델·용량을 작업표와 대조한 뒤 실행하세요.

[![디스크 초기화 화면의 장치 목록과 선택한 디스크 초기화·건너뛰기 버튼](../assets/images/getting-started/hci-scvm-deploy/scvm-disk-prepare-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-disk-prepare-light.png){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-scvm-light-deploy" }
[![디스크 초기화 화면의 장치 목록과 선택한 디스크 초기화·건너뛰기 버튼](../assets/images/getting-started/hci-scvm-deploy/scvm-disk-prepare-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-disk-prepare-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-scvm-dark-deploy" }

1. 삭제할 데이터가 없고 스토리지 디바이스로 재사용하기로 확정한 디스크만 선택합니다. Cube 운영체제, 마운트된 파일시스템, 실행 중인 가상머신이 사용하는 디스크는 초기화할 수 없습니다.
2. **선택한 디스크 초기화**를 누릅니다. **디스크 초기화 확인** 창에서 **현재 호스트**와 **초기화 디스크 목록**을 다시 대조합니다.
3. 대상이 맞을 때만 확인란에 `확인했습니다`를 정확히 입력하고 **데이터 삭제 및 초기화**를 누릅니다. 여러 디스크를 선택한 경우 한 개씩 순서대로 처리됩니다.
4. 결과를 확인한 뒤 **디스크** 단계에서 초기화한 디스크가 선택 가능한지 확인합니다. 목록이 갱신되지 않았으면 초기화 화면의 **디스크 목록 새로고침**으로 장치 상태를 다시 확인합니다.

[![데이터 삭제가 되돌릴 수 없다고 표시된 디스크 초기화 확인 창](../assets/images/getting-started/hci-scvm-deploy/scvm-disk-warning-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-disk-warning-light.png){ .glightbox data-type="image" data-width="min(80vw, 842px)" data-gallery="hci-scvm-light-deploy" }
[![데이터 삭제가 되돌릴 수 없다고 표시된 디스크 초기화 확인 창](../assets/images/getting-started/hci-scvm-deploy/scvm-disk-warning-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-disk-warning-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 842px)" data-gallery="hci-scvm-dark-deploy" }

## 3. 스토리지 디바이스를 SCVM에 할당 { #scvm-disk-mode }

**가상머신 장치 구성 → 디스크**에서 **디스크 구성 방식**을 선택합니다. 여기서 할당한 장치가 이후 Glue에서 스토리지 디바이스를 구성할 대상이 됩니다.

=== "PCI Passthrough"

    RAID 컨트롤러 또는 PCIe NVMe 장치처럼 **PCI 장치 단위**로 SCVM에 직접 할당할 때 사용합니다.

    1. **디스크 구성 방식 → PCI Passthrough**를 선택합니다.
    2. **디바이스 장치**에서 작업표에 등록한 PCI 주소와 모델을 대조해 전용 장치를 선택합니다. RAID 컨트롤러를 선택하면 그 컨트롤러에 연결된 디스크를 SCVM에서 관리하므로, Cube OS가 사용하는 컨트롤러와 분리돼 있어야 합니다. PCI 장치나 NIC를 직접 할당하려면 서버에서 IOMMU를 지원하고 활성화했는지 확인합니다.
    3. 선택한 장치와 하위 디스크에 Cube OS, 운영 중인 가상머신 또는 보존 대상 데이터가 연결돼 있는지 확인합니다. 전용으로 확보한 장치만 선택하고 **다음**을 누릅니다.

    [![PCI Passthrough 선택과 RAID 컨트롤러 목록](../assets/images/getting-started/hci-scvm-deploy/scvm-pci-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-pci-light.png){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-scvm-light-deploy" }
    [![PCI Passthrough 선택과 RAID 컨트롤러 목록](../assets/images/getting-started/hci-scvm-deploy/scvm-pci-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-pci-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-scvm-dark-deploy" }

=== "Disk Passthrough"

    호스트에 연결된 **개별 디스크 전체**를 SCVM에 할당할 때 사용합니다.

    1. **디스크 구성 방식 → Disk Passthrough**를 선택합니다.
    2. **디바이스 장치**에서 작업표에 배정된 디스크만 선택합니다. `/dev/sdX` 같은 장치명은 호스트마다 달라질 수 있으므로 모델, 용량과 장치 식별자를 함께 대조합니다.
    3. 기존 파티션 등으로 사용할 수 없는 디스크는 비활성화되고 빨간 ×가 표시됩니다. 배정된 디스크의 기존 데이터를 삭제하기로 결정했다면 [디스크 초기화](#scvm-disk-initialize) 단계에서 해당 디스크를 확인한 뒤 돌아옵니다.
    4. 스토리지 클러스터에 사용할 디스크만 체크되어 있는지 확인하고 **다음**을 누릅니다.

    [![Disk Passthrough에서 데이터 디스크를 선택하고 사용 불가 디스크가 구분된 화면](../assets/images/getting-started/hci-scvm-deploy/scvm-disk-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-disk-light.png){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-scvm-light-deploy" }
    [![Disk Passthrough에서 데이터 디스크를 선택하고 사용 불가 디스크가 구분된 화면](../assets/images/getting-started/hci-scvm-deploy/scvm-disk-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-disk-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-scvm-dark-deploy" }

## 4. SCVM 관리 NIC와 스토리지 NIC 지정 { #scvm-network-mode }

**가상머신 장치 구성 → 네트워크**에서 먼저 **관리 NIC용 Bridge**에 [Cube 호스트의 관리 브리지](install-guide-cube-network.md#management-bridge)를 지정합니다. 관리 브리지 이름의 예시는 `bridge0`입니다.

**스토리지 NIC 구성 방식**은 PN과 CN에 연결할 장치를 고르는 항목입니다. **PN**은 스토리지 요청을 받는 망이고, **CN**은 스토리지 노드 간 복제·복구에 사용하는 망입니다. 작업표에 기록한 방식의 탭을 선택하세요. NIC를 직접 전달하는 경우 호스트의 관리망·HPN에 사용 중인 NIC는 선택 대상에서 제외합니다.

=== "NIC Passthrough 단일"

    링크 이중화를 고려하지 않는 구성입니다. **PN과 CN에 서로 다른 물리 NIC를 한 개씩**, 총 두 개를 직접 할당합니다.

    1. **NIC Passthrough 단일 네트워크 구성**을 선택합니다.
    2. **PN 네트워크**에는 스토리지 서비스망에 케이블이 연결된 전용 NIC를 지정합니다.
    3. **CN 네트워크**에는 복제망에 연결된 다른 전용 NIC를 지정합니다. 예를 들어 `ens3f0`이 PN에, `ens3f1`이 CN에 연결되어 있다면 각각 해당 항목에 지정합니다. 실제 배포에서는 해당 호스트의 포트 이름과 스위치 연결을 대조합니다.
    4. 두 링크의 연결 상태를 확인하고 **다음**을 누릅니다. 어느 한 링크가 끊기면 해당 망의 SCVM 연결이 중단됩니다.

    [![PN과 CN에 각각 물리 NIC 한 개가 지정된 SCVM 네트워크 화면](../assets/images/getting-started/hci-scvm-deploy/scvm-network-single-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-network-single-light.png){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-scvm-light-scvm-network-single" }
    [![PN과 CN에 각각 물리 NIC 한 개가 지정된 SCVM 네트워크 화면](../assets/images/getting-started/hci-scvm-deploy/scvm-network-single-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-network-single-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1030px)" data-gallery="hci-scvm-dark-scvm-network-single" }

=== "NIC Passthrough 이중화"

    **서로 다른 물리 NIC 네 개**를 SCVM에 직접 할당합니다. PN에 두 개, CN에 두 개를 지정하고 마법사에서 망별 본드를 설정합니다.

    1. **NIC Passthrough 이중화 네트워크 구성**을 선택합니다.
    2. **PN 네트워크 NIC 1번·2번**에 PN용 포트 두 개를 선택합니다. **CN 네트워크 NIC 1번·2번**에는 CN용 포트 두 개를 선택합니다. 관리 브리지나 Cube의 HPN에 사용 중인 물리 포트는 SCVM에 직접 할당하는 대상에서 제외합니다.
    3. PN 쪽 **본딩 설정**을 엽니다. **멤버 NIC**가 맞는지 확인하고 **본드 이름**(예: `bond-pn`), **본딩 모드**, **링크 모니터링**, **MTU**를 현장 설계에 맞춰 설정한 뒤 **저장**을 누릅니다.
    4. CN 쪽 **본딩 설정**에서도 CN 전용 멤버 두 개를 확인합니다. PN과 다른 본드 이름(예: `bond-cn`)을 지정하고 **저장**을 누릅니다.
    5. 네 포트와 두 본드가 화면에 표시되는지 확인하고 **다음**을 누릅니다. 이후 화면에서는 PN·CN IP 주소가 각각 **PN 네트워크 본드 IP**, **CN 네트워크 본드 IP**로 표시됩니다.

    | 본딩 설정 | 적용 기준 |
    | --- | --- |
    | 본딩 모드 | 활성/대기 설계에는 **활성 백업**을 선택합니다. **802.3ad (LACP)**를 사용하는 경우 스위치의 집성 구성도 일치시킵니다. |
    | 링크 모니터링 | 조직의 설계에 따라 방식을 선택합니다. **MII**를 사용할 경우 검사 주기와 링크 동작·해제 지연을 확인합니다. |
    | MTU | 같은 본드의 두 멤버와 전송 경로에서 사용할 값을 맞춥니다. UI의 기본값은 9000이며, 스위치와 상대 포트 설정에 맞춰 적용합니다. |

    [![PN과 CN 각각에 두 NIC와 본딩 설정 버튼을 표시한 예시 화면](../assets/images/getting-started/hci-scvm-deploy/scvm-network-redundant-light.jpg){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-network-redundant-light.jpg){ .glightbox data-type="image" data-width="min(80vw, 1040px)" data-gallery="hci-scvm-light-scvm-network-redundant" }

    [![PN과 CN 각각에 두 NIC와 본딩 설정 버튼을 표시한 예시 화면](../assets/images/getting-started/hci-scvm-deploy/scvm-network-redundant-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-network-redundant-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1040px)" data-gallery="hci-scvm-dark-scvm-network-redundant" }
    [![PN 네트워크 본딩 설정에서 멤버와 본드 옵션을 확인하는 예시 화면](../assets/images/getting-started/hci-scvm-deploy/scvm-network-bond-light.jpg){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-network-bond-light.jpg){ .glightbox data-type="image" data-width="min(80vw, 840px)" data-gallery="hci-scvm-light-scvm-network-bond" }

    [![PN 네트워크 본딩 설정에서 멤버와 본드 옵션을 확인하는 예시 화면](../assets/images/getting-started/hci-scvm-deploy/scvm-network-bond-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-network-bond-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 840px)" data-gallery="hci-scvm-dark-scvm-network-bond" }

=== "Bridge 네트워크"

    SCVM에 스토리지용 NIC를 직접 전달하기 어려운 환경에서는 Cube 호스트에 미리 만든 PN·CN 브리지에 SCVM을 연결합니다.

    1. [Cube 스토리지망 구성](install-guide-cube-network.md#storage-network)에서 PN용 NIC와 CN용 NIC를 별도 본드·브리지로 구성합니다. 예시는 `bond-pn → bridge-PN`, `bond-cn → bridge-CN`입니다.
    2. SCVM 배포 마법사에서 **Bridge 네트워크 구성**을 선택합니다. **PN 네트워크**에는 `bridge-PN`, **CN 네트워크**에는 `bridge-CN`을 지정합니다. 실제 설치에서는 호스트에서 생성한 서로 다른 두 브리지의 이름을 선택합니다.
    3. 호스트 HPN을 분리한 설계에서는 두 브리지의 호스트 IPv4·IPv6를 **사용 안 함**으로 둡니다. HPN과 PN을 공유하는 설계에서는 `bridge-PN`에만 호스트 HPN IPv4가 있습니다. `bridge-CN`의 호스트 IPv4·IPv6는 **사용 안 함** 상태를 확인합니다.
    4. 관리 브리지, PN 브리지, CN 브리지가 계획과 맞는지 확인하고 **다음**을 누릅니다. SCVM의 PN·CN IP 주소는 아래 단계에서 확인합니다.

    [![관리용 Bridge와 서로 다른 PN·CN 호스트 브리지를 선택한 예시 화면](../assets/images/getting-started/hci-scvm-deploy/scvm-network-bridge-light.jpg){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-network-bridge-light.jpg){ .glightbox data-type="image" data-width="min(80vw, 1040px)" data-gallery="hci-scvm-light-scvm-network-bridge" }

    [![관리용 Bridge와 서로 다른 PN·CN 호스트 브리지를 선택한 예시 화면](../assets/images/getting-started/hci-scvm-deploy/scvm-network-bridge-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-network-bridge-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1040px)" data-gallery="hci-scvm-dark-scvm-network-bridge" }

## 5. 클러스터 프로파일과 SCVM IP 주소 대조 { #scvm-profile }

**클러스터 및 네트워크 정보**는 [클러스터 구성 준비](install-guide-cube-cluster.md#create-cluster-profile) 때 저장한 `cluster.json`에서 호스트별 프로파일을 불러옵니다. 현재 호스트명이 목록의 행과 일치하는지 먼저 확인하고, 아래의 조회 전용 값이 그 행과 같은지 대조합니다. 다른 호스트의 값이 표시되거나 필요한 값이 비어 있으면 배포를 멈추고 현재 Cube 호스트명과 적용한 프로파일을 확인합니다.

| 화면 항목 | 확인 기준 |
| --- | --- |
| 호스트명(SCVM) | 현재 호스트의 프로파일 순번을 사용합니다. 예를 들어 `ablecube1`의 SCVM 이름은 `scvm1`입니다. |
| 관리 NIC IP | 현재 호스트 행의 **SCVM MNGT IP**가 표시됩니다. 접두 길이가 함께 표시되면 관리망 작업표와 대조합니다. |
| 관리 NIC Gateway·DNS | 관리망에서 사용할 게이트웨이와 DNS가 계획과 같습니다. |
| PN 네트워크 NIC IP 또는 본드 IP | 현재 호스트 행의 **SCVM PN IP**를 사용합니다. Cube 호스트의 HPN IP와는 별도로 배정된 IP 주소입니다. |
| CN 네트워크 NIC IP 또는 본드 IP | 현재 호스트 행의 **SCVM CN IP**를 사용합니다. |
| CCVM 관리 IP | 새 클라우드센터를 배포하는 경우 해당 CCVM에 예약한 관리 IP를 확인합니다. |

## 6. 배포 실행 및 호스트별 완료 확인 { #scvm-deploy }

1. **다음 → 설정확인**에서 CPU·Memory, 디스크 할당 방식과 장치, 관리 브리지, PN·CN 포트 또는 브리지, SCVM IP 주소를 작업표와 대조합니다. 이중화 방식은 두 본드의 이름·모드·MTU도 확인합니다. 수정할 항목이 있으면 해당 단계로 돌아갑니다.
2. **구성**을 누르고 **스토리지센터 가상머신 배포 진행** 창에서 **실행**을 선택합니다.
3. 구성 화면에서 **스토리지센터 가상머신 초기화 작업**, **가상머신 초기 설정 이미지 생성**, **스토리지센터 가상머신 구성**, **스토리지센터 가상머신 배포**가 모두 **완료**가 될 때까지 기다립니다. 실패가 표시되면 해당 단계의 상세 로그를 확인합니다.
4. **완료** 화면의 안내를 읽고 마법사를 닫습니다. 대상 호스트의 **Cube → 가상 머신**에서 새 SCVM이 실행 중인지 확인합니다.
5. 나머지 모든 HCI 호스트에서 위 절차를 반복합니다. 각 호스트에서 그 서버에 배정된 디스크와 물리 포트의 이름, SCVM IP 주소를 확인합니다.

모든 호스트에서 배포를 마치면 Cube의 **ABLESTACK 설치 및 구성 단계**에 **스토리지센터 가상머신 배포**가 **완료**, **스토리지센터 구성**이 **다음 단계**로 표시됩니다. 배포 직후 **배포 상태 확인 중**이 보이면 상태가 갱신될 때까지 기다립니다.

[![SCVM 배포 완료와 스토리지센터 구성 단계가 표시된 Cube 전체 화면](../assets/images/getting-started/hci-scvm-deploy/scvm-ready-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-ready-light.png){ .glightbox data-type="image" data-width="min(80vw, 1920px)" data-gallery="hci-scvm-light-deploy" }
[![SCVM 배포 완료와 스토리지센터 구성 단계가 표시된 Cube 전체 화면](../assets/images/getting-started/hci-scvm-deploy/scvm-ready-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-scvm-deploy/scvm-ready-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1920px)" data-gallery="hci-scvm-dark-deploy" }

## 스토리지센터 구성 및 Glue 연결 { #configure-storage-center }

### 1. Cube에서 스토리지센터 초기 구성 { #bootstrap-storage-center }

1. [SCVM 배포](#scvm-deploy)를 마친 모든 Cube 호스트에서 SCVM이 실행 중인지 확인합니다. SCVM의 관리·PN·CN IP 주소와 연결이 [HCI IP 주소 작업표](getting-started-overview.md#network-plan)와 일치하는지 대조합니다.
2. 초기 구성을 진행할 Cube 호스트의 웹 콘솔에서 **ABLESTACK**을 엽니다. **ABLESTACK 설치 및 구성 단계**에서 **스토리지센터 구성**을 선택하고 확인 창에서 **구성**을 누릅니다. 이 작업은 클러스터당 한 번 실행합니다.
3. **스토리지센터 구성이 완료되었습니다.**가 표시되면 **닫기**를 누릅니다. 구성에 실패하면 작업 화면에 표시된 오류와 SCVM 연결 상태를 확인합니다.
4. Cube의 **관리 페이지 바로가기 → 스토리지센터**에서 Glue 대시보드를 엽니다. 설치 및 구성 단계에 표시된 **스토리지 클러스터 상세 구성**으로도 대시보드를 열 수 있습니다.

### 2. Glue에 처음 로그인하고 비밀번호 변경 { #first-glue-login }

1. Glue 대시보드에서 **사용자 이름**에 `ablestack`, **비밀번호**에 초기 비밀번호 `password`를 입력하고 로그인합니다.
2. 최초 로그인 시 비밀번호 변경 화면이 열립니다. **기존 비밀번호**에 초기 비밀번호를 입력하고 **새 비밀번호**와 **새 비밀번호 확인**에 사용할 비밀번호를 동일하게 입력합니다. **변경 비밀번호**를 누릅니다.
3. 로그인 화면으로 돌아오면 `ablestack`과 변경한 비밀번호로 다시 로그인합니다.

[![Glue 최초 로그인 시 표시되는 비밀번호 변경 화면](../assets/images/getting-started/hci-glue-config/glue-first-password.jpg){ loading=lazy }](../assets/images/getting-started/hci-glue-config/glue-first-password.jpg){ .glightbox data-type="image" data-width="min(80vw, 1338px)" data-gallery="hci-glue-wizard" }

## Glue에서 스토리지 클러스터와 풀 구성 { #verify-glue-storage }

### 3. 스토리지 추가 마법사에서 호스트 확인 { #glue-add-storage }

1. Glue의 초기 화면에서 **스토리지 추가**를 누릅니다. HCI 스토리지 클러스터에는 최소 3대의 스토리지 호스트가 필요합니다.
2. **호스트 추가**에서 구성 작업으로 등록된 SCVM 이름과 **PN IP**를 [클러스터 프로파일](#scvm-profile)과 대조합니다. 예를 들어 `scvm1`의 PN IP는 `198.51.100.21`입니다. 구성에 사용할 호스트가 모두 표시되고 **상태**가 `available`인지 확인한 뒤 **다음**을 누릅니다.
3. 목록에서 빠진 호스트가 있거나 상태가 `available`이 아니면 해당 SCVM의 배포 상태와 네트워크 연결을 확인한 뒤 마법사로 돌아옵니다.

[![스토리지 추가 마법사의 호스트 목록과 available 상태](../assets/images/getting-started/hci-glue-config/glue-hosts.jpg){ loading=lazy }](../assets/images/getting-started/hci-glue-config/glue-hosts.jpg){ .glightbox data-type="image" data-width="min(80vw, 1598px)" data-gallery="hci-glue-wizard" }

### 4. 스토리지 디바이스(OSD) 구성 { #glue-create-osds }

1. **OSD 생성** 단계의 **장치 Primary개**에서 **추가**를 누릅니다. 장치 선택 창에서 **타입**, **벤더**, **모델**, **크기** 중 하나 이상으로 필터를 적용합니다. SSD만 표시하려면 **타입**을 `ssd`로 설정합니다.
2. 필터 결과의 호스트, 디바이스 경로, 모델, 크기를 SCVM에 할당한 데이터 디스크 명세와 대조합니다. **각 호스트에서 한 개 이상**이 포함되어야 합니다. 호스트 3대에 디스크를 한 개씩 할당하면 총 3개가 표시됩니다. 스토리지 설계에 따라 호스트당 여러 개를 선택할 수 있습니다.
3. 필터에 일치하는 디바이스가 함께 추가되므로 계획에 없는 디스크가 보이면 필터를 좁힙니다. 대상 디바이스만 남으면 **추가**를 누릅니다. **장치 Primary개**에 표시된 장치 수와 원시 용량을 확인하고 **다음**을 누릅니다.

4. **서비스 생성**에서 표시된 서비스와 배치 정보를 확인하고 **다음**을 누릅니다.
5. **검토**의 **클러스터 리소스**에서 호스트, 전체 장치 수 및 원시 용량이 계획과 일치하는지 최종 확인합니다. **스토리지 추가**를 눌러 OSD 생성을 시작합니다.

[![SSD 필터를 적용한 디바이스 목록과 장치 수 및 원시 용량](../assets/images/getting-started/hci-glue-config/glue-device-pick.jpg){ loading=lazy }](../assets/images/getting-started/hci-glue-config/glue-device-pick.jpg){ .glightbox data-type="image" data-width="min(80vw, 1140px)" data-gallery="hci-glue-wizard" }

작업이 끝나면 **클러스터 → 스토리지 디바이스**에서 추가한 모든 OSD의 상태에 `up`과 `in`이 함께 표시되는지 확인합니다. `up`은 OSD가 실행 중임을, `in`은 클러스터의 데이터 배치에 포함됨을 뜻합니다. 호스트별로 등록된 디바이스 수가 계획과 같은지 확인한 뒤 풀을 생성합니다.

[![스토리지 디바이스 목록에 등록된 세 OSD의 in 및 up 상태](../assets/images/getting-started/hci-glue-config/glue-osds.jpg){ loading=lazy }](../assets/images/getting-started/hci-glue-config/glue-osds.jpg){ .glightbox data-type="image" data-width="min(80vw, 1276px)" data-gallery="hci-glue-wizard" }

### 5. 기본 스토리지 풀 `rbd` 생성 { #glue-create-rbd }

!!! important "스토리지 풀 이름은 rbd로 고정"
    풀의 **이름**에 소문자 `rbd`를 입력합니다. 다른 이름을 지정하면 이후 HCI 구성이 완료되지 않을 수 있습니다. 별도 항목인 **응용 프로그램**에서도 `rbd`를 선택합니다.

1. **클러스터 → 스토리지 풀**에서 **생성**을 누릅니다.
2. 다음 값을 입력하고 화면 하단의 생성 버튼을 누릅니다.

| 항목 | 설정 |
| --- | --- |
| 이름 | `rbd` |
| 형태 | **Replicated** |
| PG 오토스케일 | `on` |
| 복제 크기 | 스토리지 설계에 지정한 값을 사용합니다. 화면의 예시는 `2`입니다. 실제 복제 크기와 장애 도메인이 사이트의 가용성 설계와 일치하는지 확인합니다. |
| 응용 프로그램 | `rbd` (블록 장치) |
| CRUSH 규칙 | 기본 복제 규칙을 사용할 경우 `replicated_rule` |

[![이름 rbd와 Replicated 유형, PG 오토스케일, 복제 크기를 입력한 풀 생성 화면](../assets/images/getting-started/hci-glue-config/glue-create-pool.jpg){ loading=lazy }](../assets/images/getting-started/hci-glue-config/glue-create-pool.jpg){ .glightbox data-type="image" data-width="min(80vw, 857px)" data-gallery="hci-glue-wizard" }

풀 목록에서 `rbd`의 응용 프로그램이 **블록 장치**로 표시되는지 확인합니다. 배치 그룹(PG)이 초기화 또는 재배치 중이면 `active+clean` 상태가 될 때까지 기다립니다.

### 6. Cube에서 스토리지 구성 완료 확인 { #glue-storage-ready }

1. Cube의 **ABLESTACK** 화면으로 돌아가 **스토리지센터 구성**과 **스토리지 클러스터 상세 구성**이 모두 **완료**로 표시되는지 확인합니다.
2. **스토리지센터 클러스터 상태**가 **정상**이고 활성 디스크 수가 계획과 일치하는지 확인합니다. 상태 점검이 필요하면 Glue 대시보드에서 경고와 디바이스 상태를 확인하고 해결한 뒤 다음 단계로 진행합니다.
3. 새 클라우드센터를 배포하는 환경에서는 **클라우드센터 가상머신 배포**, 기존 클라우드센터를 선택한 환경에서는 **기존 Mold에 클러스터 등록**이 **다음 단계**인지 확인합니다. 아래 화면은 새 클라우드센터를 배포하는 경우입니다.

[![스토리지센터 클러스터 상태 정상과 클라우드센터 가상머신 배포 다음 단계가 표시된 Cube 전체 화면](../assets/images/getting-started/hci-glue-config/glue-cube-health-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-glue-config/glue-cube-health-light.png){ .glightbox data-type="image" data-width="min(80vw, 1920px)" data-gallery="hci-glue-cube-light" }
[![스토리지센터 클러스터 상태 정상과 클라우드센터 가상머신 배포 다음 단계가 표시된 Cube 전체 화면](../assets/images/getting-started/hci-glue-config/glue-cube-health-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-glue-config/glue-cube-health-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1920px)" data-gallery="hci-glue-cube-dark" }

스토리지 구성을 확인했으면 [Mold 설치와 Zone 구성](install-guide-mold.md)으로 이동합니다. 기존 Mold를 선택한 환경은 [기존 Mold에 HCI 클러스터 등록](install-guide-mold.md#hci-existing-mold)을 진행합니다.
