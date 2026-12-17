# Mold · 백업 오퍼링 { .gui-guide }

백업 오퍼링은 어떤 VM에 어느 제공자의 보호 정책을 적용할지 정합니다. VM 배포 오퍼링과 독립적으로 관리합니다.

**화면 경로**　Mold → 서비스 오퍼링 → 백업 오퍼링

!!! note "백업 제공자 필요"
    backup.framework.enabled와 Zone별 백업 제공자, 사용자 권한을 확인합니다. 연동한 제공자에 따라 등록과 복구 방식이 달라집니다.

## 대상과 작업 범위 확인

Zone에서 활성화된 제공자와 저장 위치를 확인합니다. NAS, Commvault, NetBackup, Veeam은 연동 방식과 제공되는 작업이 다를 수 있습니다.

![백업 오퍼링 목록](../../assets/images/gui-europa/plus-68.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 백업 오퍼링 가져오기

제공자가 제공하는 정책을 선택하거나 지원하는 오퍼링을 등록합니다. 보존 주기와 증분·복원 지원 여부, 사용 가능한 계정 범위를 대조합니다.

![백업 오퍼링 가져오기 입력 화면](../../assets/images/gui-europa/extra-68.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 제공자 정책 연결

시험 환경에서 NAS, Commvault, NetBackup과 Veeam 계열 제공자가 목록에 포함되는 것을 확인했습니다. 실제 연결된 백업 서버의 유무와 목록 표시 여부는 다릅니다. **백업 오퍼링 가져오기**에서 대상 Zone과 제공자를 확인하고, 공급 시스템의 정책에 대응하는 외부 아이디를 선택합니다. 사용자 기반 백업 허용과 공개 여부에 따라 일반 계정의 사용 범위가 달라집니다.

## 결과 확인

시험 VM에 적용한 뒤 백업 실행 시각과 복구 지점을 확인합니다. 정책을 해제하거나 교체하기 전에 이미 보관된 복구본의 처리 방식을 확인합니다.

## 동영상으로 따라 하기

- [백업 오퍼링 등록과 VM 적용](../../video-guide/offerings.md?v=of-06)

## 이어서 보기

[백업](mold-admin-guide-storage-backup.md) · [백업 저장소](mold-admin-guide-configration-backup-repository.md)
