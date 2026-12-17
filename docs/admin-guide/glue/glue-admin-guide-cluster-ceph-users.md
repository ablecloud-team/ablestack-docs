# Glue · Glue 사용자 { .gui-guide }

블록이나 파일 서비스의 클라이언트를 등록할 때는 사용할 풀과 경로에 필요한 권한만 가진 Glue 사용자를 준비합니다.

**화면 경로**　Glue → 관리 → Glue 사용자

## 클러스터와 대상 확인

클라이언트의 역할과 대상 풀을 정합니다. 대시보드 로그인 계정과 오브젝트 사용자의 권한은 별도로 관리합니다.

![Glue → 관리 → Glue 사용자 화면](../../assets/images/gui-europa/g29.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 생성

Glue 사용자에서 사용자 엔터티와 권한을 지정합니다. 모니터와 OSD 등 대상별로 작업 범위를 제한하고 인증 키는 별도 보관소에 전달합니다.

![생성 입력 화면](../../assets/images/gui-europa/g29f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

승인한 풀에서 필요한 작업이 가능하고 다른 풀은 제한되는지 검사합니다. 기존 키 회수 전에는 해당 키를 사용하는 연결을 확인합니다.

## 이어서 보기

[이미지](glue-admin-guide-block-images.md) · [파일 시스템](glue-admin-guide-file-systems.md)
