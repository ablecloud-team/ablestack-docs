# Mold · VPN 고객 게이트웨이 { .gui-guide }

지사 VPN 장비를 고객 게이트웨이로 등록하면 다른 VPC의 터널과 구분해 관리할 수 있습니다.

**화면 경로**　Mold → 네트워크 → VPN 고객 게이트웨이

## 대상과 작업 범위 확인

원격 피어의 고정 주소, 내부 CIDR 목록과 암호화 정책을 준비합니다. 사전 공유 키를 메모나 화면 캡처에 남기지 않습니다.

![Mold → 네트워크 → VPN 고객 게이트웨이 화면](../../assets/images/gui-europa/m24.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## VPN 고객 게이트웨이 추가

VPN 고객 게이트웨이 추가에서 소유자와 이름, 상대 피어와 경로를 입력합니다. 두 장비의 키 교환과 암호화 설정을 일치시킵니다.

![VPN 고객 게이트웨이 추가 입력 화면](../../assets/images/gui-europa/m24f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

등록한 장비를 사이트 간 VPN 연결에서 선택합니다. 주소나 키를 변경할 때는 기존 터널의 영향과 양쪽 장비의 적용 순서를 먼저 확인합니다.

## 이어서 보기

[사이트간 사설네트워크(VPN)](mold-admin-guide-network-sitetosite-vpn.md) · [사이트 간 VPN 연결](europa-vpn-link.md)
