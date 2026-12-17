# Mold · 요약 { .gui-guide }

전산실 전체 현황에서 어느 인프라 구성요소를 먼저 점검할지 결정합니다. 호스트 수가 정상이어도 저장소 연결이나 시스템 VM에 문제가 있을 수 있습니다.

**화면 경로**　Mold → 인프라스트럭쳐 → 요약

## 대상과 작업 범위 확인

인프라스트럭쳐의 요약에서 Zone, 클러스터, 호스트와 스토리지 수를 확인합니다. 실제 장비 현황과 다른 항목부터 상세 목록을 엽니다.

![Mold → 인프라스트럭쳐 → 요약 화면](../../assets/images/gui-europa/m39.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

호스트가 누락됐으면 Zone에서 Pod와 클러스터를 따라가며 마지막으로 연결되는 범위를 확인합니다. 랙을 관리하는 환경에서는 장비 위치와 연결 관계를 대조합니다.

## 결과 확인

목록에서 확인한 이상을 경보와 이벤트의 발생 시각에 연결합니다. 관리 서버 자체의 장애와 특정 호스트의 장애를 분리해 담당자에게 전달합니다.

## 이어서 보기

[Zone](mold-admin-guide-infrastructure-zones.md) · [ABLESTACK 시스템점검](../../administration/system-check.md)
