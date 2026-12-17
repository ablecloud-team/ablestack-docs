# Mold · 백업 저장소 { .gui-guide }

백업을 보관할 저장소를 준비할 때는 복구 작업을 수행할 호스트에서도 같은 데이터를 읽을 수 있어야 합니다.

**화면 경로**　Mold → 인프라스트럭쳐 → 백업 저장소

!!! note "백업 제공자 필요"
    backup.framework.enabled와 Zone별 백업 제공자, 사용자 권한을 확인합니다. 연동한 제공자에 따라 등록과 복구 방식이 달라집니다.

## 대상과 작업 범위 확인

제공자별 저장소 등록 지원 여부와 대상 Zone을 확인합니다. 네트워크 경로, 접근 권한, 여유 용량과 복구에 필요한 읽기 권한을 준비합니다.

![백업 저장소 목록](../../assets/images/gui-europa/plus-75.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 백업 저장소 추가

백업 저장소에서 사용할 제공자와 경로를 입력합니다. 외부 백업 시스템이 정책과 저장소를 관리하는 경우 해당 시스템의 등록 결과를 연결합니다.

![백업 저장소 추가 입력 화면](../../assets/images/gui-europa/extra-75.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 저장소 입력 항목

저장소 이름에는 대상 업무와 보호 범위를 표시합니다. **주소**에는 관리 서버 한 대의 로컬 경로가 아니라 해당 제공자가 접근할 수 있는 저장소 주소를 입력합니다. 유형에 맞는 마운트 옵션과 Zone을 지정합니다. 크로스 존 인스턴스 생성을 허용하기 전에는 대상 영역에서 저장소를 읽을 수 있는지 확인합니다.

## 결과 확인

작은 시험 VM의 백업과 복구로 읽기·쓰기를 검증합니다. 저장소에 보관된 복구본이 있으면 보존 기간과 이전 여부를 확인한 뒤 연결을 해제합니다.

## 동영상으로 따라 하기

- [백업 복사 이력과 보존 정책](../../video-guide/protection.md?v=bk-02)

## 이어서 보기

[백업](mold-admin-guide-storage-backup.md) · [백업 오퍼링](mold-admin-guide-offerings-backup-offerings.md)
