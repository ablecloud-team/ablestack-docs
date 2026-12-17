# Mold · CNI 구성 { .gui-guide }

Kubernetes 클러스터에서 사용할 Pod 네트워크 구성을 CNI 구성에 등록합니다. 클러스터가 사용할 Pod 대역은 사내 서버와 관리망 대역을 피해 설계합니다.

**화면 경로**　Mold → 컴퓨트 → CNI 구성

## 대상과 작업 범위 확인

대상 버전에서 사용할 수 있는 플러그인, 설정 원본과 매개변수를 준비합니다. 접근 토큰은 설정 파일에 포함하지 않습니다.

![Mold → 컴퓨트 → CNI 구성 화면](../../assets/images/gui-europa/m08.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## CNI 구성 등록

CNI 구성 등록에서 이름을 정하고 원본 또는 이미 인코딩한 데이터를 형식에 맞게 입력합니다. 설정에 필요한 매개변수와 기본값을 점검합니다.

![CNI 구성 등록 입력 화면](../../assets/images/gui-europa/m08f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

클러스터 생성 화면에서 해당 구성을 선택할 수 있는지 확인합니다. 시험 Pod에 주소가 할당되고 서로 다른 노드 사이의 통신과 DNS 조회가 되는지 확인합니다.

## 이어서 보기

[쿠버네티스](mold-admin-guide-compute-kubernetes.md) · [쿠버네티스 ISO](mold-admin-guide-image-kubernetes-iso.md)
