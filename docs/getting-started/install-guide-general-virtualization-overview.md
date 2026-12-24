# ABLESTACK VM 설치 준비 { .getting-started-guide }

ABLESTACK 4.10 Europa에서 외장 스토리지의 공유 LUN을 사용해 서버 가상화 환경을 설치합니다. Cube 호스트를 준비한 뒤 공유 디스크에 GFS2를 구성합니다. Mold는 이 공유 경로에 업무 가상머신의 디스크를 배치하고, Wall은 호스트와 클라우드센터의 상태를 수집합니다.

## 장비와 작업 권한 확인 { #vm-requirements }

| 준비 항목 | 설치 전에 확인할 내용 |
| --- | --- |
| Cube 호스트 | Europa와 서버의 호환성, CPU 가상화 설정, OS 전용 디스크, 관리 NIC를 확인합니다. 정비 중에 다른 호스트가 감당할 업무 부하와 CCVM 자원을 포함해 대수를 산정합니다. |
| 설치 자료와 라이선스 | 승인된 Europa ISO와 각 호스트에 적용할 **ABLECLOUD** 발급 라이선스, 시험 VM용 KVM 템플릿 또는 설치 ISO를 준비합니다. 발급 절차와 적용 범위는 제조사 고객 지원에 문의합니다. |
| 서버 관리 포트 | 호스트별 IPMI(BMC) IP 주소와 원격 콘솔 사용 권한을 확보합니다. GFS2 펜싱에 사용할 계정에는 해당 호스트의 전원 상태를 조회하고 제어할 권한이 필요합니다. |
| FC 스토리지 | 호스트 HBA 포트의 WWPN, 스위치 조닝, 스토리지의 LUN 매핑을 확인합니다. 이중화 구성은 각 패브릭에서 설계한 경로가 올라와야 합니다. |
| iSCSI 스토리지 | 호스트 이니시에이터 IQN, 대상 IQN과 포털, LUN 매핑, 인증 정보, 스토리지 NIC와 VLAN을 확인합니다. 점보 프레임을 사용하는 환경은 스위치·호스트·스토리지 전체 경로의 MTU를 대조합니다. |
| IP 주소와 네트워크 | Cube와 CCVM 관리 IP, 관리·Public·게스트 브리지, DNS와 [NTP 시간 기준](#vm-ntp-plan)을 준비합니다. 기존 Mold에 연결하는 경우 사용할 Zone과 Pod, 기존 서버의 HTTPS 주소를 확인합니다. |
| 공유 LUN | LUN마다 WWID, 용량, 장치 소유자, 예상 경로 수와 초기화 가능 여부를 기록합니다. GFS2 볼륨과 업무 데이터가 사용할 공간에 CCVM 디스크의 실제 사용량도 포함해 산정합니다. |

신규 설치에 할당된 공유 LUN이 계획한 모든 호스트에서 같은 WWID와 용량으로 나타나야 합니다. 각 호스트의 장치 이름은 달라질 수 있으므로 WWID로 대조합니다. 기존 데이터가 있는 LUN은 데이터 소유자와 용도를 확인해 신규 구성 대상에서 제외합니다. 자세한 연결 확인 방법은 [외장 스토리지 연결](install-guide-general-virtualization-gfs.md#vm-san-connect)을 참고합니다.

## IP 주소 작업표 { #vm-network-plan }

아래는 호스트 3대와 새 CCVM 1대가 관리망을 공유하는 예시입니다. 호스트가 한 대면 `ablecube1`, 두 대면 `ablecube1`과 `ablecube2`에 해당하는 행만 사용합니다. 기존 Mold에 연결하는 환경은 현재 운영 중인 Mold의 HTTPS 접속 URL을 사용합니다. 실제 입력에는 현장에서 승인한 IP 주소, 접두 길이, VLAN과 브리지 이름을 사용합니다.

| 용도 | 문서 예시 |
| --- | --- |
| Cube 관리 | `ablecube1` `192.168.0.1`, `ablecube2` `192.168.0.2`, `ablecube3` `192.168.0.3` |
| 신규 CCVM 관리 | 호스트명 `ccvm`, 관리 IP `192.168.0.10`. 예시 접속 주소는 Mold `https://192.168.0.10:18443/`, Wall `https://192.168.0.10:18081/login`입니다. |
| 관리망 | `192.168.0.0/24`, 게이트웨이 `192.168.0.254`, DNS `192.168.0.53` |
| NTP | 내부 NTP 예시는 `192.168.0.54`입니다. 외부 NTP 또는 Cube 로컬 NTP를 쓰는 환경은 [시간 동기화 계획](#vm-ntp-plan)에 따라 서버의 실제 호스트명 또는 IP 주소를 기록합니다. |
| Mold Public 서비스용 IP | 시스템 VM용 `192.168.0.4`~`192.168.0.5`. Source NAT를 사용하는 격리 게스트망도 구성할 경우 추가 Public 범위 예시는 `192.168.0.8`~`192.168.0.9`입니다. |
| Mold Pod 내 시스템 VM 관리 IP | `192.168.0.6`~`192.168.0.7` |
| 브리지와 게스트망 | 공용 브리지 예시 `bridge0`, 게스트 VLAN `201`~`250`. 격리 게스트 기본 CIDR 예시는 `10.1.1.0/24`입니다. |
| 분리된 iSCSI 스토리지망 | 필요 시 호스트별 전용 IP와 접두 길이, 스토리지 포털 IP 주소를 별도로 기록합니다. |
| IPMI(BMC) | 호스트 1~3의 BMC IP 주소 예시는 `192.168.0.251`~`192.168.0.253`입니다. 장비별 실제 BMC IP 주소와 계정을 기록하고 비밀번호는 승인된 저장소에 보관합니다. |

Public과 Pod에 예약한 IP 주소는 서로 겹치지 않아야 하며, 호스트·CCVM·게이트웨이와 DHCP의 할당 IP 주소도 피합니다. 망을 물리적으로 분리한 환경은 Public 및 게스트 트래픽을 해당 망의 브리지와 VLAN에 각각 연결합니다.

## 호스트 시간 동기화 계획 { #vm-ntp-plan }

VM 클러스터의 각 Cube는 같은 시간 기준으로 동기화되어야 합니다. 호스트 간 시각이 어긋나면 공유 스토리지와 클러스터 동작에 영향을 줄 수 있습니다. 설치 환경과 호스트 수에 따라 사용할 NTP 서버를 먼저 정합니다.

| 설치 환경 | 권장 시간 동기화 방식 |
| --- | --- |
| 외부 NTP에 접속 가능한 사이트 | 조직에서 승인한 **외부 NTP 서버**를 모든 호스트의 시간 기준으로 사용합니다. |
| 폐쇄망에 내부 NTP 서버가 있는 사이트 | 관리망에서 접근 가능한 **내부 NTP 서버**를 사용합니다. |
| 별도 NTP 서버가 없고 Cube 호스트가 3대 이상인 사이트 | 첫 번째와 두 번째 Cube를 **로컬 NTP 서버**로 지정하고, 나머지 호스트를 두 서버와 동기화합니다. |
| 별도 NTP 서버가 없고 Cube 호스트가 1~2대인 사이트 | 신규 클러스터와 독립적으로 동작하는 **내부 NTP 서비스**를 먼저 마련합니다. [1~2대 구성의 시간서버 지정](install-guide-general-virtualization-cube.md#vm-ntp-fewer-than-three)을 참고하세요. |

작업표에 시간서버의 호스트명 또는 IP와, 로컬 NTP를 사용할 경우 해당 Cube 호스트의 역할과 관리 IP를 기록합니다. 모든 Cube에서 NTP의 UDP 123 경로를 확인하고, 서버 이름을 사용하면 DNS로 해석되는지도 확인합니다.

## VM 설치 순서 { #vm-installation-order }

1. [IPMI 원격 콘솔과 ISO 부팅](install-guide-general-virtualization-ipmi.md)에서 서버 관리 포트에 접속하고 설치 매체를 연결합니다.
2. [Cube OS 설치](install-guide-general-virtualization-os.md)에서 각 호스트에 관리 IP를 설정하고 OS 전용 디스크에 설치합니다.
3. [Cube 설치 후 설정](install-guide-general-virtualization-cube.md)에서 초기 비밀번호를 변경하고 관리 브리지, 라이선스와 **ABLESTACK-VM** 클러스터 프로파일을 구성합니다. 모든 호스트에서 [시간 동기화](install-guide-general-virtualization-cube.md#verify-vm-time-sync)를 확인합니다.
4. [GFS2 공유 스토리지 구성](install-guide-general-virtualization-gfs.md)에서 FC 또는 iSCSI 공유 LUN을 확인하고 펜싱, 잠금, 공유 마운트를 구성합니다.
5. [Mold 설치와 Zone 구성](install-guide-general-virtualization-mold.md)에서 클라우드센터 가상머신(CCVM)을 배포하고 Zone, 호스트와 기본·2차 스토리지를 등록합니다. 운영 중인 Mold를 사용하는 경우에는 [기존 Mold 등록 절차](install-guide-general-virtualization-mold.md#vm-existing-mold)를 진행합니다.
6. [Wall 모니터링센터 구성](install-guide-general-virtualization-wall.md)에서 대상 호스트를 등록하고 최근 지표가 수집되는지 확인합니다.
7. [설치 완료 확인과 시험 VM](install-guide-general-virtualization-verify.md)에서 환경을 점검하고 시험 VM을 배포합니다.

[IPMI 원격 콘솔과 ISO 부팅](install-guide-general-virtualization-ipmi.md)으로 설치를 시작합니다.
