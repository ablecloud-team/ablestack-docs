# Glue · 스토리지 디바이스 { .gui-guide }

스토리지 디바이스(OSD)는 실제 디스크에 데이터를 저장합니다. 장애가 의심될 때는 데몬이 동작하는지와 데이터 배치에 참여하는지를 구분합니다.

**화면 경로**　Glue → 클러스터 → 스토리지 디바이스

!!! warning "작업 전 확인"
    사용 중인 OSD를 제거하거나 손실로 표시하면 데이터를 복구하지 못할 수 있습니다. 대상 장치와 다른 복제본을 먼저 확인합니다.

## 클러스터와 대상 확인

호스트와 OSD 번호로 범위를 좁히고 동작 상태, 배치 참여 여부, 사용률과 읽기·쓰기 지표를 확인합니다. 장치를 뽑기 전에는 물리 디스크의 일련번호와 슬롯을 대조합니다.

![Glue → 클러스터 → 스토리지 디바이스 화면](../../assets/images/gui-europa/g05.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 생성

용량을 추가할 때는 생성에서 배치 전략과 대상 장치를 확인합니다. 선택된 모든 장치가 신규 장치인지, 암호화와 성능 구성이 설계와 일치하는지 확인한 뒤 진행합니다.

![생성 입력 화면](../../assets/images/gui-europa/g05f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

생성 후 데몬 가동과 배치 참여, PG 안정화를 확인합니다. 장애 디스크 교체 중에는 복제 수준과 남은 용량을 확인하기 전 다른 OSD를 제외하거나 파기하지 않습니다.

## 이어서 보기

[물리 디스크](glue-admin-guide-cluster-physical-disks.md) · [스토리지 풀](glue-admin-guide-pools.md) · [클러스터 개요](glue-admin-guide-dashboard.md)
