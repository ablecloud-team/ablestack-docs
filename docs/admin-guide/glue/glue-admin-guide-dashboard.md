# Glue · 클러스터 개요 { .gui-guide }

업무 VM에서 디스크 지연이 보고되면 먼저 Glue가 보여 주는 대상 클러스터와 조회 시각을 확인합니다. 서로 다른 클러스터의 지표를 비교하지 않도록 합니다.

**화면 경로**　Glue → 개요

## 클러스터와 대상 확인

개요에서 클러스터 상태, 호스트 수와 모니터·매니저 수를 확인합니다. 호스트 장애가 있으면 스토리지 디바이스 상태도 함께 살펴봅니다.

![Glue → 개요 화면](../../assets/images/gui-europa/g00.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 구성과 상태 점검

전체 용량과 사용량, 클라이언트 읽기·쓰기 추이를 같은 시간 구간으로 맞춥니다. 데이터 배치 단위인 PG의 상태에서 복구나 재배치가 진행 중인지 확인합니다.

## 결과 확인

여러 VM이 동시에 느려졌다면 해당 시각의 풀과 OSD 지표를 비교합니다. 하나의 VM에서만 발생했다면 Mold의 볼륨과 게스트 상태까지 확인합니다.

## 이어서 보기

[스토리지 디바이스](glue-admin-guide-cluster-osds.md) · [스토리지 풀](glue-admin-guide-pools.md) · [모니터](glue-admin-guide-cluster-monitors.md)
