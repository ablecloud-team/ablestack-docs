# Mold · LDAP 구성 { .gui-guide }

사내 디렉터리 계정으로 Mold에 로그인하려면 관리 서버와 LDAP 서버 사이의 연결과 도메인 매핑을 준비합니다.

**화면 경로**　Mold → 구성 → LDAP 구성

## 대상과 작업 범위 확인

로컬 관리자 접속 경로를 유지하고 디렉터리 주소, 포트, 검색 기준과 TLS 신뢰 체인을 확인합니다.

![Mold → 구성 → LDAP 구성 화면](../../assets/images/gui-europa/m61.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## LDAP 서버 추가

LDAP 서버 추가에서 호스트와 포트, 적용 범위를 지정합니다. 조직별 도메인 매핑과 검색 범위는 시험 계정으로 확인한 후 확장합니다.

![LDAP 서버 추가 입력 화면](../../assets/images/gui-europa/m61f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

새 브라우저 세션에서 로그인해 의도한 역할과 도메인으로만 접근되는지 확인합니다. 인증에 실패하면 이름 해석과 서버 인증서, 검색 기준을 대조합니다.

## 동영상으로 따라 하기

- [LDAP 구성과 사용자 로그인 검증](../../video-guide/access.md?v=ac-04)

## 이어서 보기

[도메인](mold-admin-guide-domains.md) · [계정](mold-admin-guide-accounts.md)
