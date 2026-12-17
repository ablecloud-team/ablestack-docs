# Mold · 시스템 오퍼링 { .gui-guide }

시스템 VM의 처리 용량을 조정할 때는 업무 VM용 규격과 분리된 시스템 오퍼링을 사용합니다.

**화면 경로**　Mold → 서비스 오퍼링 → 시스템 오퍼링

## 대상과 작업 범위 확인

콘솔 프록시, 2차 스토리지 VM, 가상 라우터 등 대상의 역할과 현재 부하를 확인합니다. 규격 변경에 필요한 재기동 또는 재생성 영향을 검토합니다.

![Mold → 서비스 오퍼링 → 시스템 오퍼링 화면](../../assets/images/gui-europa/m56.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 시스템 서비스 오퍼링 추가

시스템 서비스 오퍼링 추가에서 시스템 VM 유형을 먼저 선택하고 CPU 코어와 메모리, 스토리지와 배치 조건을 입력합니다.

![시스템 서비스 오퍼링 추가 입력 화면](../../assets/images/gui-europa/m56f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

대상 유형과 규격이 일치하는지 확인합니다. 적용 후에는 콘솔 접속, 이미지 다운로드 또는 가상 네트워크 서비스가 정상인지 역할별로 시험합니다.

## 동영상으로 따라 하기

- [시스템 오퍼링 유형과 적용 조건](../../video-guide/offerings.md?v=of-03)

## 이어서 보기

[시스템 VM](mold-admin-guide-infrastructure-system-vms.md) · [가상 라우터](mold-admin-guide-infrastructure-virtual-routers.md)
