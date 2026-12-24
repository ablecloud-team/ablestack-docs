# ABLESTACK 4.10 Europa 시작하기 { .getting-started-guide }

새 데이터센터에 ABLESTACK을 배포하는 인프라 관리자용 가이드입니다. 먼저 업무 VM이 사용할 저장소와 장애 대응 범위를 정하세요. 그 결정에 따라 필요한 호스트와 Cube의 구성 마법사에서 선택할 유형이 달라집니다.

## ABLESTACK 제품 타입 선택 { #_1 }

| 제품 타입 | 선택 기준 |
| --- | --- |
| [HCI 설치 가이드](getting-started-overview.md) | 서버 3대 이상의 내장 디스크를 Glue로 묶어 연산과 저장 공간을 함께 확장합니다. |
| [VM 설치 가이드](install-guide-general-virtualization-overview.md) | 호스트 한 대 이상에 외장 스토리지의 LUN을 연결하고 GFS2 공유 스토리지를 구성합니다. |
| [Standalone 설치 가이드](install-guide-standalone-overview.md) | 서버 한 대에 로컬 스토리지로 가상화 환경을 구성합니다. |

## 설치 진행 순서

1. 선택한 유형의 준비 문서에서 호스트, ISO, 호스트별 라이선스, 네트워크와 디스크를 확인합니다.
2. IPMI(BMC)에서 설치 매체로 부팅해 Cube OS를 설치합니다. 자동 재부팅 후 호스트마다 Cube 웹 콘솔에 접속해 초기 비밀번호를 변경하고 관리 네트워크를 설정합니다.
3. 호스트별 라이선스를 등록하고 **ABLESTACK**의 **클러스터 구성 준비**에서 제품 유형과 시간서버를 지정합니다. 모든 Cube의 시간 동기화를 확인한 뒤 HCI의 Glue, VM의 GFS2 또는 Standalone의 로컬 스토리지를 구성합니다.
4. 클라우드센터 가상머신(CCVM)을 배포하고 Mold에 호스트와 스토리지를 등록합니다. 기존 Mold에 연결하는 HCI·VM은 해당 제품 가이드의 등록 절차를 사용합니다. 이어 Wall에서 호스트와 VM 지표를 확인합니다.
5. [ABLESTACK 구성 체크리스트](checklist.md)에서 운영 인수 항목을 점검하고 [설치 유형에 맞는 시험 VM 배포 절차](checklist.md#test-vm)를 진행합니다. [Genie](install-guide-genie.md)는 인프라 확인을 마친 뒤 필요한 환경에 배포합니다.

업데이트나 이전 버전에서의 전환을 계획 중이라면 기존 환경을 먼저 백업하고 [4.10 Europa 주요 변경 사항](../releaseNote/release-europa.md)에서 적용 조건을 확인하세요.
