# Cube · 기록 { .gui-guide }

같은 시각에 발생한 서비스와 장치의 기록을 모아 장애가 시작된 순서를 찾습니다.

**화면 경로**　Cube → 기록

## 호스트에서 확인할 내용

문제를 처음 확인한 시각을 포함하도록 조회 기간을 정합니다. 호스트와 Wall에서 사용하는 시간대가 같은지 확인합니다.

![Cube → 기록 화면](../../assets/images/gui-europa/c01.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 상태와 구성 점검

우선순위를 오류 이상으로 좁히고 식별자에서 해당 서비스를 선택합니다. 장애 직전 상황이 보이지 않으면 우선순위를 한 단계씩 넓힙니다.

## 결과 확인

일시정지한 상태에서 최초 오류와 직후의 복구 메시지를 비교합니다. 발생 시각과 서비스 이름을 기록한 뒤 실시간 조회를 재개합니다.

## 이어서 보기

[서비스](cube-admin-guide-service.md) · [로그 탐색](../../administration/wall/explore.md)
