# Mold · 기본 스토리지 { .gui-guide }

기본 스토리지는 VM의 실행 디스크를 보관합니다. 배포 실패를 조사할 때는 전체 여유량과 선택한 호스트에서의 접근 가능 여부를 함께 확인합니다.

**화면 경로**　Mold → 인프라스트럭쳐 → 기본 스토리지

## 대상과 작업 범위 확인

범위, 풀 유형과 태그를 확인합니다. 오퍼링의 스토리지 태그와 클러스터에서 접근 가능한 풀이 일치해야 합니다.

![Mold → 인프라스트럭쳐 → 기본 스토리지 화면](../../assets/images/gui-europa/m44.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 기본 스토리지 추가

기본 스토리지 추가에서 Zone 또는 클러스터 범위를 지정하고 제공자와 프로토콜을 선택합니다. Glue Block은 대상 모니터와 풀을 확인하고 공유 파일 시스템은 모든 대상 호스트의 연결 경로를 확인합니다.

![기본 스토리지 추가 입력 화면](../../assets/images/gui-europa/m44f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 배치 대상을 좁히는 순서

| 확인 범위 | 기준 |
| --- | --- |
| 위치 | VM의 Zone, Pod 또는 지정한 클러스터에서 접근할 수 있는 풀인지 확인합니다. |
| 장치와 형식 | 하이퍼바이저와 이미지 형식이 저장소에서 사용할 수 있는지 확인합니다. |
| 배치 태그 | 호스트 태그와 스토리지 태그 조건을 모두 만족하는 후보가 남는지 확인합니다. |
| 사용량 | 전체 여유 공간뿐 아니라 예약된 용량, 성능 제한과 복구에 필요한 여유를 확인합니다. |

풀 상세에서 브라우저와 설정, 이벤트를 확인합니다. 저장소 관리 경로와 운영 데이터에 영향을 주는 삭제 작업을 구분합니다.

![기본 스토리지 상세에서 확인할 항목](../../assets/images/gui-europa/m44d.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

목록에서 연결 상태와 실제 여유량을 확인합니다. 시험 볼륨을 연결해 선택한 풀에 배치되는지 검증하고, 정비 전에는 해당 풀을 사용하는 VM을 확인합니다.

## 동영상으로 따라 하기

- [호스트 로컬 RAW·QCOW2 가상머신 생성](../../video-guide/virtual-machines.md?v=vm-06)

## 이어서 보기

[스토리지 풀](../glue/glue-admin-guide-pools.md) · [이미지](../glue/glue-admin-guide-block-images.md) · [디스크 오퍼링](mold-admin-guide-offerings-disk-offerings.md)
