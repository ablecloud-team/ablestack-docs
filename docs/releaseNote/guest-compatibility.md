# 4.10 Europa 게스트 운영체제 호환성 { .release-note .guest-compatibility }

새 업무 서버를 배포할 때는 **운영체제의 정확한 버전과 Mold의 OS 유형**을 먼저 맞춥니다. 그런 다음 업무에 필요한 IP 상세 조회, 프로세스 관리, 복구 기능을 각각 확인합니다. 예를 들어 부팅과 로그인이 가능한 VM에서도 게스트 도구의 종류와 버전에 따라 프로세스 메뉴의 작업 범위가 다릅니다.

[주요 변경 사항](release-europa.md#changes) · [골든 이미지 제작과 배포](../practice/02-4.md#catalog) · [Mold 템플릿 등록](../admin-guide/mold/mold-admin-guide-image-template.md)

## 보장 범위와 판정 기준 { #scope }

ABLESTACK VM/HCI 4.10 Europa의 KVM 환경에서 **18개 제품군의 골든 이미지 41개**를 게스트 호환 대상으로 안내합니다. 각 행에 연결된 제작 가이드와 같은 리비전, 가상 장치, 초기화 방식으로 배포했을 때 **비공개 템플릿 등록, VM 기동, 최초 로그인**까지가 기본 보장 범위입니다. 직접 만든 이미지, 다른 커널이나 드라이버로 변경한 이미지, 표에 없는 에디션은 [인수 시험](../practice/02-4.md#acceptance)을 거쳐 적용 범위를 정합니다.

!!! note "검증 기준"
    제작 가이드에서 확인한 최초 로그인 기록과 2027년 1월 2일에 시작한 Europa 재시험 결과를 함께 사용했습니다. 재시험에서는 보관본의 SHA-256과 OS 매핑을 대조하고 시험 VM별로 Mold API 응답과 호스트의 실제 장치 구성을 확인했습니다. 기능별 표에서 **미확인**으로 표시한 항목은 업무에 적용하기 전에 대상 환경에서 시험합니다.

이번 재시험에서 **41개 모두 등록과 기동**에 성공했고 Linux 24종은 VM별 키로 SSH 로그인까지 다시 확인했습니다. Mold가 IP 주소를 반환한 이미지는 30개, 경로는 25개, DNS는 28개였습니다. Linux 24종에서 프로세스 목록을 조회했고 그중 23종에서 일반 종료, 강제 종료, 서비스 재시작을 모두 확인했습니다.

아래 구분은 **표에 명시한 작업 단위**로 읽습니다. 한 행에서 주소를 확인했더라도 같은 행의 DNS나 서비스 재시작까지 보장되지는 않습니다.

| 판정 | 의미 |
| --- | --- |
| 지원 | 표의 구성에서 해당 작업을 실행하고 결과를 확인했습니다. |
| 조건부 | 구현이 있고 지정한 도구, 권한, 장치 또는 정책을 갖춰야 합니다. 실제 성공을 확인하지 못한 조건은 함께 표시합니다. |
| 미지원 | 제품 구현이나 해당 이미지에서 명시적으로 제외한 작업입니다. |
| 미확인 | 미시험, 수집 실패 또는 불충분한 결과로 성공을 확인하지 못했습니다. |
| 해당 없음 | 이 OS나 구성에서 적용할 항목이 없습니다. |

## 게스트 선택과 가상 하드웨어 { #guests }

**이미지 → 템플릿**에서 이미지 파일의 배포판 버전과 Mold의 OS 유형을 대조합니다. 등록한 다음 **컴퓨트 → 가상머신 → 가상머신 추가**에서 부팅 유형과 부팅 모드를 지정합니다. 운영체제 이름을 선택하면 해당 버전의 제작·배포 가이드가 열립니다.

- **UEFI Secure**는 Secure Boot를 켠 구성이고 **UEFI Legacy**는 UEFI에서 Secure Boot를 끈 구성입니다. **BIOS**는 레거시 펌웨어를 사용합니다.
- 장치 표기는 **머신 유형 / 루트 디스크 / NIC** 순서입니다. SCSI는 VirtIO SCSI, LSI는 LSI SCSI, V는 VirtIO, T는 전환형 VirtIO, M은 비전환형 VirtIO NIC를 나타냅니다. E1000은 에뮬레이션 NIC입니다. 설치용 CD/DVD 버스와 루트 디스크 버스는 따로 확인합니다.
- 로그인 열에는 제작 검증 때 확인한 접속 경로를 표시합니다. 콘솔만 적은 경우 SSH 지원을 제외한다는 뜻은 아닙니다.

### Linux { #linux }

| 골든 이미지 | Mold OS 유형 | 펌웨어 | 가상 장치 | 로그인 |
| --- | --- | --- | --- | --- |
| [AlmaLinux 10.3](../practice/golden/almalinux-10-3.md) | AlmaLinux 10 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [AlmaLinux 8.10](../practice/golden/almalinux-8-10.md) | AlmaLinux 8 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [AlmaLinux 9.9](../practice/golden/almalinux-9-9.md) | AlmaLinux 9 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [CentOS Stream 10](../practice/golden/centos-stream-10.md) | CentOS Stream 10 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [CentOS Stream 9](../practice/golden/centos-stream-9.md) | CentOS Stream 9 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [Debian 12](../practice/golden/debian-12.md) | Debian GNU/Linux 12 (64-bit) | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [Debian 13](../practice/golden/debian-13.md) | Debian GNU/Linux 13 (64-bit) | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [Fedora 44](../practice/golden/fedora-44.md) | Fedora Linux 44 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [Fedora 45](../practice/golden/fedora-45.md) | Fedora Linux 45 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [Oracle Linux 10.3](../practice/golden/oracle-linux-10-3.md) | Oracle Linux 10 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [Oracle Linux 8.10](../practice/golden/oracle-linux-8-10.md) | Oracle Linux 8 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [Oracle Linux 9.9](../practice/golden/oracle-linux-9-9.md) | Oracle Linux 9 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [RHEL 10.3](../practice/golden/rhel-10-3.md) | Red Hat Enterprise Linux 10.0 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [RHEL 8.10](../practice/golden/rhel-8-10.md) | Red Hat Enterprise Linux 8.0 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [RHEL 9.9](../practice/golden/rhel-9-9.md) | Red Hat Enterprise Linux 9.0 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [Rocky Linux 10.3](../practice/golden/rocky-linux-10-3.md) | Rocky Linux 10 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [Rocky Linux 8.10](../practice/golden/rocky-linux-8-10.md) | Rocky Linux 8 | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [Rocky Linux 9.9](../practice/golden/rocky-linux-9-9.md) | Rocky Linux 9 | UEFI Secure | Q35 / SCSI / V | 콘솔 + SSH |
| [SLES 15 SP7](../practice/golden/sles-15-sp7.md) | SUSE Linux Enterprise Server 15 (64-bit) | UEFI Secure | Q35 / SCSI / V | 콘솔 |
| [SLES 16.0](../practice/golden/sles-16-0.md) | SUSE Linux Enterprise Server 16 (64-bit) | UEFI Secure | Q35 / SCSI / V | 콘솔 |
| [SLES 16.1](../practice/golden/sles-16-1.md) | SUSE Linux Enterprise Server 16 (64-bit) | UEFI Secure | Q35 / SCSI / V | 콘솔 |
| [Ubuntu Server 22.04 LTS](../practice/golden/ubuntu-server-22-04-lts.md) | Ubuntu 22.04 LTS | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [Ubuntu Server 24.04 LTS](../practice/golden/ubuntu-server-24-04-lts.md) | Ubuntu 24.04 LTS | UEFI Secure | Q35 / SCSI / V | SSH 키 |
| [Ubuntu Server 26.04 LTS](../practice/golden/ubuntu-server-26-04-lts.md) | Ubuntu 26.04 LTS | UEFI Secure | Q35 / SCSI / V | SSH 키 |

### Windows { #windows }

Windows 11은 Enterprise 평가판, Server는 Standard 평가판의 데스크톱 환경입니다.

| 골든 이미지 | Mold OS 유형 | 펌웨어 | 가상 장치 | 로그인 |
| --- | --- | --- | --- | --- |
| [Windows 11 26H2](../practice/golden/windows-11-26h2-enterprise-evaluation.md) | Windows 11 (64-bit) | UEFI Secure + TPM | Q35 / SCSI / V | 콘솔 |
| [Windows Server 2019](../practice/golden/windows-server-2019-standard-evaluation-desktop.md) | Windows Server 2019 (64-bit) | UEFI Secure | Q35 / SCSI / V | 콘솔 |
| [Windows Server 2022](../practice/golden/windows-server-2022-standard-evaluation-desktop.md) | Windows Server 2022 (64-bit) | UEFI Secure | Q35 / SCSI / V | 콘솔 |
| [Windows Server 2025](../practice/golden/windows-server-2025-standard-evaluation-desktop.md) | Windows Server 2025 | UEFI Secure | Q35 / SCSI / V | 콘솔 |

### BSD { #bsd }

NetBSD 11.1은 제작용 원본과 완성된 이미지의 부팅 설정을 구분합니다. 배포한 골든 이미지는 BIOS로 검증했습니다.

| 골든 이미지 | Mold OS 유형 | 펌웨어 | 가상 장치 | 로그인 |
| --- | --- | --- | --- | --- |
| [FreeBSD 14.5](../practice/golden/freebsd-14-5.md) | FreeBSD 14 (64-bit) | UEFI Legacy | Q35 / SCSI / V | 콘솔 |
| [FreeBSD 15.2](../practice/golden/freebsd-15-2.md) | FreeBSD 15 (64-bit) | UEFI Legacy | Q35 / SCSI / V | 콘솔 |
| [NetBSD 10.2](../practice/golden/netbsd-10-2.md) | NetBSD 10.2 (64-bit) | BIOS | i440FX / SCSI / V | 콘솔 |
| [NetBSD 11.1](../practice/golden/netbsd-11-1.md) | NetBSD 11.1 (64-bit) | BIOS | i440FX / SCSI / V | 콘솔 |
| [OpenBSD 7.9](../practice/golden/openbsd-7-9.md) | OpenBSD 7.9 (64-bit) | UEFI Legacy | Q35 / SCSI / V | 콘솔 |
| [OpenBSD 8.0](../practice/golden/openbsd-8-0.md) | OpenBSD 8.0 (64-bit) | UEFI Legacy | Q35 / SCSI / V | 콘솔 |

### OmniOS·Solaris·OpenServer·UnixWare { #unix }

| 골든 이미지 | Mold OS 유형 | 펌웨어 | 가상 장치 | 로그인 |
| --- | --- | --- | --- | --- |
| [OmniOS r151054r](../practice/golden/omnios-r151054r.md) | OmniOS r151054r (64-bit) | UEFI Legacy | Q35 / SCSI / T | 콘솔 |
| [OmniOS r151058](../practice/golden/omnios-r151058.md) | OmniOS r151058 (64-bit) | UEFI Legacy | Q35 / SCSI / T | 콘솔 |
| [OmniOS r151060](../practice/golden/omnios-r151060.md) | OmniOS r151060 (64-bit) | UEFI Legacy | Q35 / SCSI / T | 콘솔 |
| [Solaris 10 1/13](../practice/golden/solaris-10-1-13.md) | Solaris 10 1/13 (64-bit) | BIOS | i440FX / SATA / E1000 | 콘솔 |
| [Solaris 11.4.90 CBE](../practice/golden/solaris-11-4-90-cbe.md) | Solaris 11.4.90 CBE (64-bit) | UEFI Legacy | Q35 / SCSI / M | 콘솔 |
| [OpenServer 6](../practice/golden/openserver-6.md) | OpenServer 6 (32-bit) | BIOS | i440FX / LSI / T | 콘솔 |
| [UnixWare 7](../practice/golden/unixware-7.md) | UnixWare 7 (32-bit) | BIOS | i440FX / LSI / T | 콘솔 |

## 초기 설정과 운영체제별 제약 { #initialization }

VM을 여러 대 만들 때는 VM별 키와 암호를 사용하고 복제한 시스템의 식별자가 서로 다른지 확인합니다. Mold의 **SSH 키 주입 지원**은 공개 키를 전달하는 설정입니다. 게스트에서 그 키를 계정에 적용하려면 초기화 도구가 있어야 합니다. **비밀번호 관리 사용**은 별도 기능입니다. 콘솔 암호를 정했다고 Mold에서 암호 재설정까지 가능한 것은 아닙니다.

| 이미지 | 키와 사용자 데이터 | 배포 전에 확인할 조건 |
| --- | --- | --- |
| Linux | cloud-init, SSH 공개 키, VM별 콘솔 암호 | DHCP와 메타데이터를 사용하거나 ConfigDrive와 해당 배포판의 주소 설정을 준비합니다. KVM 가상 PTP를 쓰는 이미지는 chrony에서 선택된 시간원을 확인합니다. |
| Windows | Cloudbase-Init과 SSH 키, 최초 콘솔 설정 | Server는 Administrator, Windows 11은 첫 부팅 때 만든 로컬 계정을 사용합니다. SSH 계정은 콘솔 계정과 구분합니다. |
| FreeBSD | cloud-init, SSH 키와 콘솔 암호 | DHCP 응답이 없는 L2에서는 ConfigDrive를 연결하고 초기화와 파일시스템 확장이 끝날 때까지 기다립니다. |
| NetBSD·OpenBSD | 전용 초기화 도구, SSH 키와 bcrypt 해시 | ConfigDrive의 사용자 데이터 형식을 확인합니다. SHA-512 암호 해시를 bcrypt 대신 입력하면 초기 계정 설정이 실패할 수 있습니다. |
| OmniOS | SSH 키와 VM별 암호 해시 | 전용 NIC와 COM2 채널을 확인합니다. 컨트롤러 변경 후에는 OS의 부팅 장치 경로를 확인합니다. |
| Solaris | SSH 키와 버전별 초기화 스크립트 | 10과 11의 디스크·NIC 구성이 다릅니다. 다른 버전의 초기화 스크립트를 재사용하지 않습니다. |
| OpenServer·UnixWare | ConfigDrive, SSH 공개 키, 별도 초기 접속 정보 | 전용 32비트 장치 구성을 사용합니다. 전달된 사용자 데이터는 파일로 저장되며 임의 명령을 자동 실행하지 않습니다. |

### 장치 선택이 중요한 경우 { #device-notes }

- **Windows 11**은 UEFI Secure와 vTPM 2.0을 함께 설정합니다. TPM 상태를 사용하는 VM은 이동할 때도 상태와 식별자가 유지돼야 합니다. Windows Server 평가판의 검증 결과를 다른 에디션에 적용하기 전에 사용권과 게스트 드라이버를 확인합니다.
- **SLES 16.0과 16.1**은 Mold에서 같은 OS 유형을 선택합니다. 파일 버전과 SHA-256으로 두 이미지를 구분합니다. Q35에 설치 ISO를 연결할 때는 SATA 광학 장치 지원을 확인합니다.
- **Solaris 10**에서 `HAT: ptp not 0`이 반복되면 [CPU 모델 확인 절차](../practice/golden/solaris-10-1-13.md#deploy)를 따릅니다. 검증에 사용한 1 vCPU, 메모리 8 GiB, `custom`과 `Westmere` 조합은 검증한 VM에만 적용한 값입니다. 호스트 전체의 CPU 정책을 바꾸기 전에 해당 VM에서 시험합니다.
- **OpenServer 6과 UnixWare 7**은 x86_64 호스트에서 실행하는 32비트 게스트입니다. BIOS, i440FX, LSI SCSI와 AHCI 광학 장치를 확인합니다. 루트 장치가 다르면 Mold가 실행 중으로 표시해도 게스트에서 루트 마운트가 실패할 수 있습니다.
- **평가 및 개발용 사본**을 운영 서버에 그대로 배포하지 않습니다. Windows 평가판, RHEL·SLES 구독, Solaris와 레거시 UNIX의 사용 목적·수량·만료 조건은 이미지별 사용권을 먼저 확인합니다.

일반 디스크 버스나 NIC를 임의로 교체하면 게스트에서 부팅 디스크나 네트워크를 찾지 못할 수 있습니다. 다른 펌웨어, IDE 루트, VirtIO 블록 디스크 또는 다른 가상 NIC가 필요하면 별도 복제본으로 부팅과 로그인부터 다시 시험합니다.

## IP 상세 정보 { #network }

**컴퓨트 → 가상머신 → 대상 VM → IP 구성**에서 마지막 수집 시각을 먼저 확인합니다. NIC 탭은 Mold에 연결한 장치와 할당값을 보여 줍니다. 게스트에서 실제로 설정한 주소를 확인하려면 IP 구성에서 MAC 주소가 일치하는 인터페이스를 찾고, 주소와 기본 경로, DNS를 따로 확인합니다.

관리자는 **설정 → 글로벌 설정**에서 다음 키를 검색합니다. 자동 수집이 꺼졌거나 호스트가 수집 범위 밖이면 이 표의 OS를 사용해도 최신 정보가 표시되지 않을 수 있습니다.

| 설정 | 적용 조건 |
| --- | --- |
| `vm.guest.network.details.enabled` | 실행 중인 KVM 사용자 VM에서 게스트 네트워크 정보를 수집합니다. 기본값은 `false`입니다. |
| `vm.guest.network.details.host.ids`와 `vm.guest.network.details.zone.ids` | 호스트 및 Zone 범위입니다. 비어 있으면 해당 범위를 제한하지 않습니다. 입력할 때는 DB의 숫자 ID를 쉼표로 구분합니다. |
| `vm.guest.network.details.exec.fallback.enabled` | 기본값은 `false`입니다. 허용된 게스트 명령으로 경로와 DNS 등 보조 정보를 얻을 때 사용합니다. 게스트 에이전트가 응답하고 필요한 RPC와 실행 파일을 사용할 수 있어야 합니다. |

검증 시 두 기능을 켜고 수집 범위를 제한하지 않았습니다. **주소 확인**은 루프백과 링크 로컬을 제외한 주소가 실제로 반환된 경우입니다. 경로와 DNS도 데이터가 반환된 경우에만 확인으로 표시합니다. **수집기 미지원**은 현재 게스트 수집기가 해당 항목에 대해 `UNSUPPORTED`를 반환한 상태입니다. DHCP를 사용하지 않는 격리 L2에서는 주소 설정 전 빈 결과가 정상일 수 있습니다.

| 운영체제 | 주소 | 경로 | DNS |
| --- | --- | --- | --- |
| AlmaLinux 10.3 · AlmaLinux 9.9 · CentOS Stream 10 · CentOS Stream 9 | 지원 | 지원 | 지원 |
| Debian 12 · Debian 13 · Fedora 44 · Fedora 45 | 지원 | 지원 | 지원 |
| Oracle Linux 10.3 · Oracle Linux 9.9 · RHEL 10.3 · RHEL 9.9 | 지원 | 지원 | 지원 |
| Rocky Linux 10.3 · Rocky Linux 9.9 · SLES 15 SP7 · SLES 16.0 | 지원 | 지원 | 지원 |
| SLES 16.1 · Ubuntu Server 22.04 LTS · Ubuntu Server 24.04 LTS · Ubuntu Server 26.04 LTS | 지원 | 지원 | 지원 |
| AlmaLinux 8.10 · Oracle Linux 8.10 · RHEL 8.10 · Rocky Linux 8.10 | 지원 | 미확인 | 지원 |
| Windows 11 26H2 · Windows Server 2019 · Windows Server 2022 · Windows Server 2025 | 지원 | 지원 | 지원 |
| FreeBSD 14.5 | 지원 | 수집기 미지원 | 수집기 미지원 |
| FreeBSD 15.2 | 지원 | 지원 | 수집기 미지원 |
| NetBSD 10.2 · NetBSD 11.1 · OpenBSD 7.9 · OpenBSD 8.0 | 미확인 | 미확인 | 미확인 |
| OmniOS r151054r · OmniOS r151058 · OmniOS r151060 · Solaris 10 1/13 | 미확인 | 미확인 | 미확인 |
| Solaris 11.4.90 CBE · OpenServer 6 · UnixWare 7 | 미확인 | 미확인 | 미확인 |

FreeBSD는 DHCP가 없는 L2에서 임시 고정 주소를 지정한 뒤 주소 수집을 다시 확인했습니다. 14.5와 15.2는 경로 수집 결과가 달랐습니다. Windows에서 부팅 직후에는 DNS가 비어 있었습니다. 첫 수집 후 부팅과 네트워크 초기화가 끝날 때까지 기다리고 새 수집 시각의 결과를 확인합니다. 표는 새로 수집한 결과 중 각 항목이 한 번 이상 확인된 경우를 표시하며, 오래된 캐시만 남은 응답은 제외했습니다.

AlmaLinux·Oracle Linux·RHEL·Rocky Linux 8.10에서는 게스트에 경로가 있었지만 Mold의 경로 항목은 `UNAVAILABLE`이었습니다. 네 이미지의 QEMU Guest Agent는 모두 6.2.0이었습니다. 이 값만으로 원인을 단정할 수 없습니다. 기본 게이트웨이를 변경하기 전에 게스트에서 `ip route show`로 현재 경로를 확인합니다.

**일부 수집**이나 **미확인**인 경우에는 해당 VM의 게스트 에이전트 연결, 마지막 성공 시각, 개별 항목의 상태 순서로 확인합니다. 새로고침 요청이 접수됐다는 응답만으로 실제 주소 수집을 판단하지 않습니다. 이전 주소가 남아 있으면 현재 콘솔의 네트워크 설정과 비교합니다.

## 프로세스 조회와 제어 { #process }

게스트 안에서 관리 작업이 필요하다면 **설정 → 글로벌 설정**에서 `vm.process.management.enabled`를 확인합니다. [ABLESTACK VM Tools 설치](../practice/07-1.md) 후 **컴퓨트 → 가상머신 → 대상 VM → 프로세스 → 업데이트**에서 새 목록이 표시되는지 확인합니다. 서비스가 연결된 행에서만 서비스 재시작을 검토합니다.

- **목록**은 Mold에 실제 프로세스가 반환됐을 때 지원으로 표시합니다. 게스트 에이전트의 버전만 표시되는 경우는 제외합니다.
- **일반 종료와 강제 종료**는 실습용으로 각각 새로 실행한 프로세스만 대상으로 삼았습니다. 작업 성공 응답과 게스트 내부의 종료 결과를 모두 확인합니다. 강제 종료 시 저장하지 않은 데이터를 잃을 수 있습니다.
- **서비스 재시작**은 업무와 분리한 서비스의 기존 PID와 재시작 후 새 PID를 대조했습니다. 연결된 서비스가 없거나 보호 대상이면 같은 OS의 다른 프로세스에서 재시작이 가능해도 해당 행에서는 실행할 수 없습니다.
- **프로파일**은 사용자 정의 프로그램을 다시 실행하기 위한 별도 설정입니다. 프로파일 목록을 읽은 경우와 관리자가 실행을 승인한 버전으로 실제 재시작한 경우를 구분합니다.

| 운영체제 | 목록 | 일반 종료 | 강제 종료 | 서비스 재시작 |
| --- | --- | --- | --- | --- |
| AlmaLinux 10.3 · AlmaLinux 8.10 · AlmaLinux 9.9 · CentOS Stream 10 | 지원 | 지원 | 지원 | 지원 |
| CentOS Stream 9 · Debian 12 · Debian 13 · Fedora 44 | 지원 | 지원 | 지원 | 지원 |
| Fedora 45 · Oracle Linux 10.3 · Oracle Linux 8.10 · Oracle Linux 9.9 | 지원 | 지원 | 지원 | 지원 |
| RHEL 10.3 · RHEL 8.10 · RHEL 9.9 · Rocky Linux 10.3 | 지원 | 지원 | 지원 | 지원 |
| Rocky Linux 8.10 · Rocky Linux 9.9 · SLES 16.0 · SLES 16.1 | 지원 | 지원 | 지원 | 지원 |
| Ubuntu Server 22.04 LTS · Ubuntu Server 24.04 LTS · Ubuntu Server 26.04 LTS | 지원 | 지원 | 지원 | 지원 |
| SLES 15 SP7 | 지원 | 미지원 | 미지원 | 미지원 |
| Windows 11 26H2 · Windows Server 2019 · Windows Server 2022 · Windows Server 2025 | 미확인 | 미지원 | 미확인 | 미확인 |
| FreeBSD 14.5 · FreeBSD 15.2 · NetBSD 10.2 · NetBSD 11.1 | 미확인 | 미확인 | 미확인 | 미확인 |
| OpenBSD 7.9 · OpenBSD 8.0 | 미확인 | 미확인 | 미확인 | 미확인 |
| OmniOS r151054r · OmniOS r151058 · OmniOS r151060 · Solaris 10 1/13 | 미확인 | 미확인 | 미확인 | 미확인 |
| Solaris 11.4.90 CBE · OpenServer 6 · UnixWare 7 | 미확인 | 미확인 | 미확인 | 미확인 |

SLES 15 SP7에서는 조회 어댑터만 확인되어 허용 작업이 `process.list` 하나였습니다. 이 이미지에서는 일반 종료·강제 종료·서비스 재시작을 제공하지 않습니다. SLES 16은 버전별로 제어 어댑터가 인식되는지 확인합니다.

Linux 24종 모두 프로파일 조회 요청에 `AVAILABLE`을 반환했습니다. 사용자 정의 프로파일의 등록과 실행은 미확인입니다. Windows 평가판 4종은 `TOOLS_REQUIRED`를 반환해 프로세스 어댑터를 확인하지 못했습니다. FreeBSD에서는 어댑터 확인이 실패했고, 나머지 BSD와 UNIX 계열에서는 게스트 에이전트와 통신하지 못했습니다.

Debian 12와 Rocky Linux 8.10의 일반 종료, SLES 16.0의 강제 종료는 첫 요청에서 결과 검증에 실패했습니다. 새 시험 프로세스와 최신 목록으로 다시 요청해 종료를 확인했습니다. 실제 업무에서 결과가 불분명하면 먼저 기존 프로세스의 종료 여부와 PID 재사용 여부를 확인합니다.

### 기능이 표시되지 않을 때 { #diagnostics }

Mold API에서 `getVirtualMachineProcessCapabilities`의 준비 상태와 허용 작업을 확인하고, `refreshVirtualMachineProcesses`의 새 결과에서 스냅샷 ID를 받아 `listVirtualMachineProcesses`로 목록을 확인합니다. VM 이동이나 재기동으로 수집 시점이 바뀌면 이전 목록에서 선택한 PID로 조치하지 않습니다.

| 판정 또는 증상 | 확인할 내용 |
| --- | --- |
| `QGA_UNREACHABLE` | 게스트 에이전트 서비스와 가상 통신 채널을 확인합니다. 전용 직렬 채널을 사용하는 OS는 COM2가 다른 서비스에 점유되지 않았는지 확인합니다. |
| `HOST_TOOL_MISSING` · `TOOLS_REQUIRED` | 호스트 도구와 게스트 프로세스 구성 요소를 각각 확인합니다. 같은 버전 번호라도 빌드와 호환성 목록의 해시가 다를 수 있습니다. |
| `RPC_DISABLED` · `RPC_UNSUPPORTED` | 필수 게스트 명령의 지원 여부와 허용 정책을 확인합니다. 필요한 명령만 검토하고 전체 실행 권한을 일괄 허용하지 않습니다. |
| `CHECK_FAILED` · 목록 없음 | 게스트 OS 판정, 어댑터 확인, 조회 시각과 오류를 점검합니다. 빈 목록을 업무 프로세스가 모두 종료된 상태로 해석하지 않습니다. |
| `READY`인데 작업 불가 | 사용자 권한과 대상별 정책, 서비스 연결, 프로파일 버전과 현재 VM 배치를 대조합니다. |

Windows 프로세스 어댑터는 일반 종료를 지원하지 않습니다. Windows에서 강제 종료나 서비스 재시작이 필요한 경우 해당 작업이 허용되는지 먼저 확인합니다. BSD, OmniOS, Solaris, OpenServer와 UnixWare에서는 OS별 관리 대상과 전용 작업자를 확인합니다. 일반 프로세스 행에 임의로 제어 권한을 부여할 수 있다고 가정하지 않습니다.

[IP 구성·프로세스 화면](../gui-guide/europa-observe.md) · [전용 프로세스로 검증하기](../practice/07-1.md)

## VM 운영과 데이터 보호 { #operations }

아래 표는 위의 41개 이미지 모두에 적용하는 판정 기준입니다. 개별 실습에서 검증한 OS와 구성만 명시합니다. 표에 없는 조합의 작업 성공 여부는 **미확인**입니다. 실제 업무를 전환하기 전에 같은 오퍼링과 장치로 복구 시험을 진행합니다.

| 작업 | 판정 | 적용 조건과 확인 결과 |
| --- | --- | --- |
| 기동과 로그인 | 지원 | 위 표의 41개 구성을 사용합니다. Mold의 실행 중 상태에 더해 콘솔 또는 SSH 로그인을 확인합니다. |
| 정지·기동·재부팅 | Debian 13 지원 | 강제 종료 없이 정지한 뒤 기동하고 다시 재부팅했습니다. 두 차례 모두 게스트의 부팅 ID가 바뀌었습니다. |
| 라이브 마이그레이션 | Debian 13 지원 | 공유 스토리지를 유지하고 적합한 호스트로 왕복 이동했습니다. 게스트 부팅 ID가 유지됐습니다. [호스트 정비](../practice/07-3.md) 전에 CPU 호환성과 고정 장치 사용 여부를 확인합니다. |
| 데이터 디스크 | Debian 13 지원 | 실행 중에 2 GiB 디스크를 연결해 ext4에 기록했습니다. 분리 전에는 쓰기를 멈추고 마운트를 해제합니다. [볼륨 연결](../practice/01-2.md) |
| 볼륨 스냅샷과 복원 | Debian 13 지원 | 기록을 마친 디스크의 스냅샷을 별도 볼륨으로 복원하고 읽기 전용으로 열어 파일 내용을 대조했습니다. 실행 중인 DB의 트랜잭션 일관성은 별도로 확인합니다. |
| CPU·메모리 온라인 변경 | 조건부 | 동적 확장 허용, 오퍼링과 게스트의 장치 인식이 필요합니다. 이번 배포에서는 동적 확장을 끈 상태여서 온라인 증설은 미확인입니다. |
| NIC 추가와 IP 적용 | 조건부 | 네트워크 오퍼링, 가상 NIC 드라이버, 게스트의 DHCP 또는 고정 주소 설정을 확인합니다. [NIC 실습](../practice/01-3.md) 후 새 장치의 실제 통신까지 점검합니다. |
| 백업·복원 | 조건부 | [NAS](../practice/08-1.md)와 [외부 백업](../practice/08-2.md)의 저장소, 정책, 복구 지점에 따라 달라집니다. 파일 복원과 VM 전체 복구를 구분합니다. |
| HA·FT·DR | 조건부 | [HA 재기동과 FT 전환](../practice/08-3.md), [DR 전환과 원복](../practice/08-4.md)은 호스트·스토리지·복제 구성에 의존합니다. 각 실습에서 사용한 조합 이외의 전환 시간과 무중단 여부는 미확인입니다. |
| GPU·vGPU | 조건부 | [GPU 할당](../practice/11-1.md)과 [vGPU 이동](../practice/11-2.md) 전에 장치, 프로파일, 양쪽 호스트, 게스트 드라이버와 라이선스 지원 범위를 대조합니다. 이 표의 기본 VM에는 GPU를 연결하지 않았습니다. |

### 루트 디스크를 늘리기 전 { #root }

스토리지의 볼륨 크기와 게스트 파일시스템의 여유 공간은 서로 다른 값입니다. 백업을 확보하고 Mold에서 볼륨 크기 변경을 지원하는지 확인한 다음, 게스트의 파티션과 파일시스템을 점검합니다. 새 VM을 만들 때 큰 ROOT를 지정해서 기동한 결과만으로 이미 사용 중인 볼륨의 확장을 보장할 수 없습니다.

| 게스트 | 확장 조건과 확인 방법 |
| --- | --- |
| Linux | cloud-init의 `growpart`와 파일시스템 확장 설정, 뒤에 있는 파티션과 LVM 구성을 확인합니다. `lsblk`와 `df -h /` 결과를 대조합니다. |
| Windows | C: 바로 뒤의 미할당 공간과 복구 파티션을 확인합니다. Cloudbase-Init 적용 여부와 디스크 관리의 실제 볼륨 크기를 확인합니다. |
| FreeBSD·NetBSD | 해당 이미지의 초기화 절차와 재부팅을 마친 뒤 파티션과 루트 크기를 확인합니다. |
| OpenBSD | 일반 부팅에서 FFS 자동 확장은 미지원입니다. 해당 버전의 별도 확장 절차를 따릅니다. |
| Solaris·OmniOS | 풀과 파일시스템의 크기를 모두 확인합니다. Solaris 10은 자동 확장을 전제로 작업하지 않습니다. |
| OpenServer·UnixWare | 수동 작업입니다. 공급사의 볼륨·파일시스템 지원과 사용권을 확인하고 복구 절차를 먼저 확보합니다. |

### 검증 기준과 참고 자료 { #evidence }

[골든 이미지 인수 시험](../practice/02-4.md#acceptance)에 따라 운영체제별 이미지 식별값과 로그인 기록을 대조했습니다. 배포한 VM의 가상 하드웨어는 KVM 도메인의 실행 설정으로, 네트워크와 프로세스는 Mold에서 반환한 항목으로 판정했습니다. 수집할 수 없었던 기능을 소스의 지원 목록만으로 지원 처리하지 않았습니다.

- [Europa의 KVM 장치 구성](https://github.com/ablecloud-team/ablestack-cloud/blob/54bca9060acb23fc0d75fff9ea16806246d819d0/plugins/hypervisors/kvm/src/main/java/com/cloud/hypervisor/kvm/resource/LibvirtComputingResource.java)
- [게스트 네트워크 수집 조건](https://github.com/ablecloud-team/ablestack-cloud/blob/54bca9060acb23fc0d75fff9ea16806246d819d0/server/src/main/java/com/cloud/vm/guestnetwork/VmGuestNetworkCollector.java)
- [Linux와 Windows의 경로 수집 보조 명령](https://github.com/ablecloud-team/ablestack-cloud/blob/54bca9060acb23fc0d75fff9ea16806246d819d0/plugins/hypervisors/kvm/src/main/java/com/cloud/hypervisor/kvm/resource/QemuGuestRouteFallback.java)
- [게스트 운영체제와 RPC 판정](https://github.com/ablecloud-team/ablestack-cloud/blob/54bca9060acb23fc0d75fff9ea16806246d819d0/plugins/hypervisors/kvm/src/main/java/com/cloud/hypervisor/kvm/resource/VmProcessCapabilityProbe.java)
- [게스트 어댑터와 허용 작업](https://github.com/ablecloud-team/ablestack-cloud/blob/54bca9060acb23fc0d75fff9ea16806246d819d0/plugins/hypervisors/kvm/src/main/java/com/cloud/hypervisor/kvm/resource/VmProcessAdapterProbe.java)
- [ABLESTACK Tools 호환성 목록 판정](https://github.com/ablecloud-team/ablestack-qemu-exec-tools/blob/3a43ae4678702a8cfb37cab717a183749ae0e4d3/lib/guest_adapter_compat.py)
