# Mold · Zone { .gui-guide }

Zone은 VM 배치에 사용할 컴퓨트와 네트워크, 저장소를 묶는 관리 범위입니다. 새 데이터센터를 등록하기 전에 기존 Zone에서 처리할 수 있는 확장인지 판단합니다.

**화면 경로**　Mold → 인프라스트럭쳐 → Zone

## 대상과 작업 범위 확인

관리망과 게스트망, 시스템 VM용 IP, DNS, 하이퍼바이저와 저장소 설계를 확정합니다. 실제 인프라를 바꾸는 작업이므로 정비 승인을 받습니다.

![Mold → 인프라스트럭쳐 → Zone 화면](../../assets/images/gui-europa/m40.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## Zone 추가

Zone 추가에서 유형과 기본 정보를 선택하고 물리 네트워크에 트래픽 유형을 배정합니다. Pod와 클러스터, 호스트, 스토리지 등록을 진행하며 각 단계의 주소 범위를 검토합니다.

![Zone 추가 입력 화면](../../assets/images/gui-europa/m40f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

상세 화면의 **상세**, **물리 네트워크**, **IPv4 서브넷**, **AS 번호**, **BGP 피어**, **시스템 VM** 탭에서 대상별 정보를 구분합니다.

![Zone 상세 탭](../../assets/images/gui-europa/m40d.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

등록 결과에서 할당 상태와 연결된 자원을 확인합니다. 시스템 VM과 네트워크가 준비된 후 전용 시험 VM 한 대로 배치를 검증합니다.

## 이어서 보기

[Pod](mold-admin-guide-infrastructure-pods.md) · [클러스터](mold-admin-guide-infrastructure-clusters.md) · [네트워크 오퍼링](mold-admin-guide-offerings-network-offerings.md)
