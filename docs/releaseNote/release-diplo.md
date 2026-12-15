---
release_version: "4.0 Diplo"
---

# ABLESTACK VM/HCI 4.0 Diplo 전체 기능 { .release-note .diplo-catalog }

4.0 Diplo는 기업이 보유한 서버와 스토리지에 가상머신을 배치하고 사내 프라이빗 클라우드를 운영할 수 있도록 호스트 관리, 가상화, 네트워크, 데이터 보호와 자동화 기능을 제공합니다. 기존 환경을 4.10 Europa로 옮기려면 먼저 어떤 기능과 외부 연동을 사용하고 있는지 확인한 뒤 [Europa의 주요 변경 사항](release-europa.md#changes)과 비교하세요.

이 목록은 **4.0 Diplo 배포 문서에 수록된 기능과 구성 예시**를 업무별로 정리한 것입니다. 각 기능의 링크는 당시의 상세 가이드로 연결됩니다. 설치 형태, 하드웨어, 사용 권한이나 별도 공급자에 따라 달라지는 항목은 해당 조건과 함께 설명합니다.

## 제품 구성과 설치 { #deployment }

기존 외장 스토리지를 유지할지, 서버 내장 디스크로 분산 저장소를 만들지에 따라 설치할 구성요소가 달라집니다. [제품 구성도](https://docs.ablecloud.io/4.0%20Diplo/architecture/product-and-component/)와 [시스템 기본 구조](https://docs.ablecloud.io/4.0%20Diplo/architecture/ablestack-basic-structure/)를 기준으로 [호스트 사양](https://docs.ablecloud.io/4.0%20Diplo/architecture/host-architecture/) 및 [네트워크 경로](https://docs.ablecloud.io/4.0%20Diplo/architecture/network-architecture/)를 검토합니다.

| 설치 형태 | 구성과 관리 범위 |
| --- | --- |
| ABLESTACK VM | 외장 스토리지를 활용합니다. [사전 준비](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-general-virtualization-overview/) 후 [Cube](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-general-virtualization-cube/), [Mold](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-general-virtualization-mold/), [Wall](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-general-virtualization-wall/)을 설치하고 [호스트 추가](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-general-virtualization-host-add/), [CLVM](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-general-virtualization-clvm-disk-management/), [GFS](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-general-virtualization-gfs-disk-management/)를 구성합니다. |
| ABLESTACK HCI | 내장 디스크를 통합합니다. [사전 준비](https://docs.ablecloud.io/4.0%20Diplo/getting-started/getting-started-overview/) 후 [Cube](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-cube/), [Glue](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-glue/), [Mold](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-mold/), [Wall](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-wall/)과 [Genie](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-genie/)를 구성하고 [호스트를 추가](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-add-host/)합니다. |
| HCI 파일시스템 구성 | [준비 조건](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-hci-filesystem-overview/)을 검토한 뒤 [Cube](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-hci-filesystem-cube/), [Glue](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-hci-filesystem-glue/), [Mold](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-hci-filesystem-mold/), [Wall](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-hci-filesystem-wall/)에서 파일시스템 기반 환경을 구성합니다. |
| 단독 구성 | [단일 호스트의 요건](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-standalone-overview/)에 따라 [Cube](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-standalone-cube/), [Mold](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-standalone-mold/), [Wall](https://docs.ablecloud.io/4.0%20Diplo/getting-started/install-guide-standalone-wall/)을 설치합니다. 별도 호스트로 업무를 넘기는 구성은 추가 자원이 필요합니다. |

설치를 마치면 [구성 확인](https://docs.ablecloud.io/4.0%20Diplo/getting-started/checklist/)에서 관리 연결과 배포 상태를 점검하고 [Mold 퀵 가이드](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/quick-guide-mold/)에 따라 첫 업무 환경을 준비합니다.

## Cube와 Cell { #host }

### 호스트 설치와 운영

[Cube](https://docs.ablecloud.io/4.0%20Diplo/architecture/book-of-cube/)는 호스트별 관리 화면을 제공합니다. 관리자는 먼저 서버 자체의 상태를 확인하고, 제품 구성에 맞춰 관리용 VM과 스토리지 연결을 조정합니다.

- **시스템** — [시스템 개요](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/cube/cube-admin-guide-outline/)에서 하드웨어 정보와 성능, 호스트 이름과 시간 설정을 확인하고 서버를 재시작하거나 종료합니다. [시스템 기록](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/cube/cube-admin-guide-record/)과 [진단 보고서](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/cube/cube-admin-guide-diagnostic-report/)는 장애 조사에 사용합니다.
- **디스크와 통신** — [저장소](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/cube/cube-admin-guide-repository/)에서 디스크, 파티션, 파일시스템과 논리 볼륨을 관리합니다. [네트워킹](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/cube/cube-admin-guide-networking/)에서 인터페이스, 본드, 브리지와 VLAN을 구성합니다.
- **접근과 서비스** — [호스트 계정](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/cube/cube-admin-guide-account/)과 세션, [시스템 서비스](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/cube/cube-admin-guide-service/), [SELinux](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/cube/cube-admin-guide-selinux/) 정책을 관리합니다. 관리 권한과 작업 범위를 확인한 뒤 [웹 터미널](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/cube/cube-admin-guide-terminal/)을 사용합니다.
- **소프트웨어** — [업데이트 상태](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/cube/cube-admin-guide-software-updates/)를 확인하고 기술지원 절차에 따라 [응용프로그램](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/cube/cube-admin-guide-application/)을 관리합니다. Diplo 가이드에서 [커널 충돌 덤프](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/cube/cube-admin-guide-kernel-dump/)는 미지원으로 안내합니다.
- **제품별 관리** — [HCI 관리](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/cube/cube-admin-guide-ablestack-hci/)에서 스토리지센터와 클라우드센터, 컨트롤러 VM, 유지보수와 종료 작업을 관리합니다. [VM 관리](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/cube/cube-admin-guide-ablestack-vm/)에서는 외장 스토리지 동기화, WWN, GFS와 클라우드센터 VM 상태를 확인합니다.

### 서버 가상화와 장치 연결

[Cell](https://docs.ablecloud.io/4.0%20Diplo/architecture/book-of-cell/)은 KVM 기반으로 게스트를 실행하고 가상 CPU, 메모리, 디스크와 NIC를 연결합니다. 호스트 관리자는 CPU 호환성, 사용할 저장소와 네트워크를 확인한 뒤 VM을 이동하거나 장애 시 대체 호스트에서 시작할 수 있습니다.

장치를 직접 사용해야 하는 업무는 [호스트 장치와 PCI 할당](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-hosts/)을 확인합니다. GPU를 사용하는 환경에서는 [컴퓨트 오퍼링](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-offerings-compute-offerings/)의 GPU 유형과 게스트 드라이버의 호환 조건도 함께 확인합니다.

## Mold의 인프라와 권한 관리 { #management }

[Mold](https://docs.ablecloud.io/4.0%20Diplo/architecture/book-of-mold/)는 여러 호스트의 자원을 한곳에서 관리합니다. 전산팀은 먼저 물리 자원을 등록하고 조직별 권한과 서비스 규격을 정한 뒤 업무 부서에 필요한 범위를 제공합니다.

### 인프라와 관리 서비스

- **장비와 위치** — [대시보드](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-dashboard/), [인프라 요약과 랙 시각화](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-summary/)에서 자원 현황과 장비 위치, 랙의 여유 공간을 파악합니다. [Zone](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-zones/), [Pod](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-pods/), [클러스터](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-clusters/)와 호스트를 구성하고 [CPU 소켓](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-cpu-sockets/)을 조회합니다.
- **호스트 운영** — 호스트를 추가·연결하거나 유지보수 모드로 전환합니다. 지원 장비에서는 원격 관리와 전원 제어, HA, 순차 유지보수를 구성합니다.
- **저장소 연결** — [기본 스토리지](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-primary-storage/)에서 VM 볼륨용 풀을 관리하고 [2차 스토리지](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-secondary-storage/)에서 템플릿·ISO 등 이미지의 보관 위치를 관리합니다. 버킷을 제공할 때는 [오브젝트 스토리지](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-object-storage/)를 등록합니다.
- **시스템 구성요소** — [시스템 VM](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-system-vms/), [가상 라우터](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-virtual-routers/), [내부 부하 분산기](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-internal-lb/)의 상태와 연결 정보를 점검합니다. [관리 서버](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-management-server/)에서는 실행 중인 작업과 피어, 무결성 및 종료 준비 상태를 확인합니다. [DB·Usage 서버](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-db-usage-server/)와 [알림](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-alerts/)에서 운영 상태를 점검합니다.

### 조직과 접근 권한

[도메인](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-domains/)과 [계정](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-accounts/)으로 조직과 소유 범위를 나누고 [역할](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-roles/)로 관리자가 수행할 작업을 지정합니다. 여러 사용자가 함께 운영하는 자원은 [프로젝트](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-projects/)에 배정합니다. 사내 인증 환경에 따라 [LDAP](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-configration-ldap/) 또는 [OAuth](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-configration-oauth/)를 구성할 수 있습니다. [학과별 도메인 분리 예시](https://docs.ablecloud.io/4.0%20Diplo/userGuide/using-domain/using-domain-guide/)는 조직마다 자원 관리 범위를 다르게 부여하는 방법을 보여 줍니다.

### 오퍼링과 운영 정책

| 대상 | 관리할 수 있는 항목 |
| --- | --- |
| 컴퓨트와 디스크 | 컴퓨트 오퍼링의 CPU·메모리·GPU 및 접근 범위, [디스크 오퍼링](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-offerings-disk-offerings/)의 용량·스토리지 조건 |
| 시스템과 망 | [시스템 오퍼링](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-offerings-system-offerings/), [네트워크 오퍼링](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-offerings-network-offerings/), [VPC 오퍼링](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-offerings-vpc-offerings/)을 통한 서비스와 제공자 선택 |
| 데이터 보호 | [백업 오퍼링](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-offerings-backup-offerings/)과 [백업 저장소](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-configration-backup-repository/)의 등록 및 연결 |
| 플랫폼 설정 | [글로벌 설정](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-configration-global-settings/), [하이퍼바이저 기능](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-configration-hypervisor-capability/), [게스트 OS](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-configration-guest-os/)와 [OS 매핑](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-configration-guest-os-hypervisor-mapping/) 관리 |

운영 중에는 [이벤트](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-events/) 조회·보관·내려받기와 [코멘트](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-tools-comments/)로 작업 이력을 남기고, [사용량](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-tools-usage/)을 조회합니다. 외부 업무 시스템으로 이벤트를 전달하려면 [Webhook](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-tools-webhooks/)을 등록하고 전달 결과를 확인합니다.

## 가상머신과 애플리케이션 { #compute }

### 생성, 변경과 회수

- **이미지 준비** — [템플릿](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-image-template/)과 [ISO](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-image-iso/)를 등록·관리하고, [SSH 키 쌍](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-compute-sshkeypairs/)과 [사용자 데이터](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-compute-userdata/)를 준비해 게스트의 접속과 초기 설정에 활용합니다.
- **VM 수명 주기** — [가상머신 관리](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-compute-vm/)에서 생성, 콘솔 접속, 실시간 모니터링, 시작·정지·재시작, 사양 변경, 복제, 재설치, ISO 연결·분리, 계정 변경, 관리 해제와 삭제를 수행합니다. VM 상태에 따라 사용할 수 있는 작업이 달라집니다.
- **그룹과 배치** — [가상머신 그룹](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-compute-vm-group/)으로 관련 VM을 구분하고 [Affinity 그룹](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-compute-affinity-group/)으로 호스트 배치 관계를 지정합니다. [오토스케일 VM 그룹](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-compute-autoscale/)에서는 프로필과 부하 분산, 확장·축소 정책을 관리합니다.
- **이동과 가져오기** — 호스트나 기본 스토리지 간에 VM을 이동합니다. [인스턴스 가져오기·내보내기](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-tools-import-export-instances/)에서는 지원되는 원본의 VM을 관리 대상으로 등록하거나 이전합니다. [데이터 볼륨 가져오기](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-tools-import-data-volumes/)에서는 기존 데이터를 대상 환경에 연결합니다.

### 데이터 볼륨과 보호

- **디스크 관리** — [볼륨](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-storage-volume/) 생성·업로드·내려받기, VM 연결·분리, 크기와 오퍼링 변경, 마이그레이션을 수행합니다. 암호화와 성능 설정은 저장소 및 오퍼링이 제공하는 범위를 따릅니다.
- **스냅샷** — [VM 스냅샷](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-compute-vm-snapshots/)으로 VM의 시점을 관리하고, [볼륨 스냅샷](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-storage-snapshot/)으로 개별 디스크를 보호합니다. 정기 스냅샷을 설정하고 필요할 때 복원합니다.
- **백업과 복원** — [백업 관리](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-storage-backup/)에서 오퍼링을 연결하고 즉시 백업이나 예약 백업을 실행합니다. 제공자에 따라 VM 전체를 복원하거나 백업에서 볼륨을 복원해 연결할 수 있습니다. [NAS 백업 구성](https://docs.ablecloud.io/4.0%20Diplo/userGuide/nas-backup/nas-backup-guide/)에서 저장소와 일정을 설정하는 예시를 확인할 수 있습니다.
- **재해복구** — HCI에서 [DR 클러스터](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-infrastructure-dr-cluster/)를 구성하고 동기화와 전환을 관리합니다. [재해복구 가이드](https://docs.ablecloud.io/4.0%20Diplo/administration/mold/dr-mngt-guide/)는 미러링 VM 생성·해제, 모의시험과 실제 복구 시나리오를 설명합니다.

### 업무망과 네트워크 서비스

| 분야 | 기능과 사용 범위 |
| --- | --- |
| 게스트 망 | [가상머신용 네트워크](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-network-guest-networks/)의 공유·격리 구성, 주소 범위와 접근 정책, [게스트 VLAN](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-network-guest-vlan/)과 [IPv4 서브넷](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-network-ipv4-subnets/) 확인 |
| 다계층 업무 | [VPC](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-network-vpc/), 서브넷, 사설 게이트웨이, 내부 부하 분산, VPN 연결과 라우터 관리 |
| 통신 정책 | [보안그룹](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-network-security-group/) 수신·송신 규칙과 [VNF 기기](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-network-vnf/)의 템플릿·NIC·배포 관리 |
| 경계와 라우팅 | [Public IP 주소](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-network-public-ip/), 방화벽, 포트 전달, 부하 분산과 [AS 번호](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-network-as-numbers/) 관리 |
| 원격 연결 | [사이트 간 VPN](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-network-sitetosite-vpn/), [VPN 사용자](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-network-vpn-users/), [VPN 고객 게이트웨이](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-network-vpn-customer-gateway/) 구성 |

실제로 선택할 수 있는 서비스는 Zone과 네트워크 오퍼링에 따라 달라집니다. 예를 들어 사내 업무망에서 필요한 통신만 허용할 때는 가상 NIC가 연결된 망과 해당 VM에 적용할 보안그룹을 함께 확인합니다.

## Glue와 데이터 서비스 { #storage }

### 분산 저장소 운영

[Glue](https://docs.ablecloud.io/4.0%20Diplo/architecture/book-of-glue/)는 HCI 호스트의 내장 디스크를 분산 저장소로 구성합니다. 관리자는 장애가 발생했을 때 물리 장치와 데이터의 배치 상태를 확인할 수 있도록 클러스터와 풀, 게이트웨이를 구분해 관리합니다.

- **클러스터** — [대시보드](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-dashboard/)에서 상태를 확인하고 [호스트](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-cluster-hosts/), [물리 디스크](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-cluster-physical-disks/), [OSD](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-cluster-osds/), [모니터](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-cluster-monitors/)와 [서비스](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-cluster-services/)를 관리합니다. [CRUSH 맵](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-cluster-crush-map/)에서 데이터 배치 구조를 확인합니다.
- **설정과 유지보수** — [클러스터 설정](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-cluster-configuration/), [매니저 모듈](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-cluster-manager-modules/), [Ceph 사용자](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-cluster-ceph-users/)와 [로그](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-cluster-logs/), [경고](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-cluster-alerts/)를 확인하고 지원되는 구성에서 [업그레이드](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-cluster-upgrade/)를 수행합니다.
- **풀과 블록 이미지** — [데이터 풀](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-pools/)의 용량과 성능을 확인합니다. [블록 이미지와 스냅샷](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-block-images/)의 생성·복사·복제·보호·롤백, 네임스페이스와 휴지통을 관리하고 [미러링](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-block-mirroring/)을 구성합니다. [압축·중복제거 볼륨](https://docs.ablecloud.io/4.0%20Diplo/userGuide/compress_dedup/compress_dedup_guide/)은 적용 가능한 저장소 조건을 먼저 확인합니다.

### 블록, 파일과 오브젝트 접근

| 이용 방식 | Diplo에서 제공하는 관리 기능 |
| --- | --- |
| 블록 | [iSCSI](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-block-iscsi/) 구성과 [iSCSI 게이트웨이](https://docs.ablecloud.io/4.0%20Diplo/userGuide/glue/iscsi-manage-feature/), [NVMe-oF](https://docs.ablecloud.io/4.0%20Diplo/userGuide/glue/nvmeof-manage-feature/)의 서비스 및 대상 관리 |
| 파일 | [파일시스템](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-file-systems/), [Glue FS](https://docs.ablecloud.io/4.0%20Diplo/userGuide/glue/fs-manage-feature/), [NFS](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-nfs/), [NFS 내보내기](https://docs.ablecloud.io/4.0%20Diplo/userGuide/glue/nfs-manage-feature/), [Samba 공유](https://docs.ablecloud.io/4.0%20Diplo/userGuide/glue/samba-manage-feature/) 구성 |
| 오브젝트 | [오브젝트 게이트웨이](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-og-overview/)의 [게이트웨이](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-og-gateways/), [사용자](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-og-users/), [버킷](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-og-buckets/), [다중 사이트](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/glue/glue-admin-guide-og-multi-site/) 관리와 [서비스 구성](https://docs.ablecloud.io/4.0%20Diplo/userGuide/glue/rgw-manage-feature/) |
| 접속 경로 | [게이트웨이 VM](https://docs.ablecloud.io/4.0%20Diplo/userGuide/glue/gwvm-manage-feature/)과 [Ingress](https://docs.ablecloud.io/4.0%20Diplo/userGuide/glue/ingress-manage-feature/) 서비스 관리 |

Mold에서는 업무 부서가 사용할 [버킷](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-storage-bucket/)을 생성·변경·삭제하고 브라우저로 객체를 올리거나 내려받습니다. [공유 파일 시스템](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-storage-shared-file-system/)에서는 서비스·디스크 오퍼링과 네트워크를 선택해 공유 경로를 준비하고, 접근 정보 확인과 서비스 시작·중지·재시작, 주소 및 사양 변경을 관리합니다. 제공되는 프로토콜과 작업 범위는 설치한 저장소 서비스와 설정에 따라 달라집니다.

## Kubernetes, 관측과 자동화 { #operations }

### Koral과 Kubernetes

[Koral](https://docs.ablecloud.io/4.0%20Diplo/architecture/book-of-koral/)은 Mold에서 [Kubernetes 클러스터](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-compute-kubernetes/)를 생성하고 노드 수 조정, 업그레이드, 접속 정보, 방화벽과 포트 포워딩, 부하 분산을 관리합니다. [Kubernetes ISO](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-image-kubernetes-iso/)와 노드 템플릿, 오퍼링과 네트워크를 준비한 뒤 워커에서 애플리케이션을 실행합니다.

실습 순서에 따라 [구성 개요](https://docs.ablecloud.io/4.0%20Diplo/userGuide/kubernetes/kubernetes-cluster-prepare/), [네트워크 생성](https://docs.ablecloud.io/4.0%20Diplo/userGuide/kubernetes/kubernetes-cluster-network-create/), [ISO 등록](https://docs.ablecloud.io/4.0%20Diplo/userGuide/kubernetes/kubernetes-cluster-iso-add/), [클러스터 생성](https://docs.ablecloud.io/4.0%20Diplo/userGuide/kubernetes/kubernetes-cluster-create/), [클러스터 설정](https://docs.ablecloud.io/4.0%20Diplo/userGuide/kubernetes/kubernetes-cluster-setting/), [공유 볼륨 연결](https://docs.ablecloud.io/4.0%20Diplo/userGuide/kubernetes/kubernetes-cluster-shared-volume-create/), [서비스 배포](https://docs.ablecloud.io/4.0%20Diplo/userGuide/kubernetes/kubernetes-cluster-service-add/)를 확인할 수 있습니다.

### Wall과 인프라 점검

[Wall](https://docs.ablecloud.io/4.0%20Diplo/architecture/book-of-wall/)은 호스트·VM·스토리지의 시계열 지표를 수집하고, 대시보드와 경고를 통해 자원 상태를 확인할 수 있도록 합니다.

- **모니터링** — [사용자 화면](https://docs.ablecloud.io/4.0%20Diplo/administration/wall/userinterface-guide/)에서 [대시보드 검색](https://docs.ablecloud.io/4.0%20Diplo/administration/wall/dashboard-search/), [생성](https://docs.ablecloud.io/4.0%20Diplo/administration/wall/create/), [대시보드 관리](https://docs.ablecloud.io/4.0%20Diplo/administration/wall/dashboard/), [지표 탐색](https://docs.ablecloud.io/4.0%20Diplo/administration/wall/explore/), [경고](https://docs.ablecloud.io/4.0%20Diplo/administration/wall/alerting/)와 [사용자·팀 환경 설정](https://docs.ablecloud.io/4.0%20Diplo/administration/wall/preferences/)을 이용합니다. 네트워크 관측에는 [Netdive](https://docs.ablecloud.io/4.0%20Diplo/administration/wall/netdive-guide/)의 토폴로지와 프로토콜 분석 기능을 참고할 수 있습니다.
- **정기 점검** — [시스템 점검](https://docs.ablecloud.io/4.0%20Diplo/administration/system-check/)으로 구성요소별 상태를 대조하고 설치 형태에 따라 [HCI 재기동](https://docs.ablecloud.io/4.0%20Diplo/administration/system-restart-hci/) 또는 [VM 재기동](https://docs.ablecloud.io/4.0%20Diplo/administration/system-restart-vm/) 절차를 적용합니다. 관리 주소가 바뀔 때는 [VM 환경 IP 변경](https://docs.ablecloud.io/4.0%20Diplo/userGuide/change-ip/ablestack-vm-change-ip-guide/)에서 영향 범위를 확인합니다.

### Genie와 작업 자동화

전산팀은 [Genie](https://docs.ablecloud.io/4.0%20Diplo/architecture/book-of-genie/)에서 업무별로 반복하는 작업을 플레이북과 템플릿으로 관리합니다. 운영망과 시험망의 대상과 권한을 구분하면 동일한 설정을 승인된 서버에 반복 적용할 수 있습니다.

- **Mold 연계** — [컨트롤러 템플릿](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-automation-controller-templates/), [오토메이션 컨트롤러](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-automation-controller/)와 [배포된 패키지](https://docs.ablecloud.io/4.0%20Diplo/admin-guide/mold/mold-admin-guide-automation-deployed-packages/)를 관리합니다.
- **실행과 이력** — [Genie 사용자 화면](https://docs.ablecloud.io/4.0%20Diplo/administration/genie/userinterface-guide/), [빠른 시작](https://docs.ablecloud.io/4.0%20Diplo/administration/genie/quick-start/), [실행 현황](https://docs.ablecloud.io/4.0%20Diplo/administration/genie/views/)에서 작업을 실행하고 결과를 확인합니다.
- **자원과 권한** — [템플릿·인증 정보·프로젝트·인벤토리](https://docs.ablecloud.io/4.0%20Diplo/administration/genie/resources/), [조직·사용자·팀](https://docs.ablecloud.io/4.0%20Diplo/administration/genie/access/), [알림·실행 환경 관리](https://docs.ablecloud.io/4.0%20Diplo/administration/genie/management/)와 [설정](https://docs.ablecloud.io/4.0%20Diplo/administration/genie/configuration/)을 이용합니다.

## 운영체제와 업무 구성 예시 { #examples }

다음 항목은 Diplo의 기능을 업무에 적용하는 방법을 설명합니다. 게스트 운영체제와 업무용 소프트웨어는 도입 환경에 맞는 이미지와 라이선스를 별도로 준비합니다.

### 게스트 운영체제별 VM 구성

- **CentOS** — [ISO와 템플릿 준비](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/centos-guide-prepare-vm/), [VM 생성](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/centos-guide-add-and-use-vm/), [비밀번호와 SSH 키](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/centos-guide-ssh-key-use/), [사용자 데이터](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/centos-guide-userdata/), [볼륨](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/centos-guide-storage/), [NIC](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/centos-guide-nics/)
- **Ubuntu** — [ISO와 템플릿 준비](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/ubuntu-guide-prepare-vm/), [VM 생성](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/ubuntu-guide-add-and-use-vm/), [비밀번호와 SSH 키](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/ubuntu-guide-ssh-key-use/), [사용자 데이터](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/ubuntu-guide-userdata/), [볼륨](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/ubuntu-guide-storage/), [NIC](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/ubuntu-guide-nics/)
- **Windows** — [ISO와 템플릿 준비](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/windows-guide-prepare-vm/), [VM 생성](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/windows-guide-add-and-use-vm/), [초기 설정 자동화](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/windows-guide-password-userdata/), [볼륨](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/windows-guide-storage/), [NIC](https://docs.ablecloud.io/4.0%20Diplo/userGuide/vms/windows-guide-nics/)

### 다계층 애플리케이션과 데이터베이스

- **Windows 기반 3계층 서비스** — [설계](https://docs.ablecloud.io/4.0%20Diplo/userGuide/3tiers/windows/windows-guide-architecture/), [네트워크](https://docs.ablecloud.io/4.0%20Diplo/userGuide/3tiers/windows/windows-guide-network/), [데이터베이스](https://docs.ablecloud.io/4.0%20Diplo/userGuide/3tiers/windows/windows-guide-db/), [애플리케이션 서버](https://docs.ablecloud.io/4.0%20Diplo/userGuide/3tiers/windows/windows-guide-was/), [웹 서버](https://docs.ablecloud.io/4.0%20Diplo/userGuide/3tiers/windows/windows-guide-web/)
- **Linux 기반 3계층 서비스** — [설계](https://docs.ablecloud.io/4.0%20Diplo/userGuide/3tiers/linux/3tiers-linux-guide-prepare/), [네트워크](https://docs.ablecloud.io/4.0%20Diplo/userGuide/3tiers/linux/3tiers-linux-guide-network/), [관리 VM](https://docs.ablecloud.io/4.0%20Diplo/userGuide/3tiers/linux/3tiers-linux-guide-add-manage-vm/), [데이터베이스](https://docs.ablecloud.io/4.0%20Diplo/userGuide/3tiers/linux/3tiers-linux-guide-db/), [애플리케이션 서버](https://docs.ablecloud.io/4.0%20Diplo/userGuide/3tiers/linux/3tiers-linux-guide-was/), [웹 서버](https://docs.ablecloud.io/4.0%20Diplo/userGuide/3tiers/linux/3tiers-linux-guide-web/)
- **Oracle RAC** — [설계](https://docs.ablecloud.io/4.0%20Diplo/userGuide/oraclerac/oracle-rac-prepare/), [가상 환경](https://docs.ablecloud.io/4.0%20Diplo/userGuide/oraclerac/oracle-rac-infra-setup/), [ASM과 Grid Infrastructure](https://docs.ablecloud.io/4.0%20Diplo/userGuide/oraclerac/oracle-rac-asm-gi-setup/), [데이터베이스 구성](https://docs.ablecloud.io/4.0%20Diplo/userGuide/oraclerac/oracle-rac-db-setup/)
- **Mold Fence Agent를 활용한 고가용성** — [구성 개요](https://docs.ablecloud.io/4.0%20Diplo/userGuide/mold_fence/mold-fence-prepare/), [시험 환경](https://docs.ablecloud.io/4.0%20Diplo/userGuide/mold_fence/mold-fence-configuration-environment/), [Pacemaker 클러스터](https://docs.ablecloud.io/4.0%20Diplo/userGuide/mold_fence/mold-fence-configuration-pacemaker-cluster/), [MySQL 공유 볼륨](https://docs.ablecloud.io/4.0%20Diplo/userGuide/mold_fence/mold-fence-configuration-shared-volume/), [Fence Agent와 STONITH](https://docs.ablecloud.io/4.0%20Diplo/userGuide/mold_fence/mold-fence-configuration-mold-fence/), [MySQL 이중화](https://docs.ablecloud.io/4.0%20Diplo/userGuide/mold_fence/mold-fence-configuration-pcs-ha-resource/), [이동과 동작 시험](https://docs.ablecloud.io/4.0%20Diplo/userGuide/mold_fence/mold-fence-test/)

## 이전 버전의 문서와 적용 범위 { #reference }

Diplo에 수록된 별도 제품 연동이나 예전 릴리즈의 기능을 Europa에 적용하려면 먼저 해당 제품과 구성의 지원 범위를 확인해야 합니다. 당시 구성이 필요한 경우 [Diplo 문서 첫 화면](https://docs.ablecloud.io/4.0%20Diplo/)에서 [데이터센터의 과제](https://docs.ablecloud.io/4.0%20Diplo/architecture/architecture-overview/), [ABLESTACK의 설계 배경](https://docs.ablecloud.io/4.0%20Diplo/architecture/birth-of-ablestack/), [별도 스토리지 연동 아키텍처](https://docs.ablecloud.io/4.0%20Diplo/architecture/book-of-powerflex/), [문제 해결 사례](https://docs.ablecloud.io/4.0%20Diplo/troubleshooting/troubleshooting/)를 참고할 수 있습니다. 이전 변경 이력은 [Cerato](https://docs.ablecloud.io/4.0%20Diplo/releaseNote/release-cerato/)와 [Bronto](https://docs.ablecloud.io/4.0%20Diplo/releaseNote/release-note/) 릴리즈 노트에 정리돼 있습니다.

기존 구성에 해당하는 항목을 확인했다면 [4.10 Europa의 전환 전 확인 사항](release-europa.md#upgrade-checks)에서 업무별 검증 기준을 정하세요.
