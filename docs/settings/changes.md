# Diplo에서 달라진 설정 { .settings-reference }

4.0 Diplo를 4.10 Europa로 전환할 때는 기존에 직접 지정한 값부터 확인합니다. 설정이 추가되거나 기본값이 달라져도 기존 데이터베이스와 호스트 파일에 남은 값이 우선할 수 있습니다.

<!-- settings:finder -->

## 전환 전에 확인할 항목 { #review }

| 기존에 관리하던 작업 | Europa에서 확인할 항목 |
| --- | --- |
| GPU 자원 회수와 VM 이동 | [VM 정지 시 GPU 분리](gpu.md#cfg-gpu.detach.on.stop)와 [클러스터의 vGPU 이동](gpu.md#cfg-gpu.kvm.live.migration.enabled)을 구분합니다. |
| 호스트 장애 판정 | [KVM HA 설정](recovery.md)에서 정상과 비정상으로 연속 관측한 횟수를 확인합니다. |
| 게스트 상태 수집 | [네트워크 작업 스레드와 대기열](agent-threads.md#cfg-guest.network.workers)을 일반 명령과 구분합니다. |
| VM 백업과 복원 | [공용 작업 설정](backup.md)과 [제공자별 옵션](backup-vendor.md)을 대조합니다. |
| Kubernetes 영구 볼륨 | [CSI에서 허용하는 SharedFS 원본](containers.md#cfg-kubernetes.csi.sharedfs.approved.sources)을 배포 대상과 대조합니다. |

## 비교 기준 { #baseline }

Mold의 Diplo `a95ca3f0ef7`과 Europa `c1cb1e8f9e9`에서 설정을 선언한 코드를 비교했습니다. **추가**는 비교한 이전 선언에 없던 키입니다. **변경**은 동일한 글로벌 설정의 자료형, 기본값, 적용 범위 또는 동적 적용 속성이 바뀐 경우입니다. 설정의 추가가 곧 기능의 최초 출시를 뜻하지는 않습니다.

호스트 설정은 에이전트 속성 선언과 직접 읽는 게스트 네트워크 옵션의 추가를 비교했습니다. 설치 환경에서 따로 생성하는 값과 외부 공급자의 설정은 해당 제품의 구성과 대조하세요. 기존 키가 검색되지 않으면 [이전 키와 대체 설정](retired.md)을 확인합니다.

[전체 설정 찾기](index.md) · [적용 범위와 변경 절차](apply.md) · [Europa 릴리즈 노트](../releaseNote/release-europa.md)
