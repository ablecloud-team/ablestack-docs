# Wall · 로그 탐색 { .gui-guide }

같은 시간에 발생한 오류 중 어떤 서비스에서 먼저 이상이 생겼는지 찾습니다.

**화면 경로**　Wall → 대시보드 목록 → 11. 종합 로그 현황

## 조회 범위 선택

11. 종합 로그 현황에서 장애 신고 직전부터 복구 직후까지 조회 기간을 지정합니다. 총 에러와 경고 로그가 늘어난 구간을 찾습니다.

![Wall → 대시보드 목록 → 11. 종합 로그 현황 화면](../../assets/images/gui-europa/w10.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 지표와 대상 비교

호스트와 서비스 항목을 기준으로 좁히고 반복 메시지의 최초·최종 시각을 기록합니다. 로그가 끊겼으면 수집기의 상태도 확인합니다.

## 결과 확인

Mold 이벤트와 Cube 기록에서 같은 시점의 작업을 확인합니다. 다른 담당자에게 전달할 때는 필요한 구간만 승인된 방식으로 공유합니다.

## 이어서 보기

[이벤트](../../admin-guide/mold/mold-admin-guide-events.md) · [기록](../../admin-guide/cube/cube-admin-guide-record.md)
