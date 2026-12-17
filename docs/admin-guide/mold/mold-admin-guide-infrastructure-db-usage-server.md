# Mold · DB/Usage 서버 { .gui-guide }

관리 화면 응답이 늦거나 사용량 집계가 지연되면 데이터베이스와 사용량 처리 서비스의 상태를 확인합니다.

**화면 경로**　Mold → 인프라스트럭쳐 → DB/Usage 서버

## 대상과 작업 범위 확인

지연이 시작된 시각과 요청 종류를 기록합니다. 운영 중인 관리 서버 수와 사용량 수집 사용 여부를 확인합니다.

![Mold → 인프라스트럭쳐 → DB/Usage 서버 화면](../../assets/images/gui-europa/m52.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

DB/Usage 서버에서 사용 가능한 연결·부하·처리 지표와 갱신 시각을 확인합니다. 관리 서버의 이벤트와 Wall 로그를 같은 시간대로 맞춰 비교합니다.

## 결과 확인

집계 주기가 지난 후에도 값이 갱신되지 않으면 영향 범위를 기록해 담당자에게 전달합니다. 데이터가 없는 상태를 사용량 0으로 계산하지 않습니다.

## 이어서 보기

[사용량](mold-admin-guide-tools-usage.md) · [관리 서버](mold-admin-guide-infrastructure-management-server.md)
