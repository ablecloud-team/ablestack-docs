# VM용 GFS2 디스크 관리 { .getting-started-guide }

GFS2(Global File System 2)는 여러 호스트가 같은 파일시스템에 접근할 수 있도록 잠금과 펜싱을 사용합니다. 용량을 추가하거나 디스크를 제거하기 전에 공유 장치와 파일시스템의 사용처를 식별합니다.

## Cube의 GFS2 디스크 관리 { #cube-gfs }

Cube **ABLESTACK → VM 스토리지(GFS2)**에서 펜스, 잠금과 마운트를 확인합니다. 변경 중인 스토리지 경로나 장애 상태의 노드가 있다면 작업 전에 복구합니다.

![Cube의 GFS2 펜스·잠금·마운트 상태 예시](../assets/images/getting-started/cube-gfs-light.jpg){ .cube-capture-light data-gallery="cube-gfs-light" loading=lazy }
![Cube의 GFS2 펜스·잠금·마운트 상태 예시](../assets/images/getting-started/cube-gfs-dark.jpg){ .cube-capture-dark data-gallery="cube-gfs-dark" loading=lazy }

Cube의 **GFS 디스크 추가** 화면에서는 여러 항목을 선택해도 한 번에 디스크 하나만 생성됩니다. 대상 LUN 하나를 선택하고 생성 결과와 마운트 상태를 확인한 뒤 다음 LUN을 처리합니다.

| 작업 | 확인 순서 |
| --- | --- |
| 조회 | 디스크 식별자와 마운트 위치를 기록하고 호스트별로 일치하는지 확인합니다. |
| 추가 | **실행 전** 새 LUN이 모든 노드에 보이며 기존 파일시스템이 없는지 확인합니다.<br>**완료 후** 예정 노드의 GFS2 마운트와 Mold 접근을 확인합니다. |
| 확장 | **실행 전** 기존 장치를 늘릴지 새 LUN을 추가할지 정합니다.<br>**완료 후** 모든 호스트에서 새 용량과 파일시스템 접근을 확인합니다. |
| 삭제 | **실행 전** VM, 볼륨과 기본 스토리지 참조를 정리하고 백업을 확인합니다.<br>**완료 후** 장치가 목록에서 빠지고 다른 공유 경로가 정상인지 확인합니다. |

**GFS 디스크 삭제**는 선택한 장치의 데이터를 영구적으로 지울 수 있습니다. 장치 식별자와 대상 작업을 다른 관리자가 검토할 수 있도록 기록하고, 사용처의 제거와 백업 복구 가능성을 확인한 뒤 실행합니다.

작업 후 Cube의 상세 정보와 [Mold 기본 스토리지](../admin-guide/mold/mold-admin-guide-infrastructure-primary-storage.md)를 대조합니다. GFS2가 일부 호스트에서만 보이면 [GFS2의 펜스·잠금·공유 마운트 확인](install-guide-general-virtualization-gfs.md#vm-gfs-ready)에서 경로, 잠금과 펜싱을 확인합니다.
