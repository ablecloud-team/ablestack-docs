# Mold · 게스트 OS { .gui-guide }

템플릿의 운영체제에 맞는 기본 장치를 제공하려면 정확한 게스트 OS 유형을 선택해야 합니다.

**화면 경로**　Mold → 구성 → 게스트 OS

## 대상과 작업 범위 확인

먼저 OS 계열과 버전, CPU 아키텍처를 확인합니다. 이미 등록된 유형의 이름이 실제 이미지와 일치하는지 비교합니다.

![Mold → 구성 → 게스트 OS 화면](../../assets/images/gui-europa/m65.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 게스트 OS 추가

게스트 OS 추가에서 카테고리와 표시 이름을 확인하고 제공되는 기본 설정을 검토합니다. 예외 OS를 추가하면 하이퍼바이저의 매핑도 확인합니다.

![게스트 OS 추가 입력 화면](../../assets/images/gui-europa/m65f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

템플릿에서 지정한 OS 유형으로 시험 부팅합니다. 디스크 컨트롤러와 NIC를 게스트가 인식하는지 확인합니다.

## 이어서 보기

[게스트 OS 카테고리들](europa-os-categories.md) · [게스트 OS 매핑](mold-admin-guide-configration-guest-os-hypervisor-mapping.md)
