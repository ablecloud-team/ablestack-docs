# HCI 클러스터에 호스트 추가 { .getting-started-guide }

HCI 증설에서는 새 호스트를 Cube에 준비하고 Glue와 Mold에 차례로 편입합니다. 저장소 복제와 업무 배치가 함께 영향을 받으므로, 기존 클러스터에서 복구나 다른 노드 정비가 진행 중이라면 증설을 시작하기 전에 상태를 안정화합니다.

## 새 호스트 준비

1. [Cube OS 설치](install-guide-cube-os.md), [관리망·스토리지망 설정](install-guide-cube-network.md), [HCI 라이선스 등록](install-guide-cube-license.md)을 새 호스트에서 완료합니다. 기존 호스트와의 버전 호환성, 시간 동기화 기준과 장치 식별자를 확인합니다.
2. 기존 클러스터에서 구성 파일을 내려받아 보호된 위치에 보관합니다. 새 호스트의 라이선스와 관리·BMC·SCVM IP 주소를 확인합니다.
3. 새 Cube에서 **클러스터 구성 준비**의 추가 호스트 경로를 사용합니다. **SSH KEY 파일 → 기존 파일 사용**에서 기존 `ssh-key.dat`를 불러오고, **클러스터 호스트 구분 → 추가 호스트**에서 기존 `cluster.json`과 새 호스트 IP 주소를 확인합니다. 기존 행이 유지되고 마지막에 새 호스트가 추가되는지 검토합니다.

## Glue와 Mold에 편입

1. [새 호스트의 시간 동기화](install-guide-cube-cluster.md#verify-hci-time-sync)를 확인한 뒤 [SCVM](install-guide-glue.md#scvm-compute)을 배포합니다. 완료 화면에서 기존 Glue 연결 안내가 보이면 운영 중인 Glue 대시보드에서 새 SCVM 이름과 작업표의 PN IP를 확인해 등록합니다.
2. [Glue 호스트 목록](../admin-guide/glue/glue-admin-guide-cluster-hosts.md)에서 새 SCVM의 상태를 확인하고, 새 호스트에 배정한 디스크를 [기존 Glue 클러스터의 OSD](install-guide-glue.md#glue-create-osds)로 편입합니다. OSD가 `up`·`in` 상태이고 데이터 재배치가 끝났는지 확인합니다.
3. [Mold → 인프라스트럭처 → 호스트](../admin-guide/mold/mold-admin-guide-infrastructure-hosts.md)에서 기존 Zone·Pod·클러스터를 선택해 등록합니다.
4. Cube의 **ABLESTACK → 관리 도구 → 모니터링센터 수집 정보 업데이트**를 실행합니다. Wall에서 새 Cube 호스트와 SCVM의 지표가 수집되는지 확인하고, 시험 VM을 배치해 관리 콘솔과 스토리지 연결을 검증합니다.

Glue, Mold, Wall에 같은 호스트가 정상으로 나타나고 데이터 재배치가 끝나면 업무 배치를 허용합니다.
