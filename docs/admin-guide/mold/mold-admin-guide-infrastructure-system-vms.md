# Mold · 시스템 VM { .gui-guide }

콘솔 연결이나 템플릿 등록이 실패했을 때는 해당 기능을 담당하는 시스템 VM 상태를 확인합니다.

**화면 경로**　Mold → 인프라스트럭쳐 → 시스템 VM

## 대상과 작업 범위 확인

Zone과 유형을 기준으로 콘솔 프록시 VM(CPVM)과 2차 스토리지 VM(SSVM)을 구분합니다. 개별 업무 VM에서만 발생하는지 여러 VM에 공통인지 확인합니다.

![Mold → 인프라스트럭쳐 → 시스템 VM 화면](../../assets/images/gui-europa/m47.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

상세에서 실행 상태와 연결 호스트, 메트릭, 볼륨과 이벤트를 확인합니다. 콘솔 오류는 CPVM의 접근 경로를, 이미지 오류는 SSVM의 원본과 저장소 연결을 점검합니다.

상세 화면의 **상세**, **메트릭**, **볼륨**, **이벤트**, **코멘트** 탭에서 대상별 정보를 구분합니다.

![시스템 VM 상세 탭](../../assets/images/gui-europa/m47d.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

실행 상태를 확인한 다음 실제 콘솔 연결 또는 이미지 조회를 다시 시험합니다. 시스템 VM 재생성은 다른 사용자에게 미칠 영향을 확인한 뒤 진행합니다.

## 이어서 보기

[2차 스토리지](mold-admin-guide-infrastructure-secondary-storage.md) · [ABLESTACK HCI](../cube/cube-admin-guide-ablestack-hci.md)
