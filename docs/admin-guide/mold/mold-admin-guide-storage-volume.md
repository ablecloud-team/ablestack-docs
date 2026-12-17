# Mold · 볼륨 { .gui-guide }

업무 VM의 데이터 공간을 늘릴 때는 새 볼륨을 추가할지 기존 볼륨을 확장할지 먼저 결정합니다. 둘은 게스트에서 수행할 작업이 다릅니다.

**화면 경로**　Mold → 스토리지 → 볼륨

## 대상과 작업 범위 확인

기존 볼륨의 유형, 연결 VM, Zone과 스토리지 풀을 확인합니다. 새 데이터 볼륨은 대상 VM과 연결할 수 있는 위치와 오퍼링을 선택합니다.

![Mold → 스토리지 → 볼륨 화면](../../assets/images/gui-europa/tab6.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 볼륨 생성

볼륨 생성에서 소유자·이름과 디스크 오퍼링을 지정합니다. 사용자 지정 규격은 크기와 IOPS 조건을 확인하고 즉시 연결할 VM이 있으면 인스턴스에 연결을 선택합니다.

![볼륨 생성 입력 화면](../../assets/images/gui-europa/m10f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

VM의 볼륨 탭에서 연결과 용량을 확인합니다. 게스트가 새 장치를 인식하면 기존 데이터 유무를 확인한 뒤 사용합니다. 기존 볼륨 확장 시에는 게스트 파일 시스템의 확장 여부도 확인합니다.

## 동영상으로 따라 하기

- [볼륨 생성·연결·확장·분리](../../video-guide/storage.md?v=st-01)
- [공유 볼륨과 이중화 환경 준비](../../video-guide/high-availability.md?v=ha-01)
- [공유 볼륨 연결과 경로 관리](../../video-guide/high-availability.md?v=ha-03)

## 이어서 보기

[데이터 디스크 연결과 분리](../../gui-guide/europa-data.md) · [디스크 오퍼링](mold-admin-guide-offerings-disk-offerings.md) · [스냅샷](mold-admin-guide-storage-snapshot.md)
