# Koral · Kubernetes 관리

Koral은 Mold의 Kubernetes 클러스터 배포와 관리를 담당합니다. 클러스터를 이루는 VM과 네트워크는 Mold가 관리하고, 그 위에서 실행할 파드와 서비스는 Kubernetes가 관리합니다. 이 두 관리 단위를 나누어야 확장이나 장애 발생 시 어느 계층을 확인할지 판단할 수 있습니다.

![Mold와 Kubernetes의 관리 경계](../assets/images/architecture/europa/koral.svg){ .architecture-figure }

## 배포 전 의존성

| 준비 항목 | 확인할 내용 |
| --- | --- |
| 노드 템플릿과 Kubernetes 바이너리 ISO | 대상 Zone의 준비 상태, 게스트 OS와 버전 조합 |
| 컴퓨트 오퍼링 | 제어 영역과 워커의 CPU·메모리·디스크, 추가 노드 수용 여력 |
| 네트워크 오퍼링 | API 접근, 이름 해석, 노드 간 통신과 사내 업무망의 접근 방식 |
| 이미지 공급 경로 | 필요한 컨테이너 이미지와 패키지를 노드가 내려받을 수 있는지 확인 |
| 접근 권한 | 클러스터 관리 자격과 게스트 관리 권한의 범위 및 보관 주체 |

폐쇄망에서는 노드가 사용할 사내 DNS와 시간 서버, 내부 레지스트리, 승인된 이미지·바이너리 반입 경로를 사전에 검증합니다. 특정 버전의 ISO가 목록에 있는 것과 해당 환경의 네트워크·스토리지 플러그인까지 호환되는 것은 별개의 조건입니다.

## 노드와 파드의 확장

파드 수를 늘릴 때는 클러스터에 사용 가능한 CPU·메모리와 장치가 있어야 합니다. 워커 VM을 늘릴 때는 Mold가 새 VM을 배치할 수 있어야 합니다. 파드가 대기 중이라면 자원 요청과 스케줄링 조건을 확인하고, 노드를 만들 수 없다면 호스트와 오퍼링, 네트워크와 저장소를 확인합니다.

영구 데이터를 사용하는 애플리케이션은 워커를 교체해도 볼륨을 다시 연결할 수 있어야 합니다. 여러 파드가 같은 경로를 쓰는 경우 저장소의 접근 모드와 실제 동시 쓰기 동작을 시험합니다.

## 업그레이드와 AI 실행 환경

업그레이드 전 지원되는 버전 경로와 제어 영역의 가용성, 워커 교체 여력, 네트워크와 볼륨 플러그인의 호환성을 확인합니다. GPU 워크로드는 워커 VM의 장치와 드라이버, 컨테이너 런타임, 장치 플러그인을 순서대로 검증합니다. 노드가 정상으로 표시돼도 GPU가 파드에 노출되지 않을 수 있습니다.

[Kubernetes 관리](../admin-guide/mold/mold-admin-guide-compute-kubernetes.md) · [ISO 등록](../admin-guide/mold/mold-admin-guide-image-kubernetes-iso.md) · [클러스터 생성](../userGuide/kubernetes/kubernetes-cluster-create.md) · [공유 볼륨](../userGuide/kubernetes/kubernetes-cluster-shared-volume-create.md) · [VM과 Kubernetes 실행 환경](ai-runtime.md)
