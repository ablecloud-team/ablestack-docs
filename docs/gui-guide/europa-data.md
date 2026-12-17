# Mold · 데이터 디스크 연결과 분리 { .gui-guide }

실행 중인 VM에 별도 데이터 디스크가 필요하다면 VM 상세의 볼륨 탭에서 생성과 연결을 함께 요청할 수 있습니다. 이 실습은 사용하지 않는 시험 디스크를 추가하고 데이터를 보존하는 방식으로 분리합니다.

**화면 경로**　Mold → 컴퓨트 → 가상머신

게스트에 연결할 디스크 번호와 사용 가능한 스토리지, 필요한 용량을 확인합니다. 루트 디스크와 별개인 새 이름을 준비합니다.

## 1. 기존 디스크 확인

루트 디스크와 연결된 데이터 디스크의 크기와 번호를 기록합니다. 새 공간이 필요하면 **생성 및 연결**, 이미 보존한 볼륨을 다시 사용하려면 **기존 볼륨 연결**을 선택합니다.

![볼륨 탭의 연결 작업 선택](../assets/images/gui-europa/tab6.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 2. 크기와 위치 선택

시험 환경에서는 대상 풀의 태그가 맞는 사용자 지정 디스크 오퍼링을 선택하고 1 GiB를 지정했습니다. 번호를 비워두면 자동으로 배정됩니다. 루트용 0번과 예약 번호 3번은 데이터 디스크에 지정하지 않습니다.

![데이터 디스크 오퍼링과 크기 지정](../assets/images/gui-europa/add-data.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 3. 생성과 연결 확인

볼륨 작업 상태에서 생성과 연결이 모두 완료됐는지 확인합니다. 생성만 성공하고 연결이 실패하면 먼저 기존 볼륨 목록에서 해당 ID를 찾습니다. 같은 이름으로 또 생성하면 불필요한 볼륨이 남습니다.

![볼륨 생성과 연결 완료](../assets/images/gui-europa/volume-status.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

루트 디스크와 별도로 새 디스크가 나타납니다. 운영체제에서 새 장치를 확인하기 전에 기존 데이터를 가진 볼륨을 초기화하지 않도록 대상 ID를 대조합니다.

![VM에 연결된 데이터 디스크](../assets/images/gui-europa/volume-after.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 4. 보존하며 분리하기

게스트에서 파일 쓰기를 마치고 사용 중인 파일 시스템을 해제합니다. 시험에서는 게스트가 사용하지 않은 데이터 디스크를 선택해 **디스크 분리**를 눌렀습니다.

![분리 대상과 보존 옵션 확인](../assets/images/gui-europa/detach-data.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

**연결 해제 후 보존**은 디스크를 남깁니다. 삭제 또는 영구 삭제를 선택하면 복구 방법이 달라지므로 데이터를 계속 사용할 때는 보존을 유지합니다.

![볼륨 연결 해제 완료](../assets/images/gui-europa/detach-status.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

스토리지 → 볼륨에서 같은 이름을 검색합니다. 시험 볼륨은 분리 후에도 준비 상태로 남았고 VM 연결 정보가 해제됐습니다.

![분리 후 다시 찾은 시험 볼륨](../assets/images/gui-europa/volume-saved.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

분리 후 보존을 선택하면 VM의 볼륨 탭에서는 사라지지만 스토리지의 볼륨 목록에는 남습니다. 다시 사용할 때는 기존 볼륨 연결에서 해당 ID를 선택합니다.

## 이어서 보기

[볼륨](../admin-guide/mold/mold-admin-guide-storage-volume.md) · [스냅샷](../admin-guide/mold/mold-admin-guide-storage-snapshot.md) · [디스크 오퍼링](../admin-guide/mold/mold-admin-guide-offerings-disk-offerings.md)
