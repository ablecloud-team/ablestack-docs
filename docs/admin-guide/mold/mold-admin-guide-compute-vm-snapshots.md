# Mold · VM 스냅샷 { .gui-guide }

운영체제 패치를 적용하기 전처럼 짧은 시간 안에 원래 VM 상태로 돌아갈 필요가 있을 때 VM 스냅샷을 사용합니다.

**화면 경로**　Mold → 컴퓨트 → VM 스냅샷

## 대상과 작업 범위 확인

대상 VM과 연결된 디스크, 저장 공간, 업무 정지 가능 시간을 확인합니다. 데이터베이스는 애플리케이션의 일관성을 확보합니다. 장기 보관본은 별도로 백업합니다.

![Mold → 컴퓨트 → VM 스냅샷 화면](../../assets/images/gui-europa/m02.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## VM 스냅샷 생성

VM 스냅샷 생성을 누르고 대상과 복구 시점을 식별할 이름을 지정합니다. 메모리를 함께 저장할 수 있는지는 현재 하이퍼바이저와 VM 상태를 기준으로 결정합니다.

![VM 스냅샷 생성 입력 화면](../../assets/images/gui-europa/m02f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## VM 스냅샷과 볼륨 스냅샷 비교

| 작업 | 대상 | 사전에 확인할 사항 |
| --- | --- | --- |
| VM 스냅샷 생성 | VM의 복구 시점 | 메모리 저장 여부와 일시정지로 인한 영향 |
| VM 볼륨 스냅샷 생성 | 선택한 디스크 | 연결 VM의 쓰기 상태와 대상 볼륨 ID |

VM 상세의 VM 스냅샷 탭에서 현재 복구 지점과 새로 만들 시점을 대조합니다.

![VM별 스냅샷 이력](../../assets/images/gui-europa/tab10.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

작업 메뉴에서 VM 스냅샷 생성을 선택하면 이름, 설명, 메모리와 일시정지 조건을 검토할 수 있습니다.

![메모리 포함과 일시정지 옵션](../../assets/images/gui-europa/vm-snap.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

완료 상태와 생성 시각을 확인합니다. 되돌리면 해당 시점 이후의 변경이 사라질 수 있으므로 현재 데이터를 보존한 다음 대상과 시점을 다시 확인합니다.

## 이어서 보기

[스냅샷](mold-admin-guide-storage-snapshot.md) · [백업](mold-admin-guide-storage-backup.md)
