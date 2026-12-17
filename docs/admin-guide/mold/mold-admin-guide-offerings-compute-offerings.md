# Mold · 컴퓨트 오퍼링 { .gui-guide }

같은 업무에 동일한 CPU와 메모리를 제공하려면 컴퓨트 오퍼링을 만듭니다. 고정 규격은 표준 서버에, 사용자가 크기를 정하는 규격은 허용 범위를 정할 수 있는 업무에 적합합니다.

**화면 경로**　Mold → 서비스 오퍼링 → 컴퓨트 오퍼링

## 대상과 작업 범위 확인

필요한 코어 수와 메모리, CPU 성능, 루트 디스크의 저장 방식을 결정합니다. 호스트 태그와 스토리지 태그를 동시에 만족하는 배치 후보가 있는지 확인합니다.

![Mold → 서비스 오퍼링 → 컴퓨트 오퍼링 화면](../../assets/images/gui-europa/m55match.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 컴퓨트 오퍼링 추가

컴퓨트 오퍼링 추가에서 유형을 선택하고 코어, CPU와 메모리를 입력합니다. 사용자 지정 방식은 최소·최대 범위를 확인하고 GPU가 필요한 경우 장치와 프로필 제약을 대조합니다.

![컴퓨트 오퍼링 추가 입력 화면](../../assets/images/gui-europa/m55f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 기존 오퍼링의 영향 범위

현재 오퍼링을 선택한 뒤 **가상머신** 탭에서 참조하는 VM을 확인합니다. 기존 규격을 변경하는 것과 새 규격으로 이전하는 방법 중 관리 정책에 맞는 방식을 선택합니다. VM을 옮기기 전에 대상 규격의 디스크, GPU와 배치 요구를 대조합니다.

![오퍼링 상세와 사용하는 VM 확인](../../assets/images/gui-europa/m55d.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

VM 생성의 이미지·컴퓨트 단계에 표시되는지 확인합니다. 시험 VM을 배포한 뒤 상세의 할당 자원과 실제 호스트 및 루트 볼륨의 저장 위치를 비교합니다.

## 동영상으로 따라 하기

- 컴퓨트 오퍼링 생성과 적용　[GFS2](../../video-guide/offerings.md?v=of-01-gfs2) · [Glue](../../video-guide/offerings.md?v=of-01-glue)
- [오퍼링 액세스 범위와 상태 관리](../../video-guide/offerings.md?v=of-07)

## 이어서 보기

[호스트](mold-admin-guide-infrastructure-hosts.md) · [기본 스토리지](mold-admin-guide-infrastructure-primary-storage.md) · [GPU 카드 유형](europa-gpu.md)
