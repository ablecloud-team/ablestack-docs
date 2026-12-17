# Mold · KMS 키 { .gui-guide }

암호화를 사용하는 부서가 어느 키를 사용할 수 있는지 KMS 키 화면에서 관리합니다. 키를 사용할 수 없으면 연결된 볼륨을 열지 못할 수 있습니다.

**화면 경로**　Mold → 키 관리 → KMS 키

## 대상과 작업 범위 확인

키 소유 범위와 Zone, 키 관리 권한을 확인합니다. 보안 장비를 사용할 경우 먼저 HSM 프로파일과 연결 상태를 확인합니다.

![Mold → 키 관리 → KMS 키 화면](../../assets/images/gui-europa/m32.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## KMS 키 생성

KMS 키 생성에서 이름과 설명을 입력하고 도메인·계정 또는 프로젝트, HSM 프로파일과 키 규격을 지정합니다. 이름에는 용도와 교체 주기를 알아볼 수 있는 표현을 사용합니다.

![KMS 키 생성 입력 화면](../../assets/images/gui-europa/m32f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

승인된 대상에서 키를 선택할 수 있는지 확인합니다. 교체하거나 폐기할 때는 기존 볼륨과 복구본이 어느 키에 의존하는지 먼저 확인합니다.

## 이어서 보기

[HSM 프로파일](europa-hsm.md) · [볼륨](mold-admin-guide-storage-volume.md)
