# Wall · 경고와 세부 지표 { .gui-guide }

여러 경고가 동시에 발생했을 때는 영향을 받은 자원과 가장 먼저 발생한 경고를 찾습니다.

**화면 경로**　Wall → 대시보드 목록 → 21. 종합 Alert 대시보드

## 조회 범위 선택

21. 종합 Alert 대시보드에서 전체 경고와 호스트, 스토리지센터 등 대상별 목록을 확인합니다. 발생 시각과 현재 상태를 기록합니다.

![Wall → 대시보드 목록 → 21. 종합 Alert 대시보드 화면](../../assets/images/gui-europa/w12.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 지표와 대상 비교

22. 세부 Alert 대시보드에서 CPU, 메모리 또는 네트워크 등 관련 지표를 확인합니다. 경보가 발생한 시점과 임계치에 도달한 시점을 비교합니다.

### 지표별 발생 구간

경고가 반복되는 자원과 임계치에 도달한 구간을 비교합니다.

![지표별 발생 구간](../../assets/images/gui-europa/w13.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

현재 장애가 사라졌는지와 규칙이 해제됐는지를 따로 확인합니다. 규칙을 변경하기 전에 해당 규칙의 소유 서비스와 알림 수신자를 확인합니다.

## 이어서 보기

[경보](../../admin-guide/mold/mold-admin-guide-infrastructure-alerts.md) · [경보 규칙](../../admin-guide/mold/europa-alert-rules.md)
