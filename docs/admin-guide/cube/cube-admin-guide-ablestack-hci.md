# Cube · ABLESTACK HCI { .gui-guide }

HCI에서는 호스트의 가상화 상태와 분산 스토리지 상태를 함께 확인해야 합니다. 한 노드를 점검하기 전에 남은 노드가 서비스와 데이터 복제를 유지할 수 있는지 판단합니다.

**화면 경로**　Cube → ABLESTACK

## 호스트에서 확인할 내용

상태 새로고침을 누르고 클러스터 요약에서 HCI 스토리지(GLUE)를 선택합니다. 전체 디스크와 작동 중인 디스크 수, 풀 수와 여유 용량을 대조합니다.

![Cube → ABLESTACK 화면](../../assets/images/gui-europa/c08.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 상태와 구성 점검

호스트 클러스터 상태에서 온라인 노드 수, 클러스터 마스터와 CCVM 실행 위치를 확인합니다. 스토리지센터 가상머신 상태를 펼쳐 해당 노드의 SCVM도 확인합니다.

## 클라우드센터 백업 상태 조회

Cube 상단의 **백업·복원**을 선택합니다. 작업에서 백업 상태 조회를 선택하고 해당 환경의 백업 디렉터리와 실제 마운트를 확인합니다. 운영 경로는 설치 구성에 따라 달라집니다.

![클라우드센터 VM의 백업 상태 조회 선택](../../assets/images/gui-europa/cube-backup.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

최근 백업 시각과 완료 여부를 확인합니다. 복원은 현재 관리 데이터가 이전 시점으로 돌아갈 수 있으므로 대상 복구본과 서비스 중단 범위를 확인한 후 별도 정비 절차에서 진행합니다.

### 스토리지센터 가상머신

노드별 SCVM의 전원과 연결 상태를 확인합니다. 장애가 있는 노드에서만 값이 다르면 해당 호스트의 서비스와 네트워크를 점검합니다.

![스토리지센터 가상머신](../../assets/images/gui-europa/cube-scvm.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

호스트는 온라인인데 디스크 수가 예상과 다르면 Glue의 OSD 화면에서 장치 상태를 확인합니다. 복구가 진행 중인 상태에서는 다음 노드의 정비를 시작하지 않습니다.

## 이어서 보기

[ABLESTACK VM](cube-admin-guide-ablestack-vm.md) · [호스트](../glue/glue-admin-guide-cluster-hosts.md)
