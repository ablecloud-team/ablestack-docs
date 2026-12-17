# Cube · ABLESTACK VM { .gui-guide }

공유 스토리지를 쓰는 서버 가상화 환경에서는 GFS2에 참여하는 노드와 클라우드센터 가상머신의 실행 위치를 확인합니다.

**화면 경로**　Cube → ABLESTACK

## 호스트에서 확인할 내용

스토리지센터 클러스터 상태에서 VM 스토리지(GFS2)를 선택합니다. 여러 저장 방식이 함께 보인다면 해당 업무 VM이 사용하는 저장 방식을 먼저 확인합니다.

![Cube → ABLESTACK 화면](../../assets/images/gui-europa/cube-gfs.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 상태와 구성 점검

호스트 클러스터에서 노드별 참여 상태와 마스터를 대조하고, 클라우드센터 가상머신 상태에서 CCVM의 실행 여부를 확인합니다.

## 공유 스토리지 확인 순서

| 항목 | 정상 여부를 확인하는 이유 |
| --- | --- |
| 펜스 장치 | 장애 노드가 공유 디스크에 계속 쓰지 않도록 격리할 경로가 필요합니다. |
| 잠금 장치 | 여러 참여 노드 사이에 파일 시스템 잠금이 유지되어야 합니다. |
| GFS2 마운트 | 대상 노드에서 실제로 마운트된 수와 위치가 설계와 같아야 합니다. |
| 외부 스토리지 연결 | 다중 경로의 일부만 끊겨도 서비스가 계속 동작할 수 있으므로 경로별 상태를 함께 확인합니다. |

경로가 하나라도 불안정하면 남은 경로를 끊을 수 있는 정비를 보류합니다. 공유 디스크를 단일 호스트의 로컬 디스크처럼 초기화하지 않습니다.

### 클라우드센터 가상머신

관리 서비스의 위치와 실행 상태를 확인한 뒤 Mold 로그인과 호스트 연결을 확인합니다.

![클라우드센터 가상머신](../../assets/images/gui-europa/cube-ccvm.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

Mold의 기본 스토리지에서 같은 풀의 연결 상태를 확인합니다. 일부 호스트에서만 공유 영역이 보이지 않으면 해당 노드의 저장소 연결부터 점검합니다.

## 이어서 보기

[ABLESTACK HCI](cube-admin-guide-ablestack-hci.md) · [호스트](../mold/mold-admin-guide-infrastructure-hosts.md)
