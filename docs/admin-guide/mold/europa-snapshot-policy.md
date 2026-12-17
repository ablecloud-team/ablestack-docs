# Mold · 스냅샷 정책 { .gui-guide }

업무별 복구 시점 목표에 맞춰 볼륨 스냅샷 주기와 보존 개수를 정합니다.

**화면 경로**　Mold → 스토리지 → 스냅샷 정책

## 대상과 작업 범위 확인

예상 변경량, 백업 시간과 스토리지 여유 공간을 확인합니다. 기존 정책의 실행 시간과 겹치지 않도록 조정합니다.

![Mold → 스토리지 → 스냅샷 정책 화면](../../assets/images/gui-europa/m12.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 정기 스냅샷 생성

정기 스냅샷 생성에서 대상 볼륨, 간격 유형, 실행 시간, 유지 개수와 시간대를 선택합니다. 날짜가 넘어가는 경우 업무 시간대에서의 실제 실행일을 대조합니다.

![정기 스냅샷 생성 입력 화면](../../assets/images/gui-europa/m12f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

첫 예약 시각이 지나면 스냅샷 목록의 원본과 생성 시각을 확인합니다. 이후 가장 오래된 복구 시점이 보존 정책과 맞는지 점검합니다.

## 이어서 보기

[볼륨](mold-admin-guide-storage-volume.md) · [스냅샷](mold-admin-guide-storage-snapshot.md)
