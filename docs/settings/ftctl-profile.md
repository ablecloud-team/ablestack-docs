# ftctl · VM별 프로필 { .settings-reference }

Mold가 관리하는 VM은 관리 화면의 보호 작업을 통해 프로필을 동기화합니다. 직접 관리하는 프로필은 주·보조 호스트의 연결 주소와 디스크 매핑을 대조합니다.

공통 파일 `/etc/ablestack/ablestack-vm-ftctl.conf`를 먼저 읽고 명령행의 --config, --policy, --dry-run을 처리한 뒤 선택된 파일을 다시 읽습니다. 마지막 파일에 같은 키가 있으면 그 값이 명령행 값을 덮어쓸 수 있습니다. 모의 실행 여부는 실행 전에 최종 구성을 확인하세요.

일회성 reconcile은 다음 호출에서 파일을 읽습니다. 이미 상주 중인 DR 스케줄러의 환경을 바꾸려면 복제 상태를 확인한 뒤 해당 계획의 프로세스를 새로 시작합니다. VM별 파일은 기본적으로 `/etc/ablestack/ftctl.d/{VM 이름}.conf`에 있으며 프로필에 저장한 값이 공통 기본값보다 우선합니다.

[설정 찾기](index.md) · [도구별 설정 위치와 적용 순서](apply.md#qemu-tools)

<!-- settings:entries -->
