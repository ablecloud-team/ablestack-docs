# Mold · 가상 라우터 { .gui-guide }

격리 네트워크의 DHCP, DNS 또는 라우팅 기능이 동작하지 않으면 해당 서비스를 제공하는 가상 라우터를 확인합니다.

**화면 경로**　Mold → 인프라스트럭쳐 → 가상 라우터

## 대상과 작업 범위 확인

대상 VM의 네트워크와 연결된 라우터를 찾습니다. L2처럼 해당 기능을 외부 장비에서 제공하는 구성은 먼저 네트워크 오퍼링을 확인합니다.

![Mold → 인프라스트럭쳐 → 가상 라우터 화면](../../assets/images/gui-europa/m48.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

라우터 상세에서 상태, 배치 호스트와 네트워크 연결을 확인합니다. 이중화 구성이라면 활성·대기 상태와 장애 전환 이력을 대조합니다.

## 결과 확인

게스트에서 주소를 다시 확인하고 목적지까지 통신을 검증합니다. 재시작이 필요한 경우 같은 라우터를 사용하는 다른 업무의 영향도 검토합니다.

## 이어서 보기

[네트워크 오퍼링](mold-admin-guide-offerings-network-offerings.md) · [가상머신용 네트워크](mold-admin-guide-network-guest-networks.md)
