# Mold · Affinity 그룹 { .gui-guide }

같은 서비스의 주 VM과 대기 VM이 한 호스트에 집중되지 않도록 배치 조건을 정합니다.

**화면 경로**　Mold → 컴퓨트 → Affinity 그룹

## 대상과 작업 범위 확인

두 VM을 수용할 수 있는 호스트 수와 공유 스토리지 접근 범위를 확인합니다. 배치 조건을 모두 지킬 수 없으면 새 VM을 시작하지 못할 수 있습니다.

![Mold → 컴퓨트 → Affinity 그룹 화면](../../assets/images/gui-europa/m09.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 새 Affinity 그룹 추가

새 Affinity 그룹에서 소유자, 이름과 유형을 선택합니다. 함께 배치할지 분리할지에 따라 유형을 정하고 VM 생성이나 Affinity 변경에서 연결합니다.

![새 Affinity 그룹 추가 입력 화면](../../assets/images/gui-europa/m09f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

배포 후 VM별 호스트를 비교합니다. 조건 때문에 배치가 실패했다면 사용 가능한 호스트와 태그를 점검한 뒤 완화 여부를 결정합니다.

## 동영상으로 따라 하기

- [두 VM에 공유 데이터 볼륨 연결](../../video-guide/high-availability.md?v=ha-02)

## 이어서 보기

[가상머신 그룹](mold-admin-guide-compute-vm-group.md) · [호스트](mold-admin-guide-infrastructure-hosts.md)
