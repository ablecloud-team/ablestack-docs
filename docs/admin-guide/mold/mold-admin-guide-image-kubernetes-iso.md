# Mold · 쿠버네티스 ISO { .gui-guide }

Kubernetes 클러스터를 만들기 전에 해당 Zone에 사용할 Kubernetes 버전과 설치 매체를 준비합니다.

**화면 경로**　Mold → 이미지 → 쿠버네티스 ISO

## 대상과 작업 범위 확인

노드 이미지와 제공할 버전의 호환성을 확인합니다. 오프라인 설치 환경은 필요한 바이너리가 포함된 승인된 ISO를 준비합니다.

![Mold → 이미지 → 쿠버네티스 ISO 화면](../../assets/images/gui-europa/m31.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 쿠버네티스 버전 추가

쿠버네티스 버전 추가에서 시맨틱 버전, 이름, Zone과 다운로드 위치를 지정합니다. 체크섬, 최소 CPU 코어와 메모리를 확인합니다. 외부 접속이 제한되면 로컬 등록 기능을 사용합니다.

![쿠버네티스 버전 추가 입력 화면](../../assets/images/gui-europa/m31f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

등록 상태를 확인하고 클러스터 생성 화면에서 해당 버전이 선택되는지 검증합니다. 클러스터가 사용 중인 버전은 업그레이드 계획 없이 제거하지 않습니다.

## 이어서 보기

[쿠버네티스](mold-admin-guide-compute-kubernetes.md) · [CNI 구성](europa-cni.md)
