# Standalone 호스트 Cube OS 설치 { .getting-started-guide }

[IPMI로 Europa ISO를 부팅](install-guide-standalone-ipmi.md)한 뒤, **호스트 이름과 관리 NIC를 설정하고 OS 전용 디스크 한 개에 설치**합니다. 4.10.0 설치 화면에는 문서용 IP, MAC 주소와 호스트 이름을 사용했습니다.

!!! danger "디스크를 선택하기 전에 확인"
    **Begin Installation**을 누르면 확인한 디스크 변경을 실행합니다. OS 설치용 장치를 모델·용량·식별자로 확인하고, 데이터 디스크와 설치용 USB는 선택을 해제하세요. 기존 OS의 파티션을 삭제하려면 재설치 대상 디스크인지, 보존할 데이터와 복구본이 있는지 먼저 확인합니다.

## 1. 설치 요약 확인 { #installation-summary }

**Installation Summary**에서 사용자가 설정할 항목은 **Network & Host Name**(호스트 이름과 관리 네트워크)과 **Installation Destination**(OS 디스크와 파티션)입니다. 나머지는 ABLESTACK 설치 이미지의 기본값을 사용합니다.

아래는 두 항목을 설정한 뒤의 화면입니다.

![설치 요약에서 Network & Host Name과 Installation Destination만 강조한 화면](../assets/images/getting-started/hci-cube-install/installer-summary.jpg){ loading=lazy }

## 2. 호스트 이름과 관리 IP 입력 { #installer-network }

1. **Network & Host Name**을 엽니다. 하단 **Host Name**에 이 호스트에 배정한 이름을 입력하고 **Apply**를 누릅니다. **Current host name**이 바뀌었는지 확인합니다.
2. 왼쪽에서 관리망 케이블에 연결한 NIC를 선택합니다. 장치명은 서버에 따라 다릅니다. 화면의 예시는 `ens1f0`입니다. 목록에서 포트와 하드웨어 주소를 작업표와 대조한 뒤 **Configure…**를 누릅니다.
3. **General**에서 **Connect automatically with priority**를 켭니다. 다른 연결의 우선순위를 별도로 설계하지 않았다면 기본값 **0**을 사용합니다.
4. **IPv4 Settings → Method → Manual**을 선택합니다. **Add**로 IP 주소를 입력할 행을 추가하고, 아래 표를 참고해 실제 관리 IP 주소·넷마스크·게이트웨이·DNS를 입력합니다.

| 입력 칸 | 예시와 실제 입력 기준 |
| --- | --- |
| Host Name | 예시: `ablecube1`. 클러스터 프로파일에 사용할 호스트 이름을 그대로 입력합니다. |
| Address | 예시: `192.168.0.1`. 대상 호스트 한 대에 예약된 실제 관리 IP를 입력합니다. |
| Netmask | 예시: `255.255.255.0`(`/24`). 현장 관리망의 넷마스크를 입력합니다. |
| Gateway | 예시: `192.168.0.254`. 관리망의 실제 기본 게이트웨이를 입력합니다. |
| DNS servers | 예시: `192.168.0.53`. 관리망에서 연결 가능한 조직의 실제 DNS를 입력합니다. |

예시 값은 [Standalone IP 주소 작업표](install-guide-standalone-overview.md#standalone-network-plan)에서 확인합니다. 설치할 호스트에 예약한 실제 이름과 IP 주소를 입력합니다.

![설치기의 IPv4 Manual 설정에서 Address, Netmask, Gateway, DNS 입력 위치](../assets/images/getting-started/hci-cube-install/installer-ipv4-manual.jpg){ loading=lazy }

**Save**를 누르고 네트워크 화면 오른쪽 위 스위치가 꺼져 있으면 켭니다. **Connected**와 IP 표시를 확인하고, 호스트 이름·IP·기본 경로·DNS가 작업표와 같으면 **Done**을 누릅니다.

![IPv4 저장 후 NIC가 Connected로 표시된 화면](../assets/images/getting-started/hci-cube-install/installer-network-connected.jpg){ loading=lazy }

## 3. OS 전용 디스크와 파티션 구성 { #installer-storage }

1. **Installation Destination**에서 OS 전용 디스크만 선택합니다. 화면 예시에서 선택한 OS용 디스크는 **446.1 GiB RAID 논리 디스크(`/dev/sdb`)**입니다. 로컬 스토리지로 쓸 **3.49 TiB 디스크(`/dev/sda`)**와 설치 USB(`/dev/sdc`)에는 선택 표시가 없습니다. 장치 경로는 서버마다 달라질 수 있으므로 실제 모델·용량·식별자를 대조합니다.
2. 선택 표시가 OS 디스크 한 개에만 있는지 확인합니다. [로컬 스토리지 구성](install-guide-standalone-storage.md#standalone-storage-devices)에서 사용할 데이터 디스크의 모델·용량·식별자도 함께 기록합니다.
3. **Storage Configuration → Custom → Done**을 선택합니다.

![OS용 디스크만 선택하고 Custom을 지정한 화면](../assets/images/getting-started/hci-cube-install/installer-destination.jpg){ loading=lazy }

### 파티션 설정

1. **Manual Partitioning**에서 아래 중 해당하는 경로를 따릅니다.
    - **새 디스크**: **Click here to create them automatically**를 눌러 해당 설치 이미지의 파티션 초안을 만듭니다.
    - **재설치 디스크**: 이전 설치가 보이면 설치 대상이 승인된 OS 디스크인지 먼저 대조합니다. 보존이 필요 없는 이전 파티션만 선택해 **–**를 누릅니다. 이전 OS에만 사용되는 파일시스템을 모두 지우는 옵션은 삭제 범위와 백업을 확인한 경우에만 선택합니다.
2. 설치 이미지가 생성한 초안에서 **/boot/efi**, **/boot**, **swap**, **/**를 확인합니다.
3. 용량을 바꿀 파티션을 선택하고 **Desired Capacity → Update Settings**로 적용합니다. 부팅 파티션과 swap을 정한 뒤 나머지 공간을 루트(`/`)에 배정합니다. 파티션별 용량은 아래 예시와 적용 기준을 참고합니다.

| 항목 | 용량 예시와 적용 기준 |
| --- | --- |
| `/boot/efi` | UEFI 설치에서 **600 MiB**. 승인된 부팅 방식과 설치 이미지 기본값을 확인합니다. |
| `/boot` | **1024 MiB**. 설치 이미지가 제안한 값과 설계를 대조합니다. |
| swap | 최소 권장 용량 예시는 **32 GiB**입니다. 실제 용량은 서버 메모리와 승인된 운영 기준에 맞춥니다. |
| `/` | **412.51 GiB**, LVM의 XFS 볼륨. 실제 값은 OS 디스크의 가용 공간에 따라 달라집니다. |

![UEFI 파티션과 루트·swap 구성 예시](../assets/images/getting-started/hci-cube-install/installer-partition-layout.png){ loading=lazy }

**Done**을 누릅니다. **Summary of Changes**가 표시되면 예정된 OS 디스크의 생성·포맷·삭제만 있는지 확인한 뒤 **Accept Changes**를 선택합니다. 다른 디스크나 보존해야 하는 파티션이 목록에 있으면 이전 화면으로 돌아갑니다.

## 4. 설치 시작과 진행 상태 확인 { #begin-installation }

**Installation Summary**로 돌아가서 아래 항목을 확인합니다.

- **Installation Destination**에 Custom 구성이 반영됐고, 선택한 장치가 OS 디스크 한 개입니다.
- **Network & Host Name**에 의도한 관리 NIC가 연결된 상태로 보입니다.
- 설치 소스와 ABLESTACK 소프트웨어가 선택됐으며, 필수 항목에 작업을 막는 경고가 없습니다.
- **Root Password**가 설정된 것으로 표시됩니다. 설치 후 호스트의 [첫 웹 콘솔 로그인](install-guide-standalone-cube.md#standalone-cube-login) 단계에서 초기 비밀번호를 변경합니다.

**Begin Installation**을 누르고 **Installation Progress**에서 저장소 설정과 패키지 처리 진행을 확인합니다. 설치 중에 재부팅하거나 부팅 매체를 분리하지 않습니다. 원격 콘솔이 잠시 **Reconnecting…**을 표시하면 콘솔이 돌아온 뒤 진행 화면에서 오류 여부를 확인합니다.

## 5. 자동 재부팅과 첫 부팅 확인 { #after-installation }

설치가 끝나면 **Cube 호스트가 자동으로 재부팅**합니다. 설치가 진행되는 동안에는 가상 ISO나 부팅 USB를 분리하지 않습니다. 재부팅이 시작되면 필요한 경우 설치 매체를 분리해 설치한 OS 디스크로 부팅합니다.

1. IPMI 원격 콘솔에서 **ABLESTACK Europa v4.10.0**, 커널 정보와 **login:** 프롬프트가 나타나는지 확인합니다. 이 화면이 보이면 설치한 Cube가 로그인 대기 상태까지 부팅된 것입니다.
2. **Web console:** 줄에서 해당 호스트의 웹 콘솔 URL을 확인합니다. 이름으로 접속하려면 관리 단말에서 호스트명이 해석되어야 합니다. IP로 접속할 때는 콘솔에 표시된 IP 주소와 포트를 그대로 사용합니다. 예를 들어 관리 IP가 `192.168.0.1`이고 콘솔에 포트 `19090`이 표시되면 `https://192.168.0.1:19090/`에 접속합니다.
3. 호스트 이름과 관리 IP가 설치 작업표와 일치하는지 확인하고, 관리 단말에서 웹 콘솔에 접속할 수 있는지 확인합니다.

![자동 재부팅 후 Cube 버전, 웹 콘솔 안내와 로그인 프롬프트가 표시된 최초 부팅 화면](../assets/images/getting-started/hci-cube-install/first-boot-console.png){ loading=lazy }

다시 설치 매체의 부팅 메뉴나 설치기가 열리면 설치 매체 연결 상태와 다음 부팅 장치를 점검합니다. 설치한 OS 디스크로 부팅한 뒤 로그인 화면을 확인합니다.

설치를 마쳤으면 [Cube 첫 로그인과 Standalone 호스트 설정](install-guide-standalone-cube.md#standalone-cube-login)으로 이동합니다.
