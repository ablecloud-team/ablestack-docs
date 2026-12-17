# Mold · 데이터 볼륨 가져오기 { .gui-guide }

업무 VM 전체를 이전하지 않고 특정 디스크의 데이터만 가져오려면 데이터 볼륨 가져오기를 사용합니다.

**화면 경로**　Mold → 도구 → 인스턴스-볼륨 가져오기

## 대상과 작업 범위 확인

디스크의 소유자, 형식, 용량과 일관성을 확인합니다. 원본을 사용하는 VM이 쓰는 중이면 일관된 복구 지점이나 사본을 준비합니다.

![Mold → 도구 → 인스턴스-볼륨 가져오기 화면](../../assets/images/gui-europa/m71.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 데이터 볼륨 가져오기

도구 모음에서 데이터 볼륨 가져오기를 선택합니다. 원본 저장소에서 볼륨을 선택하고 확인한 뒤 기본 정보와 디스크 오퍼링을 지정합니다. 마지막으로 원본과 대상 풀을 비교합니다.

![데이터 볼륨 가져오기 입력 화면](../../assets/images/gui-europa/m71fv.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

완료 후 스토리지의 볼륨 목록에서 이름, ID와 크기를 확인합니다. 시험 VM에 연결해 파일을 확인하고 원본과 대조합니다. 가져온 디스크를 초기화하지 않습니다.

## 동영상으로 따라 하기

- [스토리지 이미지와 볼륨 가져오기](../../video-guide/storage.md?v=st-03)

## 이어서 보기

[인스턴스 가져오기와 이관](mold-admin-guide-tools-import-export-instances.md) · [볼륨](mold-admin-guide-storage-volume.md)
