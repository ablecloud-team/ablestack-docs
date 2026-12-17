# ABLESTACK 시스템점검 { .gui-guide }

정기 점검에서는 현재 상태와 최근 정상 상태의 차이를 찾습니다. 장애가 의심되면 같은 시간 범위에서 호스트와 스토리지, VM 상태를 비교합니다.

**화면 경로**　Wall → Mold → Cube · Glue

## 시작 전 확인

Wall에서 기준 시간과 점검할 Zone을 정합니다. 정상 노드 수와 계획된 정비 내역을 대조하고 보고서에 점검 시각을 남깁니다.

![Wall → Mold → Cube · Glue 화면](../assets/images/gui-europa/w11.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 점검 순서

Mold의 인프라스트럭쳐에서 호스트와 시스템 VM을 확인한 뒤 Cube와 Glue에서 실제 서비스와 장치 상태를 확인합니다.

## 정기 점검표

장애 원인을 좁히려면 관리 화면의 합계와 실제 장비별 상태를 같은 시간에 비교합니다. 아래에서 이상이 발견되면 해당 계층의 상세 화면을 먼저 확인합니다.

| 확인 대상 | 화면과 관측 내용 | 추가 확인이 필요한 경우 |
| --- | --- | --- |
| 장비와 전원 | Wall의 장치 정보, 장비 표시등과 원격 콘솔에서 전원·팬·온도를 대조합니다. | 센서 경고, 전원 이중화 이상 |
| 호스트와 Cell | Cube의 개요·기록·서비스에서 메모리, 파일 시스템, 관리 에이전트를 확인합니다. | 호스트 시간 차이, 서비스 중단, 루트 영역 부족 |
| 클러스터 | Cube의 ABLESTACK에서 온라인 노드 수, 마스터와 센터 VM 위치를 기록합니다. | 노드 이탈, 중복 실행 의심 |
| Glue | 모니터의 합의 상태, OSD 가동·참여 수, 풀 용량과 PG 상태를 대조합니다. | 복구 지연, 용량 경고, 네트워크 손실 |
| Mold | 관리 서버·Zone·시스템 VM·기본 및 2차 스토리지 상태를 확인합니다. | 접속 실패, 배치 제한, 이미지 등록 지연 |
| 업무 VM | 상세·메트릭과 콘솔을 열고 업무 담당자가 서비스 요청을 시험합니다. | 데이터 불일치, 응답 지연, 내부 정보 미수집 |

![호스트 클러스터의 역할과 노드 참여 상태](../assets/images/gui-europa/cube-nodes.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

로그와 진단 보고서가 필요하면 재시작 전에 수집합니다. 시간 동기화나 관리망에 문제가 있으면 여러 제품의 이벤트 순서가 다르게 보일 수 있습니다.

### 호스트와 시스템 VM

호스트는 관리 서버 연결과 배치 가능 상태를 구분합니다. 시스템 VM의 실행 상태와 에이전트 상태를 함께 확인합니다.

![호스트와 시스템 VM](../assets/images/gui-europa/m47.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 저장소와 복구 상태

용량, 모니터와 스토리지 디바이스 상태를 확인합니다. 복구가 진행 중이면 다음 변경을 미뤄야 하는지 판단합니다.

![저장소와 복구 상태](../assets/images/gui-europa/g00.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

이상이 있으면 최초 발생 시각, 대상과 영향 범위, 확인한 화면, 다음 담당자를 남깁니다. 정비나 재기동이 필요한 경우 운영 승인 절차로 전환합니다.

## 이어서 보기

[ABLESTACK HCI 재기동 절차](system-restart-hci.md) · [ABLESTACK VM 재기동 절차](system-restart-vm.md)
