# Mold · VM 작업과 상태 확인 { .gui-guide }

같은 VM이라도 전원이 꺼져 있을 때와 실행 중일 때 선택할 수 있는 작업이 다릅니다. 먼저 작업 범위와 중단 가능 시간을 확인합니다.

**화면 경로**　Mold → 컴퓨트 → 가상머신

목록에서 VM을 선택하고 소유자와 고유 ID를 대조합니다. 전원을 바꾸기 전에 업무 담당자에게 영향과 복구 방법을 확인합니다.

## 전원 상태에 맞는 작업 선택

정지된 VM에서 작업을 열면 시작과 일부 오프라인 구성 변경을 선택할 수 있습니다. 디스크 위치를 바꾸기 전에는 현재 볼륨과 연결 관계를 기록합니다.

![정지된 VM의 작업 메뉴](../assets/images/gui-europa/vm-actions.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

실행 중에는 정지, 재시작과 가상머신 마이그레이션 등 상태에 맞는 동작이 표시됩니다. 보호 정책이나 다른 작업이 진행 중인 경우 버튼이 제한될 수 있습니다.

![실행 중인 VM의 작업 메뉴](../assets/images/gui-europa/vm-live-actions.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

| 목표 | 선택 기준 | 완료 확인 |
| --- | --- | --- |
| 콘솔 접속 | 부팅 화면을 확인하려면 콘솔 보기를 선택합니다. 콘솔 URL은 접근 권한이 있는 사람에게만 전달합니다. | 부팅과 로그인 화면 |
| 자원 변경 | 편집과 확장에서 변경 가능한 항목을 확인하고 필요한 정지 시간과 여유 용량을 확인합니다. | 할당 자원과 게스트 인식값 |
| 복제 | 원본과 다른 이름, 대상 소유자, 중복 IP와 호스트 이름의 충돌 방지 방안을 준비합니다. | 복제본의 새 ID와 NIC |
| 호스트 이동 | CPU·장치 호환성, 대상 여유와 디스크 접근성을 확인합니다. | 이동한 호스트와 서비스 응답 |
| 계정 변경 | 루트·데이터 디스크와 네트워크가 대상 계정에서도 사용 가능한지 확인합니다. | 새 소유자와 접근 권한 |
| 정지와 재시작 | 게스트 쓰기를 정리하고 정상 종료부터 요청합니다. | 전원 상태와 서비스 재접속 |
| 재설치와 삭제 | 루트 디스크의 재구성과 삭제가 필요한지 구분하고 별도 복구본을 확인합니다. | 대상 UUID와 남은 볼륨 |

## 태그로 업무 구분

상세 왼쪽에서 **새 태그**를 선택하고 키와 값을 입력합니다. 실습에서는 용도를 구분하기 위해 `purpose`와 `training`을 입력했습니다. 체크 표시를 눌러 저장합니다.

![태그 키와 값 입력](../assets/images/gui-europa/vm-tag.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

태그를 새로고침한 뒤 같은 VM에 입력한 값이 표시되는지 확인합니다. 사내 자동화가 사용하는 태그를 변경할 때는 먼저 연동 범위를 확인합니다.

![실습 VM에 저장된 태그](../assets/images/gui-europa/vm-tag-done.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 실행 시점과 작업 이력

스케줄 탭에서 실행할 시각과 시간대를 확인합니다. 예약된 시작 또는 정지 작업이 점검 시간과 겹치지 않도록 조정합니다.

![가상머신 스케줄 확인](../assets/images/gui-europa/tab4.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

이벤트에는 시스템이 처리한 작업이 남고 코멘트에는 담당자가 인수인계할 내용을 기록할 수 있습니다.

![선택한 VM의 이벤트 이력](../assets/images/gui-europa/tab11.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 연결과 보호를 해제할 때

ISO를 분리하기 전에는 게스트에서 사용이 끝났는지 확인합니다. SSH 키나 사용자 데이터 재설정에는 게스트의 초기화 도구와 실행 상태가 영향을 줍니다. Affinity를 변경하면 다음 배치에서 이동 가능한 호스트의 범위도 달라집니다.

![VM에 연결된 ISO 확인](../assets/images/gui-europa/tab5.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

**관리 해제**는 Mold가 자원을 관리하는 관계를 변경합니다. **가상머신 삭제**와 목적이 다릅니다. 삭제 보호, 백업·스냅샷 보존 조건과 데이터 볼륨 처리 옵션을 확인하고 대상 ID와 복구 가능 기간이 확정된 경우에만 진행합니다.
## 편집과 복제

편집에서는 VM 표시 명과 그룹, OS 유형, 동적 확장 여부 및 삭제 보호를 확인합니다. 변경하기 전에 **삭제 보호**가 활성화된 이유를 업무 담당자와 대조합니다. 화면에서 보호가 해제되지 않으면 삭제 요청을 진행할 수 없습니다.

![VM 편집에서 소유 자원과 삭제 보호 확인](../assets/images/gui-europa/vm-edit.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

복제 작업은 별도 VM이 필요할 때 선택합니다. 원본과 구분할 이름과 복제 유형을 정하고 시작 여부와 생성 대수를 확인합니다. 고정 IP나 업무 프로그램의 고유 식별자가 겹치는 경우에는 먼저 격리된 네트워크에서 복제본을 준비합니다.

![복제할 이름과 유형, 대수 확인](../assets/images/gui-europa/vm-clone.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## ISO 연결과 마이그레이션

설치 매체는 VM과 같은 Zone에서 준비된 이미지를 고릅니다. 설치가 끝나면 다시 연결 상태와 부팅 순서를 확인합니다.

![가상 광학 드라이브의 ISO 선택](../assets/images/gui-europa/vm-iso.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

실행 호스트만 변경하는 경우와 디스크 위치까지 변경하는 경우에는 필요한 저장소 접근 권한과 소요 시간이 다릅니다. 이동 방식을 선택한 뒤 대상 호스트에서 원본 디스크에 접근할 수 있는지 확인합니다. 로컬 디스크와 GPU 등 호스트 종속 장치가 있으면 이동 가능 조건을 먼저 확인합니다.

![이동 방식과 스토리지 동반 이동 여부](../assets/images/gui-europa/vm-migrate.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 정지와 회수

게스트 서비스를 종료하고 보존해야 하는 데이터의 쓰기가 끝났는지 확인합니다. KVM에서는 정상 정지 요청도 제한 시간을 넘기면 전원이 강제로 차단될 수 있습니다. 장애가 아니라면 강제 옵션을 켜지 않습니다.

![정지 대상과 강제 옵션 확인](../assets/images/gui-europa/vm-stop.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

시험 VM에서는 정지 후 상세 상태를 다시 읽어 확인했습니다.

![전원 정지 처리 후 VM 상태](../assets/images/gui-europa/vm-closed.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

가상머신 삭제 창에서 **최신 상태 다시 확인**으로 삭제 보호·권한·연결 디스크를 확인합니다. 영구 삭제는 복구할 수 없으므로 일반 삭제와 구분합니다. 데이터 디스크의 보존 방식까지 확정하기 전에는 확인을 누르지 마세요.

![가상머신 삭제 전 보호와 연결 볼륨 확인](../assets/images/gui-europa/vm-delete.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

일반 삭제 후에는 **삭제된 상태**로 남을 수 있습니다. 시험에서는 연결된 데이터 볼륨이 없는 것을 확인하고 삭제한 뒤 같은 ID의 상태를 확인했습니다. 영구 삭제는 복구 가능 기간을 포기하는 별도 판단입니다.

![일반 삭제 요청 후 대상과 상태 확인](../assets/images/gui-europa/vm-destroyed.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

이벤트에서 완료 여부를 확인하고 상태와 서비스 응답을 비교합니다. 응답이 지연되더라도 같은 요청을 반복하기 전에 진행 중인 작업이 있는지 확인합니다.

## 이어서 보기

[IP 구성·메트릭·프로세스](europa-observe.md) · [VM 스냅샷](../admin-guide/mold/mold-admin-guide-compute-vm-snapshots.md) · [백업](../admin-guide/mold/mold-admin-guide-storage-backup.md) · [FT 장애보호](../admin-guide/mold/europa-fault-tolerance.md)
