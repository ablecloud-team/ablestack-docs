# Mold · 사이트 간 VPN 연결 { .gui-guide }

이미 등록한 로컬 게이트웨이와 지사 장비 사이에 VPN 터널을 구성합니다.

**화면 경로**　Mold → 네트워크 → 사이트 간 VPN 연결

## 대상과 작업 범위 확인

두 게이트웨이의 주소와 암호화 정책, 양쪽 CIDR, 방화벽 허용 범위를 확인합니다. 기존 연결을 변경할 때는 전환 시간과 복귀 경로를 정합니다.

![Mold → 네트워크 → 사이트 간 VPN 연결 화면](../../assets/images/gui-europa/m21.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## VPN 접속 생성

VPN 접속 생성에서 사이트 간 VPN 게이트웨이와 고객 게이트웨이를 선택합니다. 연결을 먼저 시작할 장비와 상대방의 설정을 맞춥니다.

![VPN 접속 생성 입력 화면](../../assets/images/gui-europa/m21f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

양쪽 장비에서 터널 상태가 일치하는지 확인합니다. 연결은 올라왔지만 통신이 안 되면 경로, ACL, 대상 호스트의 반환 경로를 순서대로 점검합니다.

## 이어서 보기

[사이트간 사설네트워크(VPN)](mold-admin-guide-network-sitetosite-vpn.md) · [VPN 고객 게이트웨이](mold-admin-guide-network-vpn-customer-gateway.md)
