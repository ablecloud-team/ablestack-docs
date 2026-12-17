# Mold · 사이트간 사설네트워크(VPN) { .gui-guide }

본사와 지사 사이에 암호화된 전용 경로가 필요하면 먼저 Mold 쪽 사이트 간 VPN 게이트웨이를 준비합니다.

**화면 경로**　Mold → 네트워크 → 사이트간 사설네트워크(VPN)

## 대상과 작업 범위 확인

대상 VPC의 오퍼링에서 VPN 서비스를 지원하는지 확인합니다. 양쪽 내부 대역이 겹치지 않아야 라우팅 대상을 구분할 수 있습니다.

![Mold → 네트워크 → 사이트간 사설네트워크(VPN) 화면](../../assets/images/gui-europa/m20.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## VPN 게이트웨이 추가

VPN 게이트웨이 추가에서 대상 VPC를 선택합니다. 생성된 게이트웨이 주소를 기록하고 상대 장비 담당자에게 승인된 경로로 전달합니다.

![VPN 게이트웨이 추가 입력 화면](../../assets/images/gui-europa/m20f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

VPN 고객 게이트웨이에 원격 장비를 등록하고 사이트 간 VPN 연결에서 두 게이트웨이를 연결합니다. 터널 상태와 업무 통신을 함께 확인합니다.

## 동영상으로 따라 하기

- [VPN 연결과 게이트웨이 관리](../../video-guide/network.md?v=nw-05)

## 이어서 보기

[VPN 고객 게이트웨이](mold-admin-guide-network-vpn-customer-gateway.md) · [사이트 간 VPN 연결](europa-vpn-link.md)
