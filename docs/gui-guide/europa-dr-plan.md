# Mold · DR 계획 { .gui-guide }

주 센터의 장애가 발생했을 때 복구할 업무와 부팅 순서를 DR 계획으로 관리합니다. 연결할 두 사이트의 구성과 용량이 먼저 준비되어야 합니다.

**화면 경로**　Mold → 재해복구 → DR 계획

## 대상과 작업 범위 확인

원본과 대상 방향, 보호할 VM의 디스크 구성과 대상 저장소·네트워크를 대조합니다. 복구 검증에 사용할 격리 네트워크와 원본 쓰기 차단 절차를 사전에 정합니다.

![DR 계획 목록](../assets/images/gui-europa/plus-dr-plan.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## DR 계획 추가

DR 계획 추가에서 두 사이트와 보호 범위를 선택합니다. 대상의 호스트와 네트워크, 저장소 매핑 및 동기화 조건을 검토합니다. 초기 동기화가 끝나면 계획의 상태와 마지막 복구 지점을 확인합니다.

![DR 계획 추가 입력 화면](../assets/images/gui-europa/extra-dr-plan.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 전환과 원복 구분

| 단계 | 작업을 계속할 기준 |
| --- | --- |
| 최초 동기화 | 대상 공간, 초기 복제 완료와 첫 복구 지점을 확인했습니다. |
| 증분 동기화 | 마지막 동기화 시각과 예상 데이터 손실 범위를 확인했습니다. |
| 시험 전환 | 격리된 망에서 부팅과 업무 검증을 마치고 시험 자원을 정리했습니다. |
| 실제 전환 | 원본을 격리하고 대상에서 서비스와 데이터의 일관성을 확인했습니다. |
| 원복 | 변경분의 역방향 동기화와 복귀 승인, 원본의 재기동 조건을 확인했습니다. |

[복구 계획 생성](../video-guide/protection.md?v=dr-01) · [증분 동기화](../video-guide/protection.md?v=dr-02) · [장애 조치](../video-guide/protection.md?v=dr-03) · [원복](../video-guide/protection.md?v=dr-04)

## 결과 확인

시험 전환 결과와 실제 전환 결과를 구분합니다. 중단된 작업이 있을 때는 미정리 자원에서 원래 작업과 소유자를 확인한 뒤 정리 여부를 결정합니다.

## 이어서 보기

[DR 사이트](../admin-guide/mold/mold-admin-guide-infrastructure-dr-cluster.md) · [백업](../admin-guide/mold/mold-admin-guide-storage-backup.md) · [FT 장애보호](../admin-guide/mold/europa-fault-tolerance.md)
