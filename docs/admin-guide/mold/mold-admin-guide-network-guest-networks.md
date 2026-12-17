# Mold · 가상머신용 네트워크 { .gui-guide }

업무 VM을 사내 VLAN에 연결할지, 별도의 격리 네트워크에 배치할지에 따라 네트워크 오퍼링을 선택합니다.

**화면 경로**　Mold → 네트워크 → 가상머신용 네트워크

## 대상과 작업 범위 확인

연결할 Zone과 소유 계정, 주소 할당 주체, 기존 VLAN 사용 현황을 확인합니다. L2에서는 게스트 주소를 사내 DHCP 또는 게스트에서 관리할 수 있습니다.

![Mold → 네트워크 → 가상머신용 네트워크 화면](../../assets/images/gui-europa/m15.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 네트워크 추가

네트워크 추가에서 이름과 설명을 입력하고 오퍼링을 고릅니다. 선택한 유형에 필요한 대역과 게이트웨이 또는 VLAN을 설정합니다. 자동 할당과 직접 지정의 차이를 확인합니다.

![네트워크 추가 입력 화면](../../assets/images/gui-europa/m15f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## L2와 격리 네트워크 비교

| 구분 | L2 | 격리 네트워크 |
| --- | --- | --- |
| 주소 확인 | 사내 DHCP 또는 게스트 구성과 대조 | 선택한 오퍼링의 주소 할당 서비스와 대조 |
| 통신 경로 | 브리지와 물리 스위치의 연결부터 확인 | 가상 라우터와 ACL 등 제공하는 서비스를 함께 확인 |
| 관리 범위 | VLAN 지정 여부와 외부 경계 정책 확인 | 소유 계정과 게이트웨이, 적용 정책 확인 |

실습에서는 자동 VLAN 할당이 가능한 L2 네트워크를 사용했습니다. 검색한 결과와 VM에서 선택할 네트워크의 이름이 일치하는지 확인합니다.

![실습용 네트워크 이름과 게스트 유형 대조](../../assets/images/gui-europa/m15match.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

상세 화면의 **상세**, **VNF 기기**, **네트워크 권한**, **이벤트**, **코멘트** 탭에서 대상별 정보를 구분합니다.

![가상머신용 네트워크 상세 탭](../../assets/images/gui-europa/m15d.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

VM의 NIC에서 기본 네트워크를 대조합니다. 게스트에서 같은 망과 업무 대상 간 통신을 확인한 뒤 VNF 또는 보안 정책에 따라 허용 범위를 점검합니다.

## 동영상으로 따라 하기

- [게스트 네트워크와 VM NIC 연결](../../video-guide/network.md?v=nw-01)

## 이어서 보기

[보안 그룹](mold-admin-guide-network-security-group.md) · [VNF 기기](mold-admin-guide-network-vnf.md) · [네트워크 오퍼링](mold-admin-guide-offerings-network-offerings.md)
