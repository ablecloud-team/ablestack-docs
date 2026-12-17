# Mold · IPv4 서브넷 { .gui-guide }

라우트 네트워크에 주소를 배정할 때는 상위 대역과 하위 서브넷의 사용 현황을 함께 관리합니다.

**화면 경로**　Mold → 네트워크 → IPv4 서브넷

## 대상과 작업 범위 확인

Zone, 사내 주소 계획과 기존 경로를 확인합니다. 원격지에서 광고하는 대역과 겹치지 않는 범위를 선택합니다.

![Mold → 네트워크 → IPv4 서브넷 화면](../../assets/images/gui-europa/m26.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 라우트 네트워크용 IPv4 서브넷 추가

라우트 네트워크용 IPv4 서브넷 추가에서 상위 서브넷과 할당 방식을 지정합니다. 할당 단위와 예약 범위를 확인한 뒤 등록합니다.

![라우트 네트워크용 IPv4 서브넷 추가 입력 화면](../../assets/images/gui-europa/m26f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

목록의 CIDR과 사용 범위를 확인합니다. 실제 네트워크의 게이트웨이와 라우팅 장비의 경로까지 일치하는지 점검합니다.
