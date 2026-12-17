# Mold · 이벤트 { .gui-guide }

운영 요청이 끝나지 않았거나 같은 VM이 두 개 보이면 작업을 다시 실행하기 전에 이벤트에서 요청 순서를 확인합니다.

**화면 경로**　Mold → 이벤트

## 대상과 작업 범위 확인

발생 시각과 계정, VM의 고유 ID를 확보합니다. 이벤트의 생성 시각은 브라우저와 서버의 시간대 차이를 고려해 비교합니다.

![Mold → 이벤트 화면](../../assets/images/gui-europa/m34.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

기간과 이벤트 유형으로 범위를 좁히고 대상 자원의 상세 이벤트 탭과 대조합니다. 접수, 실행과 완료를 구분하고 가장 먼저 실패한 작업을 찾습니다.

## 반복되는 작업 찾기

고급 검색을 열고 시간과 계정 등의 조건을 줄여가며 범위를 정합니다. 여러 번 실행한 요청은 각 작업의 접수 시각과 대상 자원을 함께 비교합니다.

![이벤트 검색 조건 선택](../../assets/images/gui-europa/m34search.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

작업이 끝났으면 VM, 볼륨 또는 네트워크 목록에서 실제 상태를 확인합니다. 실패한 경우에는 남은 자원이 있는지 확인하고 동일 요청의 중복 생성을 피합니다.

## 이어서 보기

[경보](mold-admin-guide-infrastructure-alerts.md) · [로그 탐색](../../administration/wall/explore.md)
