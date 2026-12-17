# Mold · DNS 서버 { .gui-guide }

Mold에서 이름 해석을 관리할 때는 영역을 생성하기 전에 연동할 DNS 제공자를 등록합니다.

**화면 경로**　Mold → 네트워크 → DNS 서버

## 대상과 작업 범위 확인

관리 서버에서 제공자의 API 주소와 인증서 체인에 접근할 수 있는지 확인합니다. 키에는 관리할 영역에 필요한 권한만 부여합니다.

![Mold → 네트워크 → DNS 서버 화면](../../assets/images/gui-europa/m28.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## DNS 서버 추가

DNS 서버 추가에서 이름과 URL, 제공자와 포트를 입력합니다. 제공자별 서버 ID와 인증값은 승인된 보관소에서 가져옵니다.

![DNS 서버 추가 입력 화면](../../assets/images/gui-europa/m28f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

연결한 서버가 영역 생성 화면에서 선택되는지 확인합니다. 등록 이후에도 영역이 보이지 않으면 API 접근 범위와 서버 식별자를 대조합니다.

## 이어서 보기

[DNS 영역](europa-dns-zone.md) · [요약](mold-admin-guide-infrastructure-summary.md)
