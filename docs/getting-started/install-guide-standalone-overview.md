# ABLESTACK Standalone 설치 준비 { .getting-started-guide }

이 가이드는 **ABLESTACK 4.10 Europa**를 서버 한 대에 설치하는 절차입니다. Cube 호스트의 로컬 디스크에 클라우드센터 가상머신(CCVM)과 업무 VM의 디스크를 저장합니다. 같은 CCVM에서 Mold와 Wall을 운영합니다. 서버 정비나 장애가 발생하면 관리 서비스와 업무 VM이 함께 중단될 수 있으므로, 다른 장비에 복구 데이터를 보관할 위치를 정합니다.

## 1. 장비와 설치 자료 준비 { #standalone-hardware-plan }

| 준비 항목 | 확인할 내용 |
| --- | --- |
| 설치 대상 | 하드웨어 가상화를 사용할 수 있는 x86-64 서버 1대, 관리 단말, IPMI(BMC) IP 주소와 콘솔·전원 제어 권한을 준비합니다. |
| Cube OS 디스크 | OS용 디스크를 한 개 지정하고 모델·용량·식별자를 기록합니다. RAID를 사용하는 서버라면 승인된 정책에 따라 컨트롤러에서 OS용과 데이터용 논리 디스크를 미리 준비합니다. |
| 로컬 데이터 디스크 | CCVM과 업무 VM에 사용할 쓰기 가능한 전체 디스크 또는 RAID 논리 디스크를 한 개 이상 지정합니다. OS 디스크와 구분해 모델·용량·일련번호를 기록합니다. 기존 데이터는 구성이 시작되기 전에 별도 장비에 백업합니다. |
| 컴퓨트와 여유 용량 | CCVM의 예시 사양은 **8 vCore**, **16 GiB**, **650 GiB 씬 프로비저닝**입니다. Cube와 시스템 VM, 시험 VM 및 업무 VM이 함께 동작할 CPU·메모리와, CCVM 이미지·템플릿·ISO·VM 볼륨에 필요한 실제 디스크 사용량을 합산합니다. |
| 설치 자료 | 승인된 Europa ISO와 **ABLECLOUD**가 해당 호스트에 발급한 라이선스를 준비합니다. 시험 VM에는 로그인 방법을 확인한 KVM용 템플릿 또는 부팅 ISO를 준비합니다. 폐쇄망에서는 관리 단말의 로컬 파일이나 내부 배포 URL을 확보합니다. |
| 네트워크 | 관리 NIC와 스위치 포트, 관리·Public·게스트 브리지, 허용 VLAN, DNS와 [별도 NTP](#standalone-ntp-plan)를 정합니다. 시스템 예약 IP, Public IP와 정적 관리 IP가 기존 장비 또는 DHCP 범위와 겹치지 않는지 확인합니다. |

## 2. IP 주소 작업표 { #standalone-network-plan }

아래는 관리·Public 트래픽이 같은 물리망을 쓰는 예시입니다. 접두 길이, 게이트웨이, DNS, NTP와 각 범위는 현장에서 배정한 값으로 바꿉니다. 관리망과 서비스망을 분리하는 곳은 각 망의 실제 브리지, 게이트웨이와 IP 주소 범위를 기록합니다.

| 구분 | 예시와 예약할 값 |
| --- | --- |
| IPMI | `192.168.0.251`. BMC에 실제로 배정된 IP 주소와 계정을 사용합니다. |
| Cube 호스트 | `ablecube1`, `192.168.0.1/24`. 웹 콘솔 예시는 `https://192.168.0.1:19090/`입니다. |
| CCVM | `ccvm`, `192.168.0.10/24`. Mold는 `https://192.168.0.10:18443/`, Wall은 `https://192.168.0.10:18081/login`을 사용합니다. |
| 게이트웨이·DNS | `192.168.0.254`, `192.168.0.53`. Cube, CCVM과 시스템 VM이 해당 경로·DNS에 접근할 수 있어야 합니다. |
| 사이트 내부 NTP | `192.168.0.54`. 외부 통신 허용 여부에 맞춰 승인된 외부 NTP 또는 내부 NTP를 사용합니다. |
| KVM 브리지 | 관리 NIC → `bond0` → `bridge0`. Management·Public·Guest에 같은 브리지를 쓰는 예시입니다. |
| Zone 서비스용 IP | `192.168.0.4`~`192.168.0.5`. 콘솔 프록시와 2차 스토리지 시스템 VM에 배정할 Public 범위입니다. |
| Pod 시스템 예약 IP | `192.168.0.6`~`192.168.0.7`. 시스템 VM에 배정할 관리망 범위입니다. |
| 시험 VM용 게스트망 | 격리 예시는 게스트 CIDR `10.1.1.0/24`, 게이트웨이 `10.1.1.1`, 허용 VLAN `201`~`250`입니다. Source NAT를 쓰면 가상 라우터에 배정할 Public IP도 예약합니다. 예시는 `192.168.0.8`~`192.168.0.9`입니다. L2로 시험하는 경우 사이트의 VLAN과 DHCP 또는 게스트의 정적 IP를 기록합니다. |
| 스토리지 경로 | 기본 스토리지는 Cube의 `/mnt/glue`, 2차 스토리지는 CCVM의 `/nfs/secondary`입니다. |

## 3. 호스트 시간 동기화 계획 { #standalone-ntp-plan }

- **외부 NTP에 접속할 수 있는 사이트**는 승인된 외부 NTP의 호스트명 또는 IP를 준비합니다.
- **폐쇄망**에서는 Cube 관리망에서 접근 가능한 내부 NTP를 사용합니다. 내부 NTP가 없다면 별도의 관리 서버 또는 NTP를 제공하는 장비에 구성합니다. Standalone 마법사에서 Cube 한 대를 로컬 NTP 기준 서버로 구성할 수 없으므로, 이 서비스는 Cube와 CCVM을 배포하기 전부터 동작해야 합니다.
- Cube 관리망에서 시간서버의 **UDP 123**에 접근할 수 있는지 확인합니다. 이름을 사용할 때는 DNS 해석도 확인합니다. 마법사에서 이 서버를 지정한 뒤 [동기화 상태](install-guide-standalone-cube.md#standalone-time-verify)를 확인하고 로컬 스토리지를 구성합니다.

## 4. Standalone 설치 순서 { #standalone-installation-order }

1. [IPMI 원격 콘솔과 ISO 부팅](install-guide-standalone-ipmi.md)
2. [Cube OS 설치와 자동 재부팅 확인](install-guide-standalone-os.md)
3. [Cube 첫 로그인, 관리망, 라이선스와 클러스터 구성 준비](install-guide-standalone-cube.md)
4. [로컬 스토리지 구성과 `/mnt/glue` 확인](install-guide-standalone-storage.md)
5. [CCVM 배포, Mold 첫 로그인과 Zone 구성](install-guide-standalone-mold.md)
6. [Wall 모니터링센터 구성과 수집 확인](install-guide-standalone-wall.md)
7. [설치 완료 확인과 시험 VM 배포](install-guide-standalone-verify.md)

작업표를 준비했으면 [IPMI 원격 콘솔과 ISO 부팅](install-guide-standalone-ipmi.md)으로 이동합니다.
