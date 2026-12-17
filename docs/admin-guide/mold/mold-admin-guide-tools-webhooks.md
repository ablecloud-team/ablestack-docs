# Mold · Webhooks { .gui-guide }

이벤트를 사내 운영 시스템에 전달할 때는 업무에 필요한 범위만 Webhook으로 전송합니다.

**화면 경로**　Mold → 도구 → Webhooks

## 대상과 작업 범위 확인

수신 시스템의 HTTPS 주소와 인증 절차, 처리할 이벤트 범위와 중복 수신 기준을 확인합니다. 시험할 때는 시험 수신 주소를 사용합니다.

![Mold → 도구 → Webhooks 화면](../../assets/images/gui-europa/m72.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## Webhook 생성

Webhook 생성에서 이름, 소유 범위, 페이로드 URL과 활성화 여부를 지정합니다. 검증용 비밀값은 수신 측과 별도 보안 경로로 공유합니다.

![Webhook 생성 입력 화면](../../assets/images/gui-europa/m72f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

해당 범위에서 시험 이벤트가 발생하면 전송 내역의 응답 상태와 수신 시각을 확인합니다. 재전송 전에는 같은 이벤트가 이미 처리됐는지 확인합니다.

## 이어서 보기

[이벤트](mold-admin-guide-events.md) · [경보](mold-admin-guide-infrastructure-alerts.md)
