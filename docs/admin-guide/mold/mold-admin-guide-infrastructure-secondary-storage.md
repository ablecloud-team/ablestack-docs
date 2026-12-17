# Mold · 2차 스토리지 { .gui-guide }

템플릿이나 ISO 등록이 완료되지 않을 때는 내려받는 경로와 보관 장소인 2차 스토리지부터 확인합니다.

**화면 경로**　Mold → 인프라스트럭쳐 → 2차 스토리지

## 대상과 작업 범위 확인

대상 Zone, 이미지 저장소의 제공자, 서버와 경로를 확인합니다. 2차 스토리지 VM이 원본 위치와 저장소에 모두 접근할 수 있어야 합니다.

![Mold → 인프라스트럭쳐 → 2차 스토리지 화면](../../assets/images/gui-europa/m45.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 2차 스토리지 추가

2차 스토리지 추가에서 이름, 제공자와 위치를 입력합니다. 여러 저장소가 있으면 선택 규칙과 스테이징 스토리지 구성을 함께 확인합니다.

![2차 스토리지 추가 입력 화면](../../assets/images/gui-europa/m45f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

상세 화면의 **상세**, **설정**, **브라우저**, **이벤트**, **코멘트** 탭에서 대상별 정보를 구분합니다.

![2차 스토리지 상세 탭](../../assets/images/gui-europa/m45d.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

이미지 목록에서 대상 Zone의 준비 상태를 확인합니다. 저장소 변경 전에는 템플릿과 스냅샷을 비롯한 참조 데이터의 복사 상태를 확인합니다.

## 이어서 보기

[시스템 VM](mold-admin-guide-infrastructure-system-vms.md) · [템플릿](mold-admin-guide-image-template.md)
