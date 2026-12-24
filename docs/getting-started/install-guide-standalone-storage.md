# Standalone 로컬 스토리지 구성 { .getting-started-guide }

[Cube 관리망과 클러스터 구성 준비](install-guide-standalone-cube.md#standalone-time-verify)를 마친 뒤 로컬 데이터 디스크로 **`/mnt/glue`**를 만듭니다. CCVM 이미지와 Mold가 관리하는 VM 볼륨을 이 파일시스템에 저장합니다.

## 1. 구성에 사용할 전체 디스크 확인 { #standalone-storage-devices }

1. 하드웨어 RAID를 사용하는 서버는 계획한 데이터용 논리 디스크가 컨트롤러에 구성됐고 Cube에서 하나의 쓰기 가능한 디스크로 인식되는지 확인합니다.
2. Cube의 **터미널**에서 아래 조회 명령으로 OS 디스크, 데이터 디스크와 마운트 상태를 확인합니다. 모델·용량·일련번호를 [준비할 때 기록한 디스크 정보](install-guide-standalone-overview.md#standalone-hardware-plan) 및 장비 목록과 대조합니다. `/dev/disk/by-id`에 지속적인 식별자가 있으면 해당 경로가 어느 디스크를 가리키는지도 확인합니다.

    ```bash
    lsblk -e 7 -o NAME,PATH,TYPE,SIZE,MODEL,SERIAL,FSTYPE,MOUNTPOINTS
    ls -l /dev/disk/by-id/
    ```

3. `TYPE`이 `disk`인 대상 전체 장치의 경로 또는 `/dev/disk/by-id/` 아래에서 그 디스크를 가리키는 전체 장치 경로를 기록합니다. [OS 설치 화면 예시](install-guide-standalone-os.md#installer-storage)의 **3.49 TiB 데이터 디스크 `/dev/sda`**를 사용합니다. 같은 예시의 **OS 디스크 `/dev/sdb`**, **설치 USB `/dev/sdc`**, 개별 파티션과 사용 중인 장치는 대상에서 제외합니다. 실제 서버에서는 설치 때 기록한 디스크의 식별자를 기준으로 선택합니다.

!!! danger "대상 디스크 데이터 삭제"
    **구성**을 실행하면 지정한 디스크에 새 파티션과 볼륨을 만들면서 기존 데이터가 삭제되며 복구할 수 없습니다. 디스크 경로와 일련번호를 한 번 더 대조하고, 보존할 데이터는 다른 장비에 백업한 뒤 진행합니다.

## 2. Cube에서 로컬 스토리지 생성 { #standalone-storage-create }

1. **ABLESTACK 설치 및 구성 단계 → 로컬 스토리지 구성**을 엽니다. 이 항목이 대기 중이면 라이선스 등록과 클러스터 구성 준비가 완료됐는지 확인하고 **상태 새로고침**을 누릅니다.
2. **스토리지용 디스크 경로 (한 줄에 하나)**에 대상 전체 디스크의 경로를 입력합니다. 화면 예시는 데이터 디스크 `/dev/sda` 한 개입니다. 디스크 여러 개를 하나의 로컬 볼륨으로 사용할 때는 지정할 경로를 한 줄씩 입력합니다. 여러 경로를 입력하는 것은 LVM으로 용량을 합치는 방식입니다. 디스크 이중화가 필요한 경우 사전에 RAID로 구성한 논리 디스크를 지정합니다.
3. 입력한 경로와 삭제 범위를 대조한 뒤 **입력한 스토리지용 디스크와 데이터 삭제 내용을 확인했습니다.**에 체크하고 **구성**을 누릅니다.

    ![로컬 스토리지 구성에서 전체 디스크 경로와 데이터 삭제 경고를 확인하는 화면](../assets/images/getting-started/standalone-install/local-storage-light.png){ .cube-capture-light loading=lazy }
    ![로컬 스토리지 구성에서 전체 디스크 경로와 데이터 삭제 경고를 확인하는 화면](../assets/images/getting-started/standalone-install/local-storage-dark.png){ .cube-capture-dark loading=lazy }

4. 진행 화면에서 물리 볼륨, 볼륨 그룹 `vg_glue`, 논리 볼륨 `lv_glue`, XFS 파일시스템과 마운트 구성이 완료되는지 확인합니다. **로컬 스토리지 구성이 완료되었습니다.**가 표시되면 **닫기**를 누릅니다.
5. 실패하면 Cube가 표시한 오류에서 디스크와 작업 단계를 확인합니다. 사용 중인 디스크나 다른 볼륨 그룹이 표시되면 대상 목록을 다시 대조합니다. 일부 작업이 끝난 뒤 실패했다면 `lsblk`, `pvs`, `lvs`와 아래 마운트 상태를 확인하고 오류 원인을 해결한 뒤 다시 시도합니다.

## 3. 마운트와 여유 공간 확인 { #standalone-storage-ready }

1. Cube의 설치 및 구성 단계에서 **로컬 스토리지 구성**이 **완료**인지 확인합니다. 터미널에서 마운트 지점과 가용 용량을 확인합니다.

    ```bash
    findmnt --mountpoint /mnt/glue -o SOURCE,FSTYPE,TARGET
    findmnt --fstab --mountpoint /mnt/glue -o SOURCE,FSTYPE,TARGET
    df -h /mnt/glue
    ```

2. `findmnt`에 **`/mnt/glue`**가 표시되고, 장치가 `/dev/mapper/vg_glue-lv_glue` 또는 같은 볼륨을 가리키는 `/dev/vg_glue/lv_glue`이며, 파일시스템이 **XFS**인지 확인합니다. `--fstab` 조회에도 같은 볼륨과 마운트 지점이 나오면 재부팅 시 마운트할 설정이 등록된 것입니다. `df`에서 CCVM 이미지와 시험 VM에 필요한 가용 공간을 확인합니다.
3. `findmnt`에 출력이 없거나 장치가 다르면 Cube의 로컬 스토리지 구성 상태와 볼륨을 다시 확인합니다. `/mnt/glue` 디렉터리만 보이는 상태에서 진행하면 OS 디스크의 여유 용량을 기본 스토리지 용량으로 오인할 수 있습니다.

`/mnt/glue`가 준비됐으면 [클라우드센터 가상머신 배포](install-guide-standalone-mold.md#standalone-ccvm-deploy)로 이동합니다.
