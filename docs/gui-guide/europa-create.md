# Mold · 가상머신 생성 6단계 { .gui-guide }

새로운 업무 서버를 준비할 때는 누구의 자원으로 어느 위치에 배치할지 먼저 결정합니다. 이 절에서는 KVM용 템플릿으로 시험 VM 한 대를 만든 뒤 사양을 확인하고 직접 시작합니다.

**화면 경로**　Mold → 컴퓨트 → 가상머신

이미지의 준비 상태와 오퍼링, 네트워크가 같은 Zone에서 함께 사용 가능한지 확인합니다. 이미 같은 이름의 VM이 있다면 새 이름을 선택합니다.

## 생성 화면 열기

컴퓨트 → 가상머신에서 같은 이름의 VM이 없는지 검색합니다. **가상머신 추가**를 누르면 여섯 단계가 열립니다. 이 예제는 사내 시험용 L2 네트워크에서 작은 Linux VM 한 대를 생성합니다. 화면의 이름과 용량은 예시입니다.

![가상머신 목록에서 가상머신 추가 선택](../assets/images/gui-europa/m01.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 1. 기본 정보

대상 Zone을 정하고 Pod, 클러스터와 호스트를 지정할 필요가 있는지 확인합니다. 자동 배치가 가능하면 불필요하게 호스트를 고정하지 않습니다. 소유자 유형과 도메인, 계정을 확인한 뒤 고유한 이름을 입력합니다. 이번 실습은 생성 수를 1로 두고 **가상머신 생성 후 바로 시작**을 끈 상태에서 진행합니다.

![소유자와 배치 위치, 이름과 생성 수 확인](../assets/images/gui-europa/deploy1.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 2. 이미지·컴퓨트

템플릿, ISO, 볼륨 스냅샷 중 사용할 원본을 선택합니다. 이 예제는 Other 계열의 시험 템플릿을 선택하고 1 vCPU와 메모리 1 GiB를 제공하는 오퍼링을 지정했습니다. **운영체제 필터를 변경한 뒤에도 오른쪽 이미지 이름이 원하는 템플릿인지 확인합니다.**

![템플릿과 컴퓨트 오퍼링 선택](../assets/images/gui-europa/deploy2.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

오퍼링이 표시되지 않으면 소유 계정, CPU 아키텍처, 호스트 태그와 기본 스토리지 태그를 대조합니다. 호스트가 온라인이어도 두 태그를 동시에 만족하는 후보가 없으면 배치할 수 없습니다.

## 3. 스토리지

컴퓨트 오퍼링에 지정된 루트 디스크 조건을 확인합니다. 다른 디스크 오퍼링을 적용할 때와 기존 조건에서 크기만 바꿀 때는 서로 다른 옵션을 사용합니다. 이 예제에서는 기본값을 유지하고 별도 데이터 디스크는 부팅 후 연결합니다.

![루트 디스크 오퍼링과 크기, 데이터 디스크 선택](../assets/images/gui-europa/deploy3.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 4. 네트워크·접속

대상 업무에 허용된 네트워크를 선택하고 NIC 설정에서 기본 네트워크를 확인합니다. 네트워크가 여러 개라면 관리 트래픽이 어느 NIC로 나갈지 검토합니다. SSH 키가 필요한 이미지라면 소유 계정에 등록된 공개 키를 선택합니다.

![기본 네트워크와 NIC, SSH 키 쌍 확인](../assets/images/gui-europa/deploy4.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 5. 고급 설정

기본 설정으로 운영할 수 있는지 검토합니다. 추가 설정이 필요한 경우에만 고급 설정 표시를 열고 이미지의 부팅 방식과 초기화 조건을 대조합니다. 실습에서는 추가 값을 입력하지 않았습니다.

![고급 설정과 우측 구성 요약](../assets/images/gui-europa/deploy5.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 6. 검토와 생성

이름과 소유 계정, 수량, 부팅 이미지, 오퍼링, 디스크와 네트워크가 처음 계획한 내용과 같은지 확인합니다. 잘못된 항목은 해당 단계로 돌아가 수정합니다. 확인이 끝나면 **가상머신 생성**을 한 번 누르고 요청이 접수됐는지 확인합니다.

![가상머신 생성 직전의 최종 검토](../assets/images/gui-europa/deploy6.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 생성한 VM 시작하기

상세 화면에서 **정지된 상태**와 선택한 템플릿을 확인합니다. 이 시점에는 생성 요청을 다시 제출하지 않습니다.

![바로 시작을 끈 VM의 생성 완료 상태](../assets/images/gui-europa/vm-stopped.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

**작업 → 시작**을 선택합니다. 확인 창에서 대상 이름과 ID를 다시 확인하고 시작을 누릅니다.

![시작 작업의 대상과 서비스 영향 확인](../assets/images/gui-europa/vm-start-confirm.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

실제 시험 VM이 실행 중으로 바뀌면 상세 탭에서 이름과 자원 정보를 확인합니다.

![시작한 가상머신의 상세 상태](../assets/images/gui-europa/vm-running.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

생성 후 목록에서 VM을 선택합니다. 바로 시작을 선택하지 않은 경우 정지된 상태가 정상입니다. 시작한 뒤에는 실행 상태와 게스트 부팅을 따로 확인합니다.

## 이어서 보기

[가상머신](../admin-guide/mold/mold-admin-guide-compute-vm.md) · [VM 작업과 상태 확인](europa-manage.md) · [컴퓨트 오퍼링](../admin-guide/mold/mold-admin-guide-offerings-compute-offerings.md) · [가상머신용 네트워크](../admin-guide/mold/mold-admin-guide-network-guest-networks.md)
