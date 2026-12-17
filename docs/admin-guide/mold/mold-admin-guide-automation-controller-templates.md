# Mold · 컨트롤러 템플릿 { .gui-guide }

Genie를 사용할 부서에 컨트롤러를 제공하려면 먼저 Mold에서 지원하는 컨트롤러 템플릿과 배포 조건을 확인합니다.

**화면 경로**　Mold → 오토메이션 → 컨트롤러 템플릿

!!! note "서비스 활성화 조건"
    오토메이션을 사용하려면 cloud.automation.service.enabled와 역할 권한을 확인합니다. 활성 상태가 아니라면 컨트롤러 메뉴가 표시되지 않습니다.

## 대상과 작업 범위 확인

자동화 서비스의 사용 여부와 템플릿 관리 권한을 확인합니다. 대상 Zone에서 준비된 이미지의 버전, CPU 아키텍처와 최소 자원 조건을 점검합니다.

![컨트롤러 템플릿 목록](../../assets/images/gui-europa/plus-42.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 컨트롤러 템플릿 버전 생성

컨트롤러 템플릿 화면에서 지원 버전과 이미지를 연결합니다. 이미 배포된 컨트롤러가 참조하는 버전은 유지하고 새 버전을 구분할 수 있는 이름을 사용합니다.

![컨트롤러 템플릿 버전 생성 입력 화면](../../assets/images/gui-europa/automation-image.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 이미지 등록 방법 선택

**템플릿**은 Mold에 이미 등록되어 해당 Zone에서 사용할 수 있는 컨트롤러용 이미지를 연결합니다. **URL**은 새 이미지를 내려받아 등록할 때 사용합니다. 일반 Linux 템플릿을 컨트롤러용 이미지로 임의 지정하지 않습니다.

![URL을 선택한 경우 표시되는 Zone과 하이퍼바이저·형식·OS 유형](../../assets/images/gui-europa/automation-url.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

지원 버전을 등록하고 템플릿 상태를 확인합니다. 이미지가 준비되지 않았으면 다운로드 위치와 접근 권한, 선택한 형식과 Zone을 확인한 뒤 배포 단계로 이동합니다.

## 결과 확인

컨트롤러 배포의 버전 선택 목록과 대상 Zone의 준비 상태를 확인합니다. 템플릿이 없으면 이미지 등록과 접근 권한부터 검토합니다.

## 이어서 보기

[오토메이션 컨트롤러](mold-admin-guide-automation-controller.md) · [Genie 접속과 실행 권한](../../administration/genie/userinterface-guide.md)
