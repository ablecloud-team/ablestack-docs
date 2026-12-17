# Wall · 넷다이브 { .gui-guide }

네트워크 장애의 범위를 좁힐 때 Wall의 트래픽 지표와 넷다이브의 연결 정보를 함께 확인합니다.

**화면 경로**　Wall → 넷다이브

## 조회 범위 선택

대상 VM의 호스트와 NIC, 발생 시각을 Mold에서 확인합니다. 넷다이브는 별도 접속 주소를 사용하므로 관리 PC에서 해당 서비스 이름과 인증서가 유효해야 합니다.

![Wall → 넷다이브 화면](../../assets/images/gui-europa/w16.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 지표와 대상 비교

Wall 상단의 넷다이브를 선택합니다. 화면이 열리면 조회 가능한 호스트와 인터페이스의 연결 관계를 확인하고 문제가 있는 경로를 좁힙니다.

## 결과 확인

관측한 경로를 Cube의 브리지 구성 및 Mold의 NIC와 비교합니다. 경로가 비어 있으면 수집 대상과 분석 서비스 상태를 확인합니다.

## 이어서 보기

[가상머신용 네트워크](../../admin-guide/mold/mold-admin-guide-network-guest-networks.md) · [네트워킹](../../admin-guide/cube/cube-admin-guide-networking.md)
