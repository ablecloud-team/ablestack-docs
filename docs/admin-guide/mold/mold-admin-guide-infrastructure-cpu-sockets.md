# Mold · CPU 소켓 { .gui-guide }

하드웨어 증설과 사용권 산정에 필요한 CPU 소켓 수를 조회합니다. 가상 CPU 수와 물리 소켓 수를 구분합니다.

**화면 경로**　Mold → 인프라스트럭쳐 → CPU 소켓

## 대상과 작업 범위 확인

대상 Zone과 하이퍼바이저를 선택하고 현재 등록된 호스트를 확인합니다. 정비 중인 호스트가 포함되는 범위도 확인합니다.

![Mold → 인프라스트럭쳐 → CPU 소켓 화면](../../assets/images/gui-europa/m51.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

표시된 물리 소켓 수를 호스트별 하드웨어 정보와 대조합니다. 코어와 스레드 수는 별도의 용량 지표로 기록합니다.

## 결과 확인

차이가 있으면 최근 추가·해제한 장비와 수집 시각을 확인합니다. 실제 사용권 적용 기준은 해당 계약 조건과 대조합니다.

## 이어서 보기

[호스트](mold-admin-guide-infrastructure-hosts.md) · [호스트 장치 정보](../../administration/wall/europa-device.md)
