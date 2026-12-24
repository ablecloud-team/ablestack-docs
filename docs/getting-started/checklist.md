# ABLESTACK 구성 체크리스트 { .getting-started-guide }

HCI, VM 또는 Standalone의 설치를 마친 뒤 Cube, 스토리지, Mold와 Wall이 같은 환경을 정상으로 보고 있는지 확인합니다. 업무 VM을 배치하기 전에 점검 결과와 확인 시각을 설치 기록에 남깁니다.

## 설치 유형별 스토리지 확인

| 유형 | 완료 기준 |
| --- | --- |
| HCI | [Glue 디바이스와 `rbd` 풀](install-guide-glue.md#glue-storage-ready)이 계획과 일치하고 디바이스가 `up`·`in`입니다. 복구와 재배치가 끝났고 Mold의 기본 스토리지가 해당 `rbd` 풀에 연결됩니다. |
| VM | 모든 호스트가 계획한 외장 스토리지 LUN을 보고, [GFS2 펜스·잠금·공유 마운트](install-guide-general-virtualization-gfs.md#vm-gfs-ready)가 정상입니다. Mold의 **SharedMountPoint**는 `/mnt/glue-gfs`에 연결됩니다. |
| Standalone | [로컬 스토리지](install-guide-standalone-storage.md#standalone-storage-ready)의 `/mnt/glue`에 XFS 볼륨이 마운트돼 있고 Mold의 **SharedMountPoint**가 이 경로에 연결됩니다. 가용 공간과 별도 백업 위치를 확인합니다. |

## 운영 인수 체크리스트 { #operational-handover }

| 점검 위치 | 완료 기준 |
| --- | --- |
| Cube | 예정 호스트가 모두 준비됐고 관리 IP 주소와 이름 해석이 맞습니다. [HCI](install-guide-cube-cluster.md#verify-hci-time-sync), [VM](install-guide-general-virtualization-cube.md#verify-vm-time-sync), [Standalone](install-guide-standalone-cube.md#standalone-time-verify)의 시간 동기화와 각 호스트의 라이선스를 확인합니다. |
| Mold | Zone·Pod·클러스터에 예정 호스트가 속하고 기본·2차 스토리지가 연결됩니다. 새 CCVM의 NFS 경로는 `/nfs/secondary`입니다. 기존 Mold에 등록했다면 해당 Zone의 기존 2차 스토리지 상태를 확인합니다. |
| 시스템 VM | 콘솔 프록시 VM과 2차 스토리지 VM이 실행 중입니다. 가상 라우터를 사용하는 게스트망은 시험 VM을 배치한 뒤 라우터의 상태도 확인합니다. |
| HA·펜싱 | 설계에 포함된 HA 및 호스트 펜싱이 정상입니다. 장애 시험은 업무 영향을 승인한 범위에서 진행합니다. |
| Wall | 예정 호스트와 관리 VM의 최신 지표가 수집됩니다. 알림을 켠 환경은 지정한 채널로 시험 알림을 받습니다. |
| 백업 | 관리·업무 데이터 보관 위치, 최근 백업 성공 시각과 복구 담당자를 기록합니다. |

## 시험 VM 배포와 결과 확인 { #test-vm }

설치 유형에 해당하는 안내에서 이미지와 게스트망을 준비하고 시험 VM을 한 대 배포합니다.

| 유형 | 배포 절차 |
| --- | --- |
| HCI | [Mold 시험 VM 배포 가이드](../admin-guide/mold/quick-guide-mold.md)의 절차를 따릅니다. |
| VM | [VM 설치 완료 확인과 시험 VM](install-guide-general-virtualization-verify.md#vm-test-vm)에서 GFS2에 볼륨이 배치되는지 확인합니다. |
| Standalone | [Standalone 설치 완료 확인과 시험 VM](install-guide-standalone-verify.md#standalone-test-image)에서 `/mnt/glue`의 기본 스토리지에 볼륨이 배치되는지 확인합니다. |

실제 배치 호스트와 기본 스토리지, 콘솔 부팅, 게스트 네트워크 연결을 확인합니다. 실패한 항목은 점검 화면, 시각과 대상 ID를 기록하고 해당 구성 단계에서 조치한 뒤 다시 확인합니다. 시험 자원은 인수 검증 후 승인된 절차에 따라 정리합니다.
