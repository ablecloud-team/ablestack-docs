# Mold · 클러스터 { .gui-guide }

VM을 이동할 수 있는 호스트 집합을 정할 때 클러스터의 하이퍼바이저, CPU 아키텍처와 스토리지 접근 조건을 맞춥니다.

**화면 경로**　Mold → 인프라스트럭쳐 → 클러스터

## 대상과 작업 범위 확인

같은 Pod에 속한 호스트들이 사용할 네트워크와 공유 스토리지, 마이그레이션 호환성을 확인합니다.

![Mold → 인프라스트럭쳐 → 클러스터 화면](../../assets/images/gui-europa/m42.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 클러스터 추가

클러스터 추가에서 Zone과 Pod, 클러스터 이름, 하이퍼바이저와 CPU 아키텍처를 선택합니다. 전용 배치나 스토리지 접근 그룹이 필요한 경우 적용 범위를 검토합니다.

![클러스터 추가 입력 화면](../../assets/images/gui-europa/m42f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

상세 화면의 **상세**, **메트릭**, **리소스**, **설정**, **DRS**, **이벤트** 탭에서 대상별 정보를 구분합니다.

![클러스터 상세 탭](../../assets/images/gui-europa/m42d.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

리소스와 메트릭에서 등록된 호스트 수와 가용량을 확인합니다. DRS를 사용하는 경우 자동 이동 정책과 제외 대상을 확인한 후 배치를 허용합니다.

## 이어서 보기

[호스트](mold-admin-guide-infrastructure-hosts.md) · [기본 스토리지](mold-admin-guide-infrastructure-primary-storage.md) · [Affinity 그룹](mold-admin-guide-compute-affinity-group.md)
