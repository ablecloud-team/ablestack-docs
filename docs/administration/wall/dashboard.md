# Wall · 사용자 VM 종합·상세 현황 { .gui-guide }

하나의 업무 서비스가 느려질 때는 관련 VM을 먼저 모아 비교한 다음 이상이 있는 VM의 상세 지표로 이동합니다.

**화면 경로**　Wall → 대시보드 목록 → 07. 사용자 가상머신 종합 현황

## 조회 범위 선택

07. 사용자 가상머신 종합 현황에서 실행 상태와 vCPU, 파일 시스템 사용 현황을 비교합니다. 업무 VM의 이름과 내부 식별자는 Mold에서 확인합니다.

![Wall → 대시보드 목록 → 07. 사용자 가상머신 종합 현황 화면](../../assets/images/gui-europa/w06.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 지표와 대상 비교

08. 사용자 가상머신 별 상세 현황에서 같은 VM을 선택합니다. CPU와 메모리, 디스크 및 네트워크의 변화를 같은 구간으로 맞춥니다.

### VM 한 대의 상세 정보

대상과 시간 범위를 다시 확인하고 할당량과 실사용량을 비교합니다.

![VM 한 대의 상세 정보](../../assets/images/gui-europa/w07.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

호스트의 여유 자원과 게스트 측 부하를 비교합니다. 게스트 에이전트가 응답하지 않으면 내부 지표가 비어 있을 수 있으므로 Mold의 에이전트 상태부터 확인합니다.

## 이어서 보기

[자원 사용량 추이 예측](europa-trend.md) · [클러스터·VM 보고서](europa-report.md)
