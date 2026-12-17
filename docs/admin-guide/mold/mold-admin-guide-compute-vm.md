# Mold · 가상머신 { .gui-guide }

VM의 전원을 변경하거나 디스크를 추가하기 전에 이름과 내부 이름, 소유 계정과 Zone을 확인합니다. 같은 표시 이름을 사용하는 다른 부서의 VM을 선택하지 않도록 합니다.

**화면 경로**　Mold → 컴퓨트 → 가상머신

## 대상과 작업 범위 확인

컴퓨트에서 가상머신을 열고 실행 상태와 프로젝트 범위를 정합니다. 검색에 이름을 입력한 뒤 해당 행의 호스트와 할당 자원을 확인합니다.

![Mold → 컴퓨트 → 가상머신 화면](../../assets/images/gui-europa/m01match.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

VM 이름을 누르면 상세 화면이 열립니다. 업무별 탭에서는 자원 상태를 조회하고 상단의 작업 메뉴에서는 현재 상태에서 가능한 작업을 선택합니다.

## 작업별 안내

| 현재 업무 | 시작할 화면 |
| --- | --- |
| 템플릿으로 처음 배포 | [가상머신 생성 6단계](../../gui-guide/europa-create.md) |
| 전원·사양·태그·이동 | [VM 작업과 상태 확인](../../gui-guide/europa-manage.md) |
| 수집된 IP와 부하 비교 | [IP 구성·메트릭·프로세스](../../gui-guide/europa-observe.md) |
| 추가 디스크 관리 | [데이터 디스크 연결과 분리](../../gui-guide/europa-data.md) |
| 복구 시점과 장기 보관 | [VM 스냅샷](mold-admin-guide-compute-vm-snapshots.md) · [백업](mold-admin-guide-storage-backup.md) |
| 다른 가상화 환경에서 이전 | [인스턴스 가져오기와 이관](mold-admin-guide-tools-import-export-instances.md) |

## 결과 확인

변경 직후 상세 화면의 상태와 이벤트 탭을 대조합니다. 전원 명령이 끝난 뒤 게스트의 네트워크와 업무 서비스도 확인합니다.

## 동영상으로 따라 하기

- Rocky 가상머신 생성과 설치　[GFS2](../../video-guide/images.md?v=im-11-gfs2) · [Glue](../../video-guide/images.md?v=im-11-glue)
- Ubuntu 가상머신 생성과 설치　[GFS2](../../video-guide/images.md?v=im-12-gfs2) · [Glue](../../video-guide/images.md?v=im-12-glue)
- Windows 가상머신과 드라이버·도구 설치　[GFS2](../../video-guide/images.md?v=im-13-gfs2) · [Glue](../../video-guide/images.md?v=im-13-glue)
- [가상머신 목록과 상세 화면 탐색](../../video-guide/virtual-machines.md?v=ui-02)
- [가상머신 생성 마법사 사용](../../video-guide/virtual-machines.md?v=vm-01)
- [가상머신 콘솔과 전원 관리](../../video-guide/virtual-machines.md?v=vm-02)
- [가상머신 NIC·ISO·게스트 도구 관리](../../video-guide/virtual-machines.md?v=vm-03)
- [가상머신 복제와 사양 변경](../../video-guide/virtual-machines.md?v=vm-04)
- [가상머신 작업 이력과 삭제·복구](../../video-guide/virtual-machines.md?v=vm-07)

## 이어서 보기

[가상머신 생성 6단계](../../gui-guide/europa-create.md) · [VM 작업과 상태 확인](../../gui-guide/europa-manage.md) · [IP 구성·메트릭·프로세스](../../gui-guide/europa-observe.md) · [데이터 디스크 연결과 분리](../../gui-guide/europa-data.md)
