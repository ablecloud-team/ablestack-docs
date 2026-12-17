# Europa 운영 예제 { .api-guide }

VM 한 대의 상태를 점검할 때 Mold의 자원 정보, 게스트가 보고한 값, 보호 작업 결과를 구별하면 다음에 무엇을 확인해야 하는지 판단하기 쉽습니다. [공통 준비](index.md)를 마치고 `europa-api` 폴더에서 실행하세요. 이 페이지의 명령은 자원을 조회합니다.

!!! note "실행 결과를 해석할 때"
    아래 코드 블록은 Europa 시험 서버에서 실행했습니다. GPU나 Kubernetes처럼 대상이 없는 항목은 빈 목록 또는 상태 응답까지 확인했습니다. 실제 GPU 부하, 이관 수행과 재해복구 전환은 별도 업무입니다. 플러그인이 없는 경우에는 명령을 실행하기 전에 [API 레퍼런스](reference.md)와 해당 계정의 `listApis`를 확인하세요.

## VM의 NIC와 게스트 IP 비교 { #guest }

먼저 VM과 볼륨이 정상인지 확인합니다. 이어서 Mold가 연결한 NIC와 게스트 내부에서 보고한 주소를 비교합니다.

```bash
python3 mold.py listVirtualMachines "id=$MOLD_VM_ID"
python3 mold.py listVolumes "virtualmachineid=$MOLD_VM_ID"
python3 mold.py listNics "virtualmachineid=$MOLD_VM_ID"
python3 mold.py getVirtualMachineGuestNetworkState "virtualmachineid=$MOLD_VM_ID"
```

`listNics`의 `networkid`, `macaddress`와 `isdefault`로 기본 NIC를 식별합니다. 마지막 명령은 게스트에 새로 접속하지 않고 최근 저장된 정보를 반환합니다. `guestnetworkstate.status`가 `NOT_COLLECTED`이면 게스트에서 수집한 값이 없습니다. 이때 주소가 표시되지 않아도 게스트가 IP를 사용하지 않는다고 판단할 수 없습니다. L2 환경에서는 게스트의 네트워크 설정과 사내 DHCP 임대 정보도 함께 확인합니다.

## 게스트 프로세스 확인

프로세스를 조회하려면 관리자가 `vm.process.management.enabled`를 활성화하고 사용자에게 `vm.process.read` 권한을 부여해야 합니다. 시험 서버에서는 해당 기능이 꺼져 있어 `listVirtualMachineProcessProfiles`가 HTTP 431과 비활성화 메시지를 반환했습니다. 공용 환경의 전역 설정을 바꾸기 전에는 관리 정책과 영향을 먼저 확인합니다.

기능이 활성화된 환경에서는 다음 순서로 한 시점의 스냅샷을 읽습니다. 이 절차는 명령 정의를 기준으로 정리했습니다.

1. `refreshVirtualMachineProcesses`에 `virtualmachineid`를 전달합니다. 수집 작업의 `jobid`를 기록합니다.
2. `queryAsyncJobResult`로 수집 완료를 확인하고 결과에서 `snapshotid`를 찾습니다.
3. `listVirtualMachineProcesses`에 같은 `virtualmachineid`와 `snapshotid`를 지정합니다. 페이지를 넘기는 동안 같은 스냅샷을 유지합니다. 만료되면 새로 수집합니다.

프로세스 종료와 서비스 재시작에는 업무 중단 위험이 있습니다. 조회 권한과 변경 권한을 별도로 관리합니다.

## GPU와 vGPU

할당된 규격을 확인한 뒤 VM에서 관측한 사용량과 호스트 장치 상태를 비교합니다. 호스트 조회 권한이 있는 관리자는 VM 응답의 `hostid`와 같은 호스트를 선택합니다.

```bash
python3 mold.py listVgpuProfiles
python3 mold.py getVirtualMachineGpuUsage "virtualmachineid=$MOLD_VM_ID"
python3 mold.py listHosts type=Routing "zoneid=$MOLD_ZONE_ID"
read -r -p 'VM이 실행 중인 호스트 UUID > ' MOLD_HOST_ID
python3 mold.py getHostGpuUsage "hostid=$MOLD_HOST_ID"
```

VM에 장치가 없거나 측정값을 받지 못하면 사용량 정보가 비어 있을 수 있습니다. 측정된 0과 미수집 상태를 분리합니다. 장치와 프로필을 배치하는 순서는 [VM과 Kubernetes의 GPU 구성 영상](../video-guide/compute.md?v=sv-04)에서 확인할 수 있습니다.

## Link 네트워크와 Silo 스토리지

VM에 통신 문제가 있으면 먼저 NIC가 연결된 네트워크의 유형을 확인합니다. 해당 네트워크가 가상 네트워크 기능(VNF)이나 보안 그룹을 사용하는 경우에는 적용 대상을 대조합니다.

```bash
python3 mold.py listNetworkOfferings state=Enabled
python3 mold.py listVnfAppliances
python3 mold.py listSecurityGroups
```

단순 L2 네트워크에서는 사내 스위치와 외부 보안 장비에서 정책을 적용할 수 있습니다. VNF나 보안 그룹 목록만으로 패킷 통과 여부를 판정하지 않습니다. [보안 그룹과 트래픽 검증 영상](../video-guide/network.md?v=nw-04)을 참고하세요.

업무에서 파일을 공유하거나 오브젝트를 저장한다면 각각의 서비스 자원과 VM 디스크용 스토리지 풀을 따로 조회합니다.

```bash
python3 mold.py listBuckets
python3 mold.py listSharedFileSystems
python3 mold.py listStoragePools "zoneid=$MOLD_ZONE_ID"
```

버킷은 오브젝트에 접근할 때 사용하고, SharedFS는 여러 시스템이 파일 경로를 공유할 때 사용합니다. 파일 시스템이 있으면 해당 ID로 `getSharedFileSystemComputeStatus`를 확인한 후 [공유 파일 시스템 접속 검증](../video-guide/storage.md?v=st-05)을 진행합니다. 관리자가 풀의 가용 용량을 조회할 수 있어도 게스트의 공유 권한은 별도입니다.

## VMware와 Nutanix 이전

기존 업무를 이전할 때는 대상 VM의 생성 여부와 이관 작업의 진행 단계를 함께 확인합니다. 이관 관리 권한이 있는 계정에서 대상 영역을 지정합니다.

```bash
python3 mold.py listImportVmTasks "zoneid=$MOLD_ZONE_ID"
```

작업이 있으면 `listImportVmTaskEvents`에 해당 이관 작업의 `importvmtaskid`를 전달합니다. 일반 비동기 작업의 `jobid`와 구분합니다. 증분 이관에서는 초기 복제가 끝나도 운영 전환이 남을 수 있으므로 최종 동기화, 원본 전원 상태, 대상 VM 부팅과 애플리케이션 검증 결과를 확인합니다.

- VMware 이전은 [v2k 설정](../settings/v2k.md)과 [VMware 이전 영상](../video-guide/migration.md?v=vm-09-gfs2)을 참고하세요.
- Nutanix 이전은 [n2k 설정](../settings/n2k.md)과 [Nutanix 이전 영상](../video-guide/migration.md?v=vm-10-gfs2)을 참고하세요.

## Over 장애보호와 복구 이력

장애보호는 특정 VM의 보호 상태, 재해복구(DR)는 복구 계획과 실행 기록, 백업은 복구할 시점과 작업 결과를 확인합니다. 서로 다른 식별자를 사용합니다.

```bash
python3 mold.py getFtctlHealth "virtualmachineid=$MOLD_VM_ID"
```

`ftctlhealth`의 대상과 결과를 [FT 보호 정책](../settings/ftctl.md) 및 [보호 등록 영상](../video-guide/protection.md?v=ft-01)과 대조합니다. 조회 요청이 성공해도 실제 보호 등록과 동기화가 끝났다는 뜻은 아닙니다.

시험 설치에서는 다음 DR·백업 명령이 관리자 목록에 표시되지 않았습니다. 사용 중인 환경에서 해당 명령이 노출될 때 아래 순서로 조회합니다.

| 업무 | 먼저 찾을 대상 | 작업 상태 확인 |
| --- | --- | --- |
| [DR 계획과 실행](../video-guide/protection.md?v=dr-01) | `listDrPlans`에서 계획을 선택하고 `listDrRuns`에서 실행 기록을 찾습니다. | `getDrRun`의 `id`에는 계획 ID 대신 실행 ID를 전달합니다. |
| [백업과 복원](../video-guide/protection.md?v=bk-01) | `listBackups`에서 VM과 백업 시점을 확인합니다. | `getBackupJobStatus`에 해당 백업의 `id`를 전달합니다. |

## Kubernetes와 네트워크 구성

```bash
python3 mold.py listKubernetesClusters
python3 mold.py listCniConfiguration
```

클러스터와 네트워크 설정의 연결 관계를 확인합니다. CNI는 Pod 네트워크를, CSI는 영구 볼륨 연결을 담당합니다. Mold의 클러스터 목록을 확인한 다음 Kubernetes에서도 노드 역할과 준비 상태, Pod 주소, 영구 볼륨 연결을 점검합니다. [클러스터 생성과 노드 연결 영상](../video-guide/compute.md?v=sv-02)에서 화면 구성을 확인할 수 있습니다.
