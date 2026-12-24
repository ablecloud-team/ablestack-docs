# VM용 GFS2 공유 스토리지 구성 { .getting-started-guide }

외장 스토리지의 공유 LUN에 GFS2 파일시스템을 구성합니다. Pacemaker가 펜싱과 저장소 리소스를 관리하고, GFS2의 분산 잠금으로 여러 호스트가 같은 파일시스템에 접근합니다. 이 공유 경로는 CCVM과 Mold의 업무 VM 디스크에 사용됩니다.

호스트가 1대 또는 2대인 VM 클러스터에서도 실제 호스트 수대로 구성합니다. GFS2를 만드는 동안 예정 호스트가 모두 온라인이어야 합니다. [별도 NTP 동기화](install-guide-general-virtualization-cube.md#vm-ntp-fewer-than-three)와 각 호스트의 BMC 접속을 먼저 확인합니다.

## 1. 모든 호스트에서 외장 스토리지 연결 확인 { #vm-san-connect }

=== "FC"

    1. 스토리지 관리 화면에서 GFS2에 할당할 LUN의 WWID, 이름과 용량을 기록합니다. Cube 터미널에서는 `grep -H . /sys/class/fc_host/host*/port_name /sys/class/fc_host/host*/port_state`로 각 FC 포트의 WWPN과 상태를 확인할 수 있습니다.
    2. FC 스위치에서 해당 이니시에이터와 스토리지 포트의 조닝을 확인합니다. 스토리지에서 사용할 호스트 그룹에 참여 호스트의 WWPN을 등록하고, 각 호스트에 같은 공유 LUN을 매핑합니다. 이중화 환경은 서로 다른 패브릭에서 계획한 경로 수를 확보합니다.
    3. 모든 FC 포트와 매핑을 확인한 뒤 [외부 스토리지 확인](#vm-gfs-paths)에서 장치를 동기화합니다. 각 호스트의 장치 목록과 다중 경로 상태에 동일한 WWID와 용량으로 나타나는지 대조합니다.

=== "iSCSI"

    1. 각 Cube 터미널의 `/etc/iscsi/initiatorname.iscsi`에서 호스트별 이니시에이터 IQN을 확인합니다. 스토리지에서 해당 IQN을 허용하고 같은 공유 LUN을 매핑합니다. 대상 IQN, 경로별 포털의 IP 주소와 포트, CHAP 사용 여부를 기록합니다.
    2. 스토리지 NIC 또는 본드에 계획한 IP와 VLAN을 구성합니다. 각 경로에서 해당 포털의 TCP 포트에 접근할 수 있는지 확인합니다. 아래 예시의 `<포털 IP>:3260`과 `<대상 IQN>`을 스토리지에서 확인한 값으로 바꿉니다. CHAP을 쓰면 검색·로그인 전에 조직의 인증 설정을 적용합니다.
    3. 각 호스트의 Cube 터미널에서 할당된 포털을 검색하고 지정된 대상에 로그인합니다. 로그인한 대상은 부팅 시 자동 재연결하도록 설정합니다. 이중화 환경에서는 각 포털과 대상의 조합에 반복합니다.

        ```bash
        systemctl start iscsid
        iscsiadm -m discovery -t st -p '<포털 IP>:3260'
        iscsiadm -m node -T '<대상 IQN>' -p '<포털 IP>:3260' --login
        iscsiadm -m node -T '<대상 IQN>' -p '<포털 IP>:3260' --op update -n node.startup -v automatic
        systemctl enable iscsid iscsi
        iscsiadm -m session
        ```

    4. 로그인된 세션의 포털과 대상 IQN을 확인하고, 모든 호스트의 장치 목록에 같은 LUN이 보이는지 대조합니다. 파일시스템 생성과 마운트는 이후 GFS2 구성 마법사에서 진행합니다. [RHEL 9 iSCSI 이니시에이터 설명](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/pdf/managing_storage_devices/red_hat_enterprise_linux-9-managing_storage_devices-en-us.pdf#page=56)

각 호스트에서 아래 읽기 전용 명령으로 장치 식별자와 경로 상태를 조회할 수 있습니다. 다중 경로 목록은 같은 LUN의 여러 연결이 하나의 논리 장치로 묶였는지 확인하는 데 사용합니다.

```bash
lsblk -o NAME,TYPE,SIZE,WWN,MOUNTPOINTS
multipath -ll
```

호스트 간 WWID나 용량이 다르거나, 설계한 경로 중 일부가 실패 상태라면 스토리지 매핑과 연결부터 확인합니다. [모든 VM 호스트의 라이선스와 클러스터 구성 준비](install-guide-general-virtualization-cube.md#vm-cluster-other-hosts)가 끝나면 각 호스트에서 [시간 동기화 상태](install-guide-general-virtualization-cube.md#verify-vm-time-sync)를 확인한 뒤 GFS2 스토리지 구성을 시작합니다.

## 2. Cube에서 외부 스토리지 확인 { #vm-gfs-paths }

첫 클러스터 호스트에서 **ABLESTACK → GFS 스토리지 구성**을 열고 개요에서 **다음**을 누릅니다. **외부 스토리지 확인**에서 실제 연결에 맞는 작업을 실행합니다.

=== "다중 경로 (Multipath)"

    1. 경로 이중화 환경에서는 **다중 경로 (Multipath)**를 확인하고 **외부 스토리지 동기화 실행**을 누릅니다.
    2. **외부 스토리지 동기화가 완료되었습니다.**가 표시될 때까지 기다립니다. 호스트별 결과가 표시되면 실패 항목이 있는지 확인합니다. 각 호스트에서 공유 LUN이 같은 WWID의 다중 경로 장치로 인식되는지 확인합니다.
    3. 이미 모든 호스트에서 다중 경로 장치가 정상으로 확인됐다면 **건너뛰기**로 디스크 선택 단계에 진입할 수 있습니다.

=== "단일 경로"

    1. 단일 경로를 허용한 설치에서 해당 선택지가 표시되면 **단일 경로**를 선택하고 **외부 스토리지 재검색 실행**을 클릭합니다.
    2. 필요한 디스크가 이미 모든 호스트에서 정상 인식될 때는 **건너뛰기**를 사용할 수 있습니다.
    3. 단일 경로 환경은 경로가 끊기면 공유 디스크에 접근할 수 없습니다. 다중 경로가 요구되는 클러스터에서는 다중 경로를 먼저 구성합니다.

작업이 지연되면 **외부 스토리지 작업**의 상태와 대상 호스트를 확인합니다. 작업에 실패하거나 장치가 목록에 나타나지 않으면 각 호스트에서 LUN 매핑, 이니시에이터 연결과 `multipath -ll`의 경로 상태를 확인합니다. 경로가 복구된 뒤 동기화 또는 재검색을 다시 실행하고 **다음**을 누릅니다. 다중 경로 장치가 목록에 보이지 않으면 동일 LUN의 각 물리 경로가 하나의 장치로 묶였는지 확인합니다.

[![외부 스토리지 확인의 다중 경로와 동기화 실행 버튼](../assets/images/getting-started/vm-install/gfs-multipath-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/vm-install/gfs-multipath-light.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-light" }
[![외부 스토리지 확인의 다중 경로와 동기화 실행 버튼](../assets/images/getting-started/vm-install/gfs-multipath-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/vm-install/gfs-multipath-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-dark" }

## 3. GFS2용 공유 LUN 선택 { #vm-gfs-disks }

**GFS 디스크 구성**의 **GFS용 디스크 구성 대상 장치**에서 스토리지 담당자가 할당한 LUN을 찾습니다. 대상 WWID, 용량과 장치 정보를 작업표와 비교하고, 다중 경로 환경에서는 개별 물리 경로 대신 다중 경로로 묶인 공유 장치를 선택합니다.

!!! danger "선택한 디스크의 데이터가 삭제됩니다"
    **GFS 디스크 초기화**를 실행하거나 신규 GFS2를 구성하면 대상 LUN의 기존 파티션, 볼륨과 데이터가 삭제되고 복구할 수 없습니다. 데이터 소유자가 초기화를 승인하고 백업과 LUN 식별자 확인을 마친 경우에만 실행하세요. OS 디스크, 운영 중인 볼륨과 다른 클러스터에 배정된 LUN은 선택하지 마세요.

파티션이 없는 LUN은 **GFS용 디스크 구성 대상 장치**에서 선택합니다. 표의 디스크 이름, 식별자, 사이즈와 상태를 작업표와 대조합니다. 기존 파티션이나 볼륨 서명이 있는 LUN은 체크할 수 없으며, 사전에 재사용하기로 승인한 경우 아래 절차를 따릅니다.

[![GFS 디스크 구성에서 사용 가능한 공유 LUN과 파티션이 남은 LUN을 확인하는 화면](../assets/images/getting-started/vm-install/gfs-disk-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/vm-install/gfs-disk-light.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-light" }
[![GFS 디스크 구성에서 사용 가능한 공유 LUN과 파티션이 남은 LUN을 확인하는 화면](../assets/images/getting-started/vm-install/gfs-disk-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/vm-install/gfs-disk-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-dark" }

1. **GFS 디스크 초기화**를 열고 삭제가 승인된 공유 LUN만 선택합니다. 같은 볼륨 그룹(VG)의 장치가 함께 선택되면 초기화 대상 전체를 다시 확인합니다.
2. **선택한 디스크 초기화**를 누르고 **디스크 초기화 확인** 창의 **초기화 디스크 목록**에서 대상 LUN을 WWID와 용량으로 대조합니다.
3. 정확한 대상일 때만 `확인했습니다`를 입력하고 **데이터 삭제 및 초기화**를 누릅니다. 해당 공유 LUN을 사용하는 모든 호스트에서 기존 데이터에 접근할 수 없게 됩니다.
4. 결과를 확인한 뒤 **GFS 디스크 구성**으로 돌아옵니다. 승인된 디스크가 선택 가능한 상태인지 확인하고 체크한 뒤 **다음**을 누릅니다. 목록이 갱신되지 않았거나 초기화가 실패했으면 작업 결과를 확인한 뒤 사용 상태와 경로를 다시 확인합니다.

[![공유 LUN의 데이터 삭제 경고, 초기화 대상 목록과 확인 문구](../assets/images/getting-started/vm-install/gfs-erase-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/vm-install/gfs-erase-light.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-light" }
[![공유 LUN의 데이터 삭제 경고, 초기화 대상 목록과 확인 문구](../assets/images/getting-started/vm-install/gfs-erase-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/vm-install/gfs-erase-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-dark" }

## 4. IPMI 펜싱 설정 및 GFS2 배포 { #vm-gfs-fencing }

1. **IPMI 정보**에서 모든 호스트의 BMC IP 주소와 자격 증명을 확인합니다. 펜싱(STONITH)은 문제가 생긴 호스트의 공유 스토리지 쓰기를 차단하기 위해 해당 호스트의 전원을 제어합니다.
2. 모든 BMC에 같은 계정을 사용하면 **공통 자격 증명**을 선택해 공통 사용자와 비밀번호를 입력합니다. 호스트별 계정이 다르면 **개별 자격 증명**을 선택합니다. 어느 방식이든 각 호스트 행에 해당 서버의 BMC IP 주소를 지정합니다.
3. 각 호스트의 BMC IP 주소, 사용자와 비밀번호를 [작업표](install-guide-general-virtualization-overview.md#vm-network-plan)와 대조하고 **다음**을 누릅니다. Cube 호스트에서 대상 BMC의 IPMI 네트워크 포트(기본 UDP 623)에 닿고, 해당 계정으로 전원 상태 조회와 전원 제어가 가능한지 확인합니다. 여러 호스트의 BMC IP 주소는 각각 달라야 합니다.
4. **설정확인**에서 외부 스토리지 연결 방식, 공유 LUN의 식별자와 호스트별 BMC IP 주소를 다시 확인합니다. **구성**을 누른 뒤 **GFS 스토리지 구성 진행 → 실행**을 선택합니다.
5. **구성**에서 **Pacemaker 클러스터 시작 및 호스트 상태 확인**, **호스트별 IPMI 펜싱 구성 및 검증**, **Shared VG/LV, GFS2 및 Filesystem clone 리소스 생성**, **PCS 알림 파일 및 alert 구성**, **전체 호스트 GFS 설정 적용**이 완료될 때까지 기다립니다. 진행 중에는 **로그 보기**에서 현재 작업을 확인할 수 있습니다.
6. **PCS 클러스터와 IPMI STONITH 및 GFS 디스크 구성이 완료되었습니다.**가 표시되면 **완료**를 누르고 다음 단계에서 상태를 확인합니다. 오류가 발생하면 실패 단계와 대상 호스트를 확인합니다. 공유 LUN이나 클러스터에 일부 설정이 적용됐을 수 있으므로 오류 원인과 적용 상태를 확인한 뒤 **다시 구성**을 선택합니다.

[![공통 자격 증명 방식과 호스트별 BMC IP 주소 입력란](../assets/images/getting-started/vm-install/gfs-ipmi-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/vm-install/gfs-ipmi-light.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-light" }
[![공통 자격 증명 방식과 호스트별 BMC IP 주소 입력란](../assets/images/getting-started/vm-install/gfs-ipmi-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/vm-install/gfs-ipmi-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="vm-install-dark" }

## 5. 펜스·잠금·공유 마운트 확인 { #vm-gfs-ready }

1. Cube의 **스토리지 클러스터 상태 → VM 스토리지(GFS2)**에서 **펜스 장치 상태**, **잠금 장치 상태**, **GFS2 마운트 장치 상태**가 **정상**인지 확인합니다.
2. **GFS 디스크 상태**에서 **마운트 경로**를 클릭해 **GFS 디스크 정보**를 엽니다. **디스크 마운트 상태**의 실행 호스트, **마운트 경로**, **디스크 장치명**, **볼륨 그룹**, 용량과 사용량을 확인합니다. 신규 VM 구성의 기본 경로는 **`/mnt/glue-gfs`**입니다. Mold의 기본 스토리지 등록에 이 경로를 사용합니다.
3. 필요하면 Cube 터미널에서 `pcs status`로 실제 호스트 1대, 2대 또는 그 이상의 노드 목록과 쿼럼, 펜싱·잠금·마운트 리소스의 상태를 확인합니다. 각 호스트에서 `findmnt --mountpoint /mnt/glue-gfs`를 실행해 해당 경로의 파일시스템 유형이 `gfs2`인지 확인합니다. 로컬 디렉터리가 있어도 여기에 GFS2가 마운트되어 있어야 합니다.
4. 모든 호스트의 경로와 마운트가 정상일 때 새 관리 서버를 설치하는 환경은 [VM용 CCVM 배포](install-guide-general-virtualization-mold.md#vm-ccvm-deploy), 운영 중인 관리 서버를 사용하는 환경은 [기존 Mold 등록](install-guide-general-virtualization-mold.md#vm-existing-mold)으로 이동합니다.

![Cube에서 펜스 장치, 잠금 장치와 GFS2 마운트가 모두 정상인 상태](../assets/images/getting-started/cube-gfs-light.jpg){ .cube-capture-light loading=lazy }
![Cube에서 펜스 장치, 잠금 장치와 GFS2 마운트가 모두 정상인 상태](../assets/images/getting-started/cube-gfs-dark.jpg){ .cube-capture-dark loading=lazy }
