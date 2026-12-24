# Cube 설치와 호스트 초기 구성 { .getting-started-guide }

Cube는 각 물리 서버에서 가상머신을 실행하고 네트워크와 디스크를 연결하는 호스트 운영체제입니다. HCI에서는 **각 호스트의 Cube 설치와 관리망 설정을 완료한 뒤**, 클러스터에 사용할 파일과 통신 설정을 준비합니다.

## HCI용 Cube 작업 순서

| 단계 | 다음 단계로 넘어가는 기준 |
| --- | --- |
| [1. IPMI 원격 콘솔과 ISO 부팅](install-guide-cube-ipmi.md) | 대상 서버를 확인했고 Europa 설치 화면이 열립니다. |
| [2. Cube OS 설치](install-guide-cube-os.md) | OS 전용 디스크에 설치하고 그 디스크로 부팅합니다. |
| [3. Cube 설치 후 네트워크 설정](install-guide-cube-network.md) | 모든 호스트에 Cube로 접속할 수 있고, 브리지와 스토리지망이 설계와 일치합니다. |
| [4. HCI 라이선스 등록](install-guide-cube-license.md) | 클러스터에 참여할 모든 호스트에 라이선스가 적용됐습니다. |
| [5. 클러스터 구성 준비](install-guide-cube-cluster.md) | 첫 호스트에서 공통 프로파일을 만들고 나머지 호스트에서 해당 파일과 호스트별 통신 등록을 완료합니다. |

클러스터 준비와 프로파일 확인을 마치면 [Glue 설치](install-guide-glue.md#before-scvm-deploy)에서 스토리지센터 가상머신을 배포합니다. HCI 장비 및 IP 주소 계획은 [설치 전 준비사항](getting-started-overview.md)에서 먼저 확인하세요.

## 제품 공통 OS 설치 순서

HCI, VM과 Standalone에서 같은 Cube OS 설치 화면을 사용합니다. 각 설치 가이드에서 IPMI 부팅부터 제품 유형별 네트워크와 스토리지 구성까지 차례로 진행할 수 있습니다.

- [HCI 설치 순서](getting-started-overview.md#hci-installation-order)
- [VM 설치 순서](install-guide-general-virtualization-overview.md#vm-installation-order)
- [Standalone 설치 순서](install-guide-standalone-overview.md#standalone-installation-order)
