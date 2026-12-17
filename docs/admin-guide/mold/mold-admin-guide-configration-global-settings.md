# Mold · 글로벌 설정 { .gui-guide }

Mold 동작을 바꿀 때는 먼저 해당 키가 어느 범위에 적용되고 언제 효력이 생기는지 확인합니다. 같은 이름의 설정도 대상별 재정의가 있을 수 있습니다.

**화면 경로**　Mold → 구성 → 글로벌 설정

## 대상과 작업 범위 확인

전체 설정에서 정확한 키를 검색하거나 컴퓨트, 스토리지 등 분류 탭을 선택합니다. 설정 키와 설명을 대조해 유사한 이름의 항목을 구별합니다.

![Mold → 구성 → 글로벌 설정 화면](../../assets/images/gui-europa/m60.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

현재값, 기본값과 적용 시점을 기록합니다. 관리 서버 재시작이 필요하면 작업 시간을 확보한 뒤 편집합니다. 기본값으로 재설정은 직전에 입력한 값으로 되돌리는 기능과 다릅니다.

## 적용 시점 읽기

| 확인할 값 | 의미 |
| --- | --- |
| 현재값 | 대상에 설정된 값입니다. 상위 설정과 개별 적용 범위를 구분합니다. |
| 기본값 | 사용자 지정값을 해제했을 때의 기준입니다. |
| 적용 시점 | 즉시 적용인지 다음 작업부터인지, 서비스 재시작이 필요한지 확인합니다. |

키별 상세 조건과 파일 위치는 [설정 찾기](../../settings/index.md)에서 확인합니다. 여러 서버가 같은 환경을 관리하는 경우 각 서버의 적용 시점이 달라지지 않도록 정비 계획을 맞춥니다.
## 프로세스 관리 키 찾기

검색창에 `vm.process.management.enabled`를 입력합니다. 이 항목의 적용 시점은 **동적 적용**입니다. 권한이 없는 계정에 프로세스 제어 기능을 허용하는 변경이 되지 않도록 필요한 역할과 대상을 먼저 확인합니다.

![프로세스 관리 설정의 현재값과 기본값](../../assets/images/gui-europa/cfg-proc.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

편집 아이콘을 누르면 설정의 이름과 영문 키, 변경 전 값이 함께 나타납니다. 키와 값만 확인할 때는 취소로 닫습니다.

![설정 편집 창에서 영문 키와 적용 대상 확인](../../assets/images/gui-europa/cfg-proc-edit.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

다음은 **서비스 재시작 필요**로 표시되는 설정의 예입니다. 현재값이 바뀌어도 활성화 여부는 관리 서버가 새 설정을 읽고 난 뒤 새 세션에서 확인해야 합니다.

![오토메이션 서비스의 적용 시점](../../assets/images/gui-europa/cfg-genie.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

저장 후 다시 검색해 값을 확인합니다. 실제 적용 시점이 지난 뒤 새 세션과 대상 자원의 동작을 검증합니다. 이상이 있으면 변경 전 기록한 값과 범위로 복원합니다.

## 이어서 보기

[관리 서버](mold-admin-guide-infrastructure-management-server.md) · [이벤트](mold-admin-guide-events.md)
