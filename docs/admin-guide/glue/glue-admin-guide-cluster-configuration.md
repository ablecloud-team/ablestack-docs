# Glue · 설정 { .gui-guide }

클러스터 전체에 적용되는 설정과 특정 데몬에만 적용되는 값을 구별해 관리합니다.

**화면 경로**　Glue → 관리 → 설정

## 클러스터와 대상 확인

설정 이름으로 검색하고 대상 서비스와 현재 유효값을 기록합니다. 기존에 개별 데몬 값이 공통값을 덮어쓰는지 확인합니다.

![Glue → 관리 → 설정 화면](../../assets/images/gui-europa/g31.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 구성과 상태 점검

적용 범위를 결정한 후 편집에서 값을 입력합니다. 즉시 적용되는 항목과 서비스 재시작이 필요한 항목을 구분해 작업 시간을 정합니다.

## 결과 확인

변경한 범위에서 값을 다시 읽고 이전 지표와 비교합니다. 기대한 효과가 없으면 다른 범위의 우선순위를 점검한 후 필요한 경우 이전 값으로 복구합니다.

## 이어서 보기

[매니저 모듈](glue-admin-guide-cluster-manager-modules.md) · [서비스](glue-admin-guide-cluster-services.md)
