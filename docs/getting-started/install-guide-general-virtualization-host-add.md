# VM 클러스터에 호스트 추가 { .getting-started-guide }

VM 클러스터에 서버를 추가할 때는 기존 호스트와 같은 외장 스토리지에 접근할 수 있어야 합니다. Mold에 등록하기 전에 관리 통신, 스토리지 경로와 GFS2 참여 상태를 확인합니다.

## 기존 클러스터 준비

- 클러스터 정비 상태, 공유 파일시스템, 다중 경로와 펜스 장치가 정상인지 확인합니다.
- 기존 구성 파일을 확보하고 새 호스트의 이름, 관리·BMC IP 주소와 스위치 포트를 확정합니다.
- Cube 버전과 호스트의 라이선스, 가상화 및 스토리지 드라이버 호환성을 확인합니다.

## 호스트 추가 순서

1. [Cube OS 설치](install-guide-general-virtualization-os.md), [관리 네트워크 설정](install-guide-general-virtualization-cube.md#vm-cube-network)과 [라이선스 등록](install-guide-general-virtualization-cube.md#vm-license)을 새 호스트에서 완료합니다. 서버에 등록된 LUN의 WWID와 경로 수를 기존 호스트와 비교합니다.
2. Cube **클러스터 구성 준비**의 호스트 추가 경로에서 기존 프로파일과 새 호스트 정보를 확인합니다. 새 호스트의 [시간 동기화](install-guide-general-virtualization-cube.md#verify-vm-time-sync)가 기존 클러스터의 기준과 일치하고, GFS2 잠금과 펜싱에 참여하여 같은 파일시스템이 마운트되는지 확인합니다.
3. [Mold에서 나머지 호스트를 등록하는 절차](install-guide-general-virtualization-mold.md#vm-mold-add-hosts)에 따라 대상 Zone·Pod·클러스터에 새 호스트를 등록합니다.
4. 새 호스트에서 시험 VM을 기동해 네트워크와 볼륨 연결을 확인합니다. [Wall](install-guide-general-virtualization-wall.md)에도 호스트를 반영하고 최신 지표가 수집되는지 확인합니다.

새 호스트의 공유 경로가 기존 호스트와 일치하고 Mold에 연결된 상태일 때 업무 배치를 허용합니다.
