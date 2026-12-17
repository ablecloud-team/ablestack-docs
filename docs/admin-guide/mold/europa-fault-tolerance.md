# Mold · FT 장애보호 { .gui-guide }

장애에 대비해 한 업무 VM의 대기 복제본을 준비하려면 원본과 대기 호스트가 같은 장애에 노출되지 않도록 배치합니다.

**화면 경로**　Mold → 컴퓨트 → 가상머신 → 대상 VM

!!! note "보호 기능 확인"
    보호 기능은 지원되는 원본 VM과 대기 호스트를 준비해야 사용할 수 있습니다. 아래에는 상태를 대조할 원본 VM의 상세 화면을 표시했습니다.

## 대상과 작업 범위 확인

보호 대상 장치와 디스크, CPU 호환성, 복제망과 대기 호스트의 용량을 점검합니다. 보호 기능이 제공되는 VM과 역할에서만 등록 작업을 진행합니다.

![장애보호를 적용할 가상머신의 상세 상태](../../assets/images/gui-europa/vm-running.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

VM의 보호 상태에서 원본과 대기 위치, 동기화 범위와 정책을 확인합니다. 최초 동기화가 끝날 때까지 준비 상태와 이벤트를 관찰합니다.

## 보호 상태를 해석하는 기준

**구성 → 글로벌 설정**에서 `cloud.ftctl.service.enabled`가 적용되어 있는지 확인합니다. 이 값이 활성화되어 있어도 VM의 장치와 저장소, 현재 작업과 보호 자격에 따라 실행 가능한 동작이 달라집니다.

![FTCTL 통합 서비스 설정과 적용 시점](../../assets/images/gui-europa/cfg-ft.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

최초 보호 등록은 [보호 등록과 동기화](../../video-guide/protection.md?v=ft-01)에서 확인합니다. 수동 펜스 해제가 필요하면 [펜스 해제와 원복](../../video-guide/protection.md?v=ft-02)을 참고해 원본 격리와 데이터의 최신 상태를 먼저 검증합니다.

## 결과 확인

보호 등록과 동기화 완료를 구분합니다. 펜싱이 남으면 원본과 대기 측의 실행 상태 및 디스크 쓰기 권한을 확인한 후 정해진 복구 절차를 따릅니다. 두 VM을 동시에 시작하지 않습니다.

## 이어서 보기

[DR 사이트](mold-admin-guide-infrastructure-dr-cluster.md) · [백업](mold-admin-guide-storage-backup.md)
