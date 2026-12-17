# Mold · 오토스케일 VM 그룹 { .gui-guide }

웹 요청이 몰리는 시간대에만 VM을 늘리고 싶다면 부하 분산 대상과 증감 기준을 하나의 그룹에 연결합니다.

**화면 경로**　Mold → 컴퓨트 → 오토스케일 VM 그룹

## 대상과 작업 범위 확인

대상 네트워크의 부하 분산 제공 여부와 준비된 템플릿, 자원 한도를 확인합니다. 개별 VM이 사라져도 세션과 업무 데이터가 유지되는 구조인지 검토합니다.

![Mold → 컴퓨트 → 오토스케일 VM 그룹 화면](../../assets/images/gui-europa/m04.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 새 오토스케일 VM 그룹

새 오토스케일 VM 그룹에서 이미지와 컴퓨트, 스토리지, 네트워크와 부하 분산 규칙을 연결합니다. 최소·최대 대수와 확장·축소 조건을 분리하고 초기화가 끝날 시간을 확보합니다.

![새 오토스케일 VM 그룹 입력 화면](../../assets/images/gui-europa/m04f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

시험 트래픽으로 대수가 늘 때 새 VM이 부하 분산에 편입되는지 확인합니다. 부하가 내려가면 연결을 처리한 뒤 지정한 최소 대수까지 줄어드는지 살펴봅니다.

## 동영상으로 따라 하기

- [오토스케일 VM 그룹과 확장 정책](../../video-guide/compute.md?v=sv-01)

## 이어서 보기

[컴퓨트 오퍼링](mold-admin-guide-offerings-compute-offerings.md) · [네트워크 오퍼링](mold-admin-guide-offerings-network-offerings.md)
