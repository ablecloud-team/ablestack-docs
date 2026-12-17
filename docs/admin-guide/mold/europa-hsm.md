# Mold · HSM 프로파일 { .gui-guide }

하드웨어 보안 모듈(HSM)에 보관하는 키를 사용하려면 관리 서버가 연결할 장비와 사용 범위를 프로파일에 등록합니다.

**화면 경로**　Mold → 키 관리 → HSM 프로파일

## 대상과 작업 범위 확인

보안 담당자와 제공자, 접근 경로, 승인된 라이브러리와 대상 Zone을 확인합니다. 장비 접근 정보는 화면 자료에 포함하지 않습니다.

![Mold → 키 관리 → HSM 프로파일 화면](../../assets/images/gui-europa/m33.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## HSM 프로파일 추가

HSM 프로파일 추가에서 이름, 프로토콜, 벤더와 소유 범위를 선택합니다. 선택한 프로토콜에서 요구하는 모듈 경로와 장비 연결 설정을 입력합니다.

![HSM 프로파일 추가 입력 화면](../../assets/images/gui-europa/m33f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

프로파일이 KMS 키 생성 화면에 나타나는지 확인합니다. 연동되지 않으면 먼저 장비 연결과 프로파일 권한을 점검하고 사용 중인 프로파일을 변경하지 않습니다.

## 이어서 보기

[KMS 키](europa-kms.md) · [글로벌 설정](mold-admin-guide-configration-global-settings.md)
