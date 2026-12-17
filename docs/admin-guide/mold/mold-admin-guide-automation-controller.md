# Mold · 오토메이션 컨트롤러 { .gui-guide }

반복 작업을 실행할 Genie 컨트롤러는 Mold에서 운영 상태와 접속 경로를 관리합니다.

**화면 경로**　Mold → 오토메이션 → 오토메이션 컨트롤러

!!! note "서비스 활성화 조건"
    오토메이션을 사용하려면 cloud.automation.service.enabled와 역할 권한을 확인합니다. 활성 상태가 아니라면 컨트롤러 메뉴가 표시되지 않습니다.

## 대상과 작업 범위 확인

컨트롤러 템플릿과 Zone, 컴퓨트 및 네트워크 자원을 확인합니다. 컨트롤러에서 관리 대상과 프로젝트 저장소까지 연결할 수 있어야 합니다.

![오토메이션 컨트롤러 목록](../../assets/images/gui-europa/plus-43.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 오토메이션 컨트롤러 배포

컨트롤러 배포 화면에서 이름과 버전을 선택하고 대상 영역과 네트워크를 지정합니다. 배포 후 컨트롤러가 실행 상태로 바뀌면 해당 행에서 제공하는 접속 동작을 확인합니다.

![오토메이션 컨트롤러 배포 입력 화면](../../assets/images/gui-europa/extra-43.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 접속 기능이 보이지 않을 때

Mold의 계정에 컨트롤러 조회 권한이 있고 해당 컨트롤러가 실행 중인지 확인합니다. 정지, 종료 진행 또는 오류 상태에서는 접속 동작을 사용할 수 없습니다. 관리 주소까지의 라우팅과 접근 정책을 확인한 뒤 조직에서 허용한 보안 연결을 사용합니다.

## 결과 확인

Genie에 로그인해 접근 가능한 조직과 프로젝트를 확인합니다. 정지 전에는 실행 중인 작업과 예약 일정을 확인하고 재기동 후에는 컨트롤러와 실제 작업 가능 상태를 함께 검증합니다.

## 이어서 보기

[컨트롤러 템플릿](mold-admin-guide-automation-controller-templates.md) · [배포된 패키지](mold-admin-guide-automation-deployed-packages.md) · [Genie 접속과 실행 권한](../../administration/genie/userinterface-guide.md)
