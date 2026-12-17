# Mold · 백업 스케줄 { .gui-guide }

VM별로 일정한 복구 시점을 확보하려면 백업 스케줄을 확인합니다. 스냅샷 정책과 외부 백업 제공자의 보존 정책은 서로 다르게 동작할 수 있습니다.

**화면 경로**　Mold → 스토리지 → 백업 스케줄

## 대상과 작업 범위 확인

대상 VM에 적용된 백업 오퍼링과 제공자가 예약을 지원하는지 확인합니다. 예정 시각에 다른 복제나 대규모 이관 작업이 집중되지 않도록 시간을 배분합니다.

![백업 스케줄 목록](../assets/images/gui-europa/plus-schedule.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 백업 스케줄 생성

백업 스케줄 생성에서 대상과 실행 간격, 시간을 선택합니다. 시간대와 최대 백업 수를 확인하고 한 VM에 같은 정책이 이미 있는지 조회합니다.

![백업 스케줄 생성 입력 화면](../assets/images/gui-europa/extra-schedule.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

첫 예약 시각이 지난 뒤 백업 목록에서 VM 이름, 복구 시점과 상태를 확인합니다. 예약을 해제한 뒤에도 기존 복구본의 보존 여부를 확인합니다.

## 이어서 보기

[백업](../admin-guide/mold/mold-admin-guide-storage-backup.md) · [백업 오퍼링](../admin-guide/mold/mold-admin-guide-offerings-backup-offerings.md) · [백업 저장소](../admin-guide/mold/mold-admin-guide-configration-backup-repository.md)
