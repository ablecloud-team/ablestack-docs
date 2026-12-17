# Mold · Pod { .gui-guide }

같은 Zone 안에서 호스트의 관리 주소 범위와 시스템용 예약 주소를 구분하려면 Pod 구성을 확인합니다.

**화면 경로**　Mold → 인프라스트럭쳐 → Pod

## 대상과 작업 범위 확인

대상 Zone과 서브넷을 선택합니다. 게이트웨이, 넷마스크와 예약된 시스템 IP 범위가 기존 장비의 고정 주소나 DHCP 범위와 겹치지 않는지 확인합니다.

![Mold → 인프라스트럭쳐 → Pod 화면](../../assets/images/gui-europa/m41.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## Pod 추가

Pod 추가에서 이름과 주소 정보를 입력합니다. 하나의 주소만 입력하는 경우에도 최종 할당 범위를 확인하고 등록합니다.

![Pod 추가 입력 화면](../../assets/images/gui-europa/m41f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

상세 화면의 **상세**, **리소스**, **이벤트**, **코멘트** 탭에서 대상별 정보를 구분합니다.

![Pod 상세 탭](../../assets/images/gui-europa/m41d.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

Pod 상세의 리소스에서 하위 클러스터를 확인합니다. 시스템 VM의 관리 주소가 부족하면 예약 범위의 사용량을 점검합니다.

## 이어서 보기

[Zone](mold-admin-guide-infrastructure-zones.md) · [클러스터](mold-admin-guide-infrastructure-clusters.md)
