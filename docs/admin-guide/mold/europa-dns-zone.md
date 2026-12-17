# Mold · DNS 영역 { .gui-guide }

사내 업무용 도메인을 관리하려면 먼저 레코드를 관리할 DNS 서버와 해당 영역의 책임 범위를 정합니다.

**화면 경로**　Mold → 네트워크 → DNS 영역

## 대상과 작업 범위 확인

기존 DNS의 위임 관계와 도메인 이름을 확인합니다. 다른 관리자가 사용하는 영역을 중복 생성하지 않습니다.

![Mold → 네트워크 → DNS 영역 화면](../../assets/images/gui-europa/m27.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## DNS 영역 생성

DNS 영역 생성에서 연동 서버, 영역 이름과 유형을 선택합니다. 기존 영역을 연결하는 경우에는 원본의 레코드와 권한을 먼저 확인합니다.

![DNS 영역 생성 입력 화면](../../assets/images/gui-europa/m27f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

업무망에서 등록한 이름이 의도한 주소로 해석되는지 확인합니다. 이전 주소가 남아 있으면 레코드의 캐시 유지 시간을 함께 확인합니다.

## 이어서 보기

[DNS 서버](europa-dns-server.md) · [가상머신용 네트워크](mold-admin-guide-network-guest-networks.md)
