# Glue · 스토리지 풀 { .gui-guide }

서로 다른 업무가 같은 스토리지를 사용할 때는 풀별로 데이터를 나누고 보호 방식과 용량 한도를 정합니다.

**화면 경로**　Glue → 클러스터 → 스토리지 풀

## 클러스터와 대상 확인

남은 공간과 장애 도메인 수, 사용할 서비스와 복구 중 필요한 여유를 확인합니다. 작은 파일과 VM 디스크처럼 접근 방식이 다르면 풀 구성을 별도로 검토합니다.

![Glue → 클러스터 → 스토리지 풀 화면](../../assets/images/gui-europa/g03.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 생성

생성에서 이름, 데이터 보호 방식과 응용 프로그램을 선택합니다. 복제 방식은 복제 크기와 CRUSH 규칙을, Erasure 방식은 인코딩 조건과 필요한 장애 도메인을 확인합니다. PG 자동 조정과 한도를 검토합니다.

![생성 입력 화면](../../assets/images/gui-europa/g03f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

풀 목록에서 보호 방식과 PG 상태, 사용량을 확인합니다. Mold의 기본 스토리지와 연결하는 경우 정확한 풀 이름과 접근 권한으로 시험 볼륨을 확인합니다.

## 이어서 보기

[기본 스토리지](../mold/mold-admin-guide-infrastructure-primary-storage.md) · [CRUSH 맵](glue-admin-guide-cluster-crush-map.md)
