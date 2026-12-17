# Mold · 스냅샷 { .gui-guide }

개별 데이터 디스크만 이전 상태로 되돌리거나 복구 시험에 사용할 때 볼륨 스냅샷을 생성합니다.

**화면 경로**　Mold → 스토리지 → 스냅샷

## 대상과 작업 범위 확인

대상 볼륨의 ID와 연결 VM을 확인합니다. 여러 볼륨에 걸쳐 기록하는 업무는 쓰기 일관성을 먼저 확보합니다.

![Mold → 스토리지 → 스냅샷 화면](../../assets/images/gui-europa/m11.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

볼륨의 작업에서 스냅샷 생성을 선택하고 복구 시각을 구분할 이름을 입력합니다. 목록에서 원본 볼륨과 작업 상태를 확인합니다.

## 특정 VM의 디스크 선택

VM 상세에서 **작업 → VM 볼륨 스냅샷 생성**을 선택합니다. 연결 디스크가 여러 개라면 먼저 볼륨 이름과 유형을 확인합니다. 비동기 백업 사용 여부는 조직의 복구 요구에 맞춰 정합니다.

![스냅샷 원본 볼륨과 이름 지정](../../assets/images/gui-europa/vm-disksnap.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

복구 시험에서는 스냅샷으로 별도 볼륨을 만들고 격리된 VM에 연결합니다. 원본을 교체하기 전에 파일과 애플리케이션 데이터를 검증합니다.

## 동영상으로 따라 하기

- [볼륨·VM 스냅샷과 복원](../../video-guide/storage.md?v=st-02)

## 이어서 보기

[스냅샷 정책](europa-snapshot-policy.md) · [백업](mold-admin-guide-storage-backup.md)
