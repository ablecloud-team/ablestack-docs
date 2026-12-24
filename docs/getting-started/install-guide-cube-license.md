# 4. HCI 라이선스 등록 { .getting-started-guide }

ABLESTACK 4.10 Europa에서 HCI를 구성하려면 클러스터에 참여하는 각 Cube 호스트에 라이선스를 등록합니다. [Cube 네트워크 설정](install-guide-cube-network.md)을 마친 호스트에서 이 절차를 한 대씩 수행합니다.

## 등록 전 준비

- 대상 호스트의 관리 IP 주소와 호스트 이름을 [설치 작업표](getting-started-overview.md#network-plan)에서 확인합니다. 관리 단말에서 각 호스트의 Cube 웹 콘솔에 관리자 계정으로 접속할 수 있어야 합니다.
- 제조사인 **ABLECLOUD가 발급한 트라이얼 또는 정식 라이선스 파일만 등록할 수 있습니다.** 발급 신청 방법, 필요한 정보, 라이선스 종류와 적용 범위는 **ABLECLOUD 고객 지원**에 문의합니다.
- 발급받은 파일의 적용 대상과 사용 기간을 발급 안내에서 확인합니다. 호스트마다 어떤 파일을 등록할지 작업표에 기록하고, 관리 단말에서 브라우저로 선택할 수 있는 위치에 파일을 보관합니다.

## 1. 대상 호스트에서 라이선스 관리 열기 { #open-license-manager }

1. 대상 호스트의 Cube 웹 콘솔에 접속하고 왼쪽 메뉴에서 **ABLESTACK**을 선택합니다.
2. 화면 상단의 **ABLESTACK Cube** 옆 호스트 이름을 작업표와 대조합니다. 여러 호스트의 콘솔을 열어 둔 경우 파일을 선택하기 전에 현재 탭의 호스트를 확인합니다.
3. 신규 호스트에서 **ABLESTACK 설치 및 구성 단계**를 찾습니다. **다음 단계**로 표시된 **라이선스 등록** 카드를 누르면 **라이선스 관리** 창이 열립니다. 상단의 **라이선스 관리**에서도 이 창을 열 수 있습니다.
4. **라이선스 관리** 창에서 **등록된 라이선스가 없습니다.**가 표시되면 파일 선택으로 진행합니다. **라이선스가 등록되어 있습니다.**가 표시되면 현재 **시작일**과 **만료일**을 먼저 확인합니다.

!!! warning "기존 라이선스 교체"
    새 파일을 등록하면 해당 호스트의 기존 라이선스가 교체됩니다. 기존 라이선스가 적용 대상과 사용 기간을 충족하면 다음 호스트를 확인합니다. 교체가 필요한 경우에만 발급 안내와 새 파일을 대조한 뒤 진행합니다.

## 2. 발급 파일 선택 및 등록 { #upload-license }

1. **라이선스 파일** 항목의 **파일 선택**을 누릅니다. 관리 단말의 파일 선택 창이 열립니다.
2. 원본 파일을 보관한 위치에서 현재 호스트에 적용할 파일을 선택합니다. macOS에서는 **열기**를 눌러 선택을 확정합니다.
3. **라이선스 관리** 창으로 돌아오면 **파일 선택** 옆에 표시된 파일명을 작업표와 대조합니다. 잘못 선택했다면 **파일 선택**을 다시 눌러 올바른 파일을 지정합니다.
4. **실행** 버튼이 활성화되면 누릅니다. 등록 결과가 표시될 때까지 현재 창을 유지합니다.

## 3. 등록 결과 확인 { #verify-license }

1. **라이선스가 성공적으로 등록되었습니다.** 메시지와 **라이선스가 등록되어 있습니다.** 상태를 확인합니다.
2. 표시된 **시작일**과 **만료일**을 발급 안내와 대조합니다. 현재 날짜가 유효 기간에 포함되는지 확인합니다.
3. **완료**를 눌러 창을 닫습니다. Cube의 **라이선스 상태**가 **정상**인지 확인합니다. 오른쪽 **ABLESTACK 설치 및 구성 단계**에서 **라이선스 등록**이 **완료**, **클러스터 구성 준비**가 **다음 단계**로 표시됩니다.
4. 상단의 **라이선스 관리**를 다시 열어 등록 상태와 기간이 유지되는지 확인한 뒤, 작업표에 해당 호스트의 등록 결과를 기록합니다.

[![라이선스 등록 성공 메시지와 시작일·만료일](../assets/images/getting-started/hci-cube-license/license-success-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-cube-license/license-success-light.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="hci-license-details-light" }
[![라이선스 등록 성공 메시지와 시작일·만료일](../assets/images/getting-started/hci-cube-license/license-success-dark.png){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-cube-license/license-success-dark.png){ .glightbox data-type="image" data-width="min(80vw, 1120px)" data-gallery="hci-license-details-dark" }

[![등록 후 Cube 전체 화면에서 라이선스 상태가 정상이고 클러스터 구성 준비가 다음 단계로 표시된 상태](../assets/images/getting-started/hci-cube-license/license-stage-light.png){ .cube-capture-light loading=lazy }](../assets/images/getting-started/hci-cube-license/license-stage-light.png){ .glightbox data-type="image" data-width="min(80vw, 1550px)" data-gallery="hci-license-details-light" }
[![등록 후 Cube 전체 화면에서 라이선스 상태가 정상이고 클러스터 구성 준비가 다음 단계로 표시된 상태](../assets/images/getting-started/hci-cube-license/license-stage-dark.jpg){ .cube-capture-dark loading=lazy }](../assets/images/getting-started/hci-cube-license/license-stage-dark.jpg){ .glightbox data-type="image" data-width="min(80vw, 1920px)" data-gallery="hci-license-details-dark" }

## 등록이 완료되지 않을 때 { #license-troubleshooting }

화면에 표시된 상태에 따라 아래 항목을 확인합니다.

| 화면 상태 | 확인할 항목 |
| --- | --- |
| **선택된 파일 없음** 또는 **실행** 비활성 | 파일 선택 창에서 대상 파일을 선택하고 **열기**를 눌렀는지 확인합니다. 라이선스 관리 창에 파일명이 표시되면 **실행**을 누릅니다. |
| **실행** 후 오류 | 오류 메시지를 기록하고, 현재 호스트와 파일의 발급 대상이 일치하는지 확인합니다. 발급받은 원본 파일을 다시 선택합니다. |
| 시작일·만료일이 예상과 다름 | 호스트의 날짜·시간과 발급 안내의 유효 기간을 확인합니다. 표시된 기간이 발급 정보와 다르면 발급 담당자에게 확인합니다. |
| 성공 메시지 후에도 단계가 바뀌지 않음 | 상단의 **상태 새로고침**을 누른 뒤 **라이선스 관리**에서 등록 상태와 기간을 다시 확인합니다. |

오류가 계속되면 ABLECLOUD 고객 지원에 확인을 요청합니다. 호스트 이름, Cube 버전, 화면에 표시된 오류를 내부 지원 절차에 따라 전달합니다.

같은 절차를 나머지 HCI 호스트에서도 반복합니다. 모든 참여 호스트에서 등록 상태와 유효 기간을 확인했으면 [HCI 클러스터 구성 준비](install-guide-cube-cluster.md)로 이동합니다.
