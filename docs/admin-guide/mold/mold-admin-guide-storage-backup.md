# Mold · 백업 { .gui-guide }

업무 파일을 복구하거나 VM 전체를 되돌릴 때는 먼저 Over가 보관한 복구 시점을 선택합니다. 백업이 등록된 Zone과 해당 제공자에 접근할 권한이 필요합니다.

**화면 경로**　Mold → 스토리지 → 백업

!!! note "백업 제공자 필요"
    backup.framework.enabled와 Zone별 백업 제공자, 사용자 권한을 확인합니다. 연동한 제공자에 따라 등록과 복구 방식이 달라집니다.

## 대상과 작업 범위 확인

VM에 연결된 백업 오퍼링과 최근 성공한 시각, 보존 기간을 확인합니다. 증분 백업을 사용할 때는 기준 백업과 이어지는 복구 지점이 유효해야 합니다.

![백업 목록](../../assets/images/gui-europa/plus-25.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

새 백업은 대상 VM에서 오퍼링을 지정하고 즉시 실행할지 예약할지 결정합니다. 복원 시에는 원본을 교체하는지 별도 VM으로 만드는지, 어떤 디스크와 네트워크를 사용할지 검토합니다.

## 메뉴가 보이지 않거나 복구 지점이 없을 때

먼저 **구성 → 글로벌 설정**에서 `backup.framework.enabled`와 적용 시점을 확인합니다. 서비스 활성화 후에도 실제 제공자가 연결되어 있어야 복구 지점을 만들 수 있습니다.

![백업 및 복구 프레임워크의 적용 시점](../../assets/images/gui-europa/cfg-backup.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

백업 화면에서는 이름, 상태, 크기, 가상 크기, VM 이름과 오퍼링을 함께 확인합니다. 복원은 보존 기간이 남은 정상 복구본을 대상으로 진행합니다. 증분 복원에 필요한 선행 복구 지점을 개별 삭제하지 않습니다.

## 결과 확인

작업 내역과 실제 복구된 VM을 대조합니다. 격리된 네트워크에서 부팅, 파일과 업무 서비스를 검증한 뒤에만 기존 서비스와 전환합니다.

## 동영상으로 따라 하기

- [가상머신 백업과 복원](../../video-guide/protection.md?v=bk-01)

## 이어서 보기

[백업 스케줄](../../gui-guide/europa-schedule.md) · [백업 오퍼링](mold-admin-guide-offerings-backup-offerings.md) · [백업 저장소](mold-admin-guide-configration-backup-repository.md) · [DR 사이트](mold-admin-guide-infrastructure-dr-cluster.md)
