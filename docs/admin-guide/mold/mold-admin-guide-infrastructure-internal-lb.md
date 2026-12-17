# Mold · 내부 LB { .gui-guide }

같은 업무망에서 여러 VM으로 요청을 분산할 때 내부 부하 분산 장치가 정상적으로 기동했는지 확인합니다.

**화면 경로**　Mold → 인프라스트럭쳐 → 내부 LB

## 대상과 작업 범위 확인

서비스를 사용하는 VPC 계층과 규칙의 수신 주소, 포트, 대상 VM을 확인합니다. 내부 LB 기능을 제공하지 않는 오퍼링에서는 장치가 생성되지 않습니다.

![Mold → 인프라스트럭쳐 → 내부 LB 화면](../../assets/images/gui-europa/m49.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

목록에서 해당 장치의 실행 상태와 배치 호스트를 확인합니다. 연결된 규칙과 대상 VM별 서비스 응답을 대조합니다.

## 결과 확인

허용된 내부 구간에서 수신 주소로 요청해 정상 대상에 분배되는지 확인합니다. 개별 VM의 서비스 장애와 분산 장치 장애를 구분합니다.

## 이어서 보기

[VPC](mold-admin-guide-network-vpc.md) · [계정](mold-admin-guide-accounts.md)
