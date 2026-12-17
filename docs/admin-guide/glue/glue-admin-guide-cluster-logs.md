# Glue · 로그 { .gui-guide }

클러스터 상태가 바뀐 원인을 찾으려면 장애가 시작되기 직전의 로그부터 확인합니다.

**화면 경로**　Glue → 모니터링 → 로그

## 클러스터와 대상 확인

장애 시각을 기준으로 시간대를 맞추고 대상 호스트와 데몬 이름을 기록합니다. 최근 작업이 장비 교체인지 서비스 변경인지 구분합니다.

![Glue → 모니터링 → 로그 화면](../../assets/images/gui-europa/g25.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 구성과 상태 점검

모니터링의 로그에서 해당 시각의 경고와 오류를 묶어 조회합니다. 같은 내용이 반복되면 최초 발생 시점과 마지막 복구 메시지를 찾습니다.

## 결과 확인

OSD, 모니터와 호스트 화면에서 현재 상태를 대조합니다. 지원 요청에는 필요한 구간만 내보내고 주소와 인증 정보를 가립니다.

## 이어서 보기

[알림](glue-admin-guide-cluster-alerts.md) · [로그 탐색](../../administration/wall/explore.md)
