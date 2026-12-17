# Mold · OAuth 구성 { .gui-guide }

사내 인증 제공자를 사용하는 조직은 OAuth 구성에서 로그인 요청과 반환 경로를 연결합니다.

**화면 경로**　Mold → 구성 → OAuth 구성

## 대상과 작업 범위 확인

인증 제공자에 등록할 Mold의 실제 HTTPS 주소와 리디렉션 URI를 준비합니다. 기존 로컬 관리자 세션을 유지합니다.

![Mold → 구성 → OAuth 구성 화면](../../assets/images/gui-europa/m62.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## OAuth 등록

OAuth 등록에서 제공자와 설명을 확인하고 클라이언트 ID, 등록한 반환 URI와 필요한 범위를 지정합니다. 비밀 키는 승인된 보관소에서 입력합니다.

![OAuth 등록 입력 화면](../../assets/images/gui-europa/m62f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

별도 세션에서 로그인과 로그아웃을 확인합니다. 접속이 반복되면 대소문자, 포트, 경로 끝의 슬래시까지 비교합니다.

## 이어서 보기

[계정](mold-admin-guide-accounts.md) · [역할](mold-admin-guide-roles.md)
