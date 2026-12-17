# Glue · CRUSH 맵 { .gui-guide }

복제본이 장애에 함께 영향을 받는 위치에 놓이지 않도록 CRUSH 맵의 배치 계층을 확인합니다.

**화면 경로**　Glue → 클러스터 → CRUSH 맵

## 클러스터와 대상 확인

대상 풀이 사용 중인 CRUSH 규칙과 장애 도메인을 확인합니다. 한 장비 안의 여러 디스크는 호스트 장애에 함께 영향을 받습니다.

![Glue → 클러스터 → CRUSH 맵 화면](../../assets/images/gui-europa/g07.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 구성과 상태 점검

계층을 펼쳐 루트, 호스트와 OSD의 관계를 확인합니다. 설계한 장치 종류와 가중치가 실제 장비에 맞는지 대조합니다.

## 결과 확인

규칙 변경은 데이터 재배치를 일으킬 수 있습니다. 변경 전 여유 공간을 확보하고 변경 뒤에는 PG와 클라이언트 지연이 안정되는지 확인합니다.

## 이어서 보기

[스토리지 풀](glue-admin-guide-pools.md) · [스토리지 디바이스](glue-admin-guide-cluster-osds.md)
