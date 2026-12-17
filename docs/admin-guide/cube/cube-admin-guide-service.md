# Cube · 서비스 { .gui-guide }

Mold에서 호스트가 응답하지 않을 때 Cube의 서비스 화면으로 관리 에이전트의 실제 동작 상태를 확인합니다.

**화면 경로**　Cube → 서비스

## 호스트에서 확인할 내용

대상 호스트를 선택한 후 이름 또는 설명 필터에 `mold-agent`를 입력합니다. 시스템 서비스와 사용자 서비스를 구분합니다.

![Cube → 서비스 화면](../../assets/images/gui-europa/c07.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 상태와 구성 점검

서비스 상세의 현재 실행 상태, 시작 설정과 최근 로그를 확인합니다. 자동 시작 설정이 켜져 있어도 현재 서비스는 중지되어 있을 수 있습니다.

### 관리 에이전트 찾기

서비스 이름 필터로 관리 에이전트만 남기면 다른 서비스의 재시작을 피할 수 있습니다.

![관리 에이전트 찾기](../../assets/images/gui-europa/cube-agent.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

복구 작업이 필요한 경우 진행 중인 배포와 이전을 먼저 확인합니다. 복구 후에는 이 화면의 실행 상태와 Mold의 호스트 연결 상태가 모두 회복되는지 확인합니다.

## 이어서 보기

[호스트](../mold/mold-admin-guide-infrastructure-hosts.md) · [기록](cube-admin-guide-record.md)
