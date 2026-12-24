# 3. Cube 설치 후 네트워크 설정 { .getting-started-guide }

Cube를 설치한 각 HCI 호스트에서 **관리망 브리지**와 **호스트 스토리지망(HPN)**을 준비합니다. 관리 NIC를 `bond0`에 묶고 `bridge0`에 연결합니다. 관리망 이중화 여부와 SCVM의 스토리지 연결 방식에 맞춰 아래에서 구성을 선택하세요.

## 첫 웹 콘솔 로그인과 초기 비밀번호 변경 { #first-cube-login }

1. IPMI 또는 물리 콘솔의 [최초 부팅 화면](install-guide-cube-os.md#after-installation)에서 **Web console:** 줄을 확인합니다. 호스트 관리 IP와 HTTPS 포트를 작업표와 대조하고 관리 단말에서 웹 콘솔 URL을 엽니다. 접속 주소의 예시는 `https://192.168.0.1:19090/`입니다.
2. 신규 설치한 각 Cube 호스트의 웹 콘솔에서 **사용자 이름**에 `root`, **비밀번호**에 초기 비밀번호 `password`를 입력하고 로그인합니다.
3. 최초 로그인 시 비밀번호 변경 화면이 열립니다. **Current password**에 초기 비밀번호를 다시 입력하고, **New password**에 조직 정책을 충족하는 새 비밀번호를 입력합니다. **Retype new password**에 같은 값을 입력해 변경을 완료합니다. 이후에는 변경한 비밀번호로 접속합니다.
4. **시스템 → 개요**에서 접속한 호스트의 이름과 버전을 확인합니다. **네트워킹 → 연결장치**에서 설치 때 관리 IP를 설정한 NIC를 찾습니다.

웹 콘솔이 열리지 않으면 IPMI 콘솔에서 호스트 IP 주소와 기본 경로를 확인합니다. 스위치의 관리 VLAN, 방화벽 허용 범위와 콘솔에 표시된 포트를 대조합니다.

## 관리망 본드와 브리지 구성 { #management-bridge }

!!! warning "관리망 작업 중 IPMI 콘솔을 유지하세요"
    연결장치나 프로파일을 바꾸면 현재 웹 세션이 끊길 수 있습니다. IPMI 콘솔을 열어 두고, 기존 관리 IP·접두사·게이트웨이·DNS 및 스위치 포트를 기록한 뒤 작업합니다.

### 관리 NIC를 bond0으로 묶기

**Cube → 네트워킹 → 연결장치 → 본드 추가**에서 이름(예: `bond0`)을 지정합니다. 연결장치와 본딩 방식은 배포 목적에 맞춰 선택합니다.

=== "단일 NIC 구성"

    1. **연결장치**에 관리망에 연결된 물리 NIC 한 개를 선택합니다. 예시 장치명은 `ens1f0`입니다.
    2. **방식**에서 **활성 백업**을 선택할 수 있습니다. NIC가 한 개이면 링크 장애 시 관리 접속이 끊깁니다.
    3. **추가**를 누르고 `bond0`과 그 하위 포트가 표시되는지 확인합니다.

=== "NIC 두 개로 이중화"

    1. 관리망에 배정된 서로 다른 물리 NIC **두 개**를 **같은 `bond0`**의 연결장치로 선택합니다. 두 포트가 동일한 관리 VLAN에 연결됐는지 스위치에서 확인합니다.
    2. 활성·대기를 설계했다면 **활성 백업**을 선택합니다. 링크 집성을 설계했다면 호스트의 **802.3ad**와 스위치의 LACP 설정을 일치시킵니다. 스위치 장애까지 대비하려면 케이블과 스위치 경로도 설계대로 분리합니다.
    3. **추가**를 누르고 `bond0`에 물리 포트 두 개가 모두 포함됐는지 확인합니다. HPN이나 SCVM용 포트는 관리 본드에 넣지 않습니다.

![본드 추가 화면의 이름과 연결장치 선택](../assets/images/getting-started/hci-cube-network/management-bond-light.png){ .cube-capture-light data-gallery="hci-management-bond-light" loading=lazy }
![본드 추가 화면에서 관리 NIC 한 개가 선택된 상태](../assets/images/getting-started/hci-cube-network/management-bond-dark.jpg){ .cube-capture-dark data-gallery="hci-management-bond-dark" loading=lazy }

### bond0을 bridge0에 연결하고 관리 IP 확인

1. **네트워킹 → 연결장치 → 브릿지 추가**에서 이름을 `bridge0`으로 지정하고 **포트**에서 방금 만든 `bond0`을 선택합니다. `bond0`에 들어 있는 물리 NIC를 브리지에 다시 추가하지 않습니다.
2. **추가**를 누르고 `bridge0`을 엽니다. 하위 포트가 `bond0`인지 확인하고, 브리지가 비활성 상태라면 활성화합니다.
3. `bridge0`의 **IPv4 → 편집**에서 설치 시 사용한 실제 관리 IP, 접두사, 게이트웨이와 DNS를 대조합니다. 이전 값이 이어졌는지 확인하고, 누락됐으면 작업표의 값으로 입력합니다. 기존 물리 NIC나 본드의 연결 프로파일에 같은 관리 IP나 기본 게이트웨이가 남아 있으면 원격 콘솔에서 해당 중복 설정을 정리합니다.
4. IPv4 전용 관리망은 **IPv6 → 편집 → 사용 안 함**으로 맞춥니다. 관리 IPv6를 사용하는 사이트는 승인된 IPv6 설계를 적용합니다.
5. 관리 단말에서 새 브라우저 세션을 열어 기존 관리 IP로 다시 접속합니다. 이중화 구성은 두 링크의 상태를 확인하고, 승인된 점검 시간에 한 링크를 사용할 수 없어도 관리 접속이 유지되는지 확인합니다.

![bridge0의 포트로 bond0을 선택한 화면](../assets/images/getting-started/hci-cube-network/management-bridge-light.png){ .cube-capture-light data-gallery="hci-management-bridge-light" loading=lazy }
![bridge0의 포트로 bond0을 선택한 화면](../assets/images/getting-started/hci-cube-network/management-bridge-dark.jpg){ .cube-capture-dark data-gallery="hci-management-bridge-dark" loading=lazy }

## HCI 스토리지망 구성 선택 { #storage-network }

**HPN(Host Public Network)**은 Cube 호스트가 Glue 스토리지에 접근하는 경로입니다. **PN**은 SCVM이 스토리지 요청을 받는 네트워크이고, **CN**은 스토리지 노드 사이의 복제·복구 네트워크입니다. PN은 Mold의 Public 서비스망과 별개입니다.

HPN과 PN은 같은 스토리지 서브넷에서 사용하므로 한 인터페이스를 공유할 수 있습니다. 이때 **Cube의 HPN IPv4와 SCVM의 PN IPv4는 서로 다른 IP 주소**입니다. 아래 탭에서 SCVM 연결 방식과 호스트 HPN의 연결 위치에 맞는 구성을 선택하세요.

=== "물리 NIC에 HPN 설정"

    호스트의 관리망과 HPN을 구성한 뒤, SCVM의 PN·CN IP 주소는 SCVM 배포 단계에서 입력합니다.

    1. **Cube → 네트워킹 → 연결장치**에서 HPN에 연결할 물리 NIC를 엽니다. 예시 장치명은 `ens1f1`입니다. 관리망 본드와 SCVM에 직접 전달할 포트는 HPN 포트와 구분합니다.
    2. **IPv4 → 편집**에서 IP 설정 방식을 **수동**으로 바꾸고 [IP 주소 작업표](getting-started-overview.md#network-plan)의 이 호스트용 **실제 HPN IP와 접두 길이**를 입력한 뒤 **저장**합니다. 별도 라우팅을 설계하지 않았다면 **게이트웨이**와 DNS는 추가하지 않습니다.
    3. HPN을 IPv4로 운영하는 경우 **IPv6 → 편집 → 사용 안 함**으로 지정하고 저장합니다.
    4. **MTU → 편집 → 설정**에서 스토리지 경로의 설계값을 넣고 저장합니다. 스위치와 상대 포트에 같은 MTU가 적용되어 있는지 확인합니다. 문서의 설정 예시는 **9000**입니다.
    5. 자동 연결과 링크 활성 상태를 확인합니다. IP 목록에 HPN IP 주소가 보이고, 관리망의 기본 경로가 유지되는지 확인합니다.

    이후 SCVM을 **NIC Passthrough**로 배포하는 환경에서는 [SCVM 스토리지 NIC 설정](install-guide-glue.md#scvm-network-mode)에서 PN·CN에 전달할 포트를 지정합니다. 해당 물리 포트를 호스트의 관리망이나 HPN 브리지에 중복 배정하지 않습니다.

=== "Bridge Network · HPN 분리"

    호스트 HPN은 별도로 확보한 연결에서 사용하고, SCVM의 PN·CN은 각각 IP 주소가 없는 호스트 브리지에 연결합니다.

    | 구성 | Cube에서 적용할 값 |
    | --- | --- |
    | HPN 인터페이스 | 호스트의 실제 HPN IPv4와 접두사를 설정합니다. 관리망 게이트웨이를 중복 추가하지 않습니다. |
    | PN용 NIC → `bond-pn` → `bridge-PN` | 브리지의 **IPv4와 IPv6를 모두 사용 안 함**으로 설정합니다. |
    | CN용 NIC → `bond-cn` → `bridge-CN` | 브리지의 **IPv4와 IPv6를 모두 사용 안 함**으로 설정합니다. |

    1. **본드 추가**에서 PN에 배정한 물리 NIC를 `bond-pn`에 묶고, 별도의 CN 물리 NIC를 `bond-cn`에 묶습니다. 두 네트워크의 물리 이중화가 필요하면 본드마다 계획된 포트 두 개를 선택합니다.
    2. **브릿지 추가**에서 `bridge-PN`의 포트를 `bond-pn`, `bridge-CN`의 포트를 `bond-cn`으로 지정합니다. 두 브리지 모두 **IPv4 → 사용 안 함**, **IPv6 → 사용 안 함**을 확인합니다.
    3. 물리 NIC·본드·브리지와 스위치의 MTU를 경로별로 맞춥니다. [SCVM 배포의 네트워크 단계](install-guide-glue.md#scvm-network-mode)에서 **Bridge 네트워크 구성**을 선택하고 PN을 `bridge-PN`, CN을 `bridge-CN`에 연결합니다. PN·CN IPv4는 SCVM에 배정한 값을 사용합니다.

=== "Bridge Network · HPN과 PN 공유"

    호스트가 HPN으로 사용할 포트와 SCVM이 PN으로 사용할 포트를 `bridge-PN`으로 공유합니다. SCVM의 CN은 별도의 `bridge-CN`에 연결합니다.

    | 구성 | Cube에서 적용할 값 |
    | --- | --- |
    | PN용 NIC → `bond-pn` → `bridge-PN` | **IPv4 수동**에 호스트의 실제 HPN IP와 접두사를 설정하고 **IPv6는 사용 안 함**으로 둡니다. |
    | CN용 NIC → `bond-cn` → `bridge-CN` | **IPv4와 IPv6를 모두 사용 안 함**으로 설정합니다. |

    1. PN과 CN마다 할당한 NIC를 별도의 본드에 묶고, 각각 `bridge-PN`과 `bridge-CN`의 포트로 연결합니다. 이중화가 필요하면 해당 본드에 포트 두 개를 선택합니다.
    2. `bridge-PN`의 **IPv4 → 편집 → 수동**에서 **호스트 HPN IP 주소만** 입력합니다. 같은 HPN IP 주소를 하위 본드나 물리 NIC에도 설정하지 않습니다. `bridge-CN`에는 호스트 IP 주소를 할당하지 않습니다.
    3. [SCVM 배포의 네트워크 단계](install-guide-glue.md#scvm-network-mode)에서 PN NIC를 `bridge-PN`, CN NIC를 `bridge-CN`에 연결합니다. 예를 들어 문서용 **198.51.100.0/24**에서 호스트 HPN이 **198.51.100.11**이라면 해당 SCVM의 PN은 **198.51.100.21**처럼 같은 서브넷에서 미사용 IP 주소를 배정합니다. 실제 설치에서는 사이트의 승인된 IP 주소를 사용합니다.

!!! note "Broadcom NIC와 격리 네트워크"
    Broadcom NIC에서 Open vSwitch 기반 **Isolated 게스트 네트워크**를 구성하는 경우, 승인된 드라이버·Cube 빌드·OVS 패키지와 스위치 설정을 대조합니다. IPMI 콘솔을 사용할 수 있는 정비 시간에 적용하세요.

## 호스트마다 완료 상태 확인

| 항목 | 확인 기준 |
| --- | --- |
| 관리 접속 | 기존 관리 IP 주소로 Cube에 다시 접속할 수 있고, 기본 경로가 관리 브리지에 있습니다. |
| 관리 이중화 | 이중화를 선택한 호스트는 `bond0`에 두 물리 포트가 포함되고 `bridge0`이 그 본드를 사용합니다. |
| 호스트 HPN | 선택한 HPN 인터페이스 또는 `bridge-PN`에만 HPN IP가 있고, 의도한 스토리지 경로에 연결됩니다. |
| SCVM 브리지 | 두 Bridge Network 구성 모두 `bridge-CN`에 호스트 IP가 없습니다. HPN 분리형이면 `bridge-PN`에도 호스트 IP가 없습니다. |
| 스토리지 MTU | 지정한 물리 포트·본드·브리지·스위치에서 MTU가 일치합니다. SCVM 배포 후 PN·CN 종단 통신을 추가로 확인합니다. |

IPMI 또는 Cube 콘솔에서 아래 조회 명령으로도 설정을 대조할 수 있습니다.

```bash
ip -br address
ip route
nmcli -f NAME,TYPE,DEVICE connection show --active
```

모든 호스트의 네트워크를 확인했으면 [HCI 라이선스 등록](install-guide-cube-license.md)으로 이동합니다.
