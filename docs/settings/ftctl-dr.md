# ftctl · 디스크 복제와 DR { .settings-reference }

초기 전체 복제와 증분 복제의 동시 작업 한도를 나눠 설정합니다. 같은 호스트에서 이관 도구를 함께 실행할 때는 각 도구의 NBD 장치 범위가 겹치지 않아야 합니다.

공통 파일 `/etc/ablestack/ablestack-vm-ftctl.conf`를 먼저 읽고 명령행의 --config, --policy, --dry-run을 처리한 뒤 선택된 파일을 다시 읽습니다. 마지막 파일에 같은 키가 있으면 그 값이 명령행 값을 덮어쓸 수 있습니다. 모의 실행 여부는 실행 전에 최종 구성을 확인하세요.

일회성 reconcile은 다음 호출에서 파일을 읽습니다. 이미 상주 중인 DR 스케줄러의 환경을 바꾸려면 복제 상태를 확인한 뒤 해당 계획의 프로세스를 새로 시작합니다.

[설정 찾기](index.md) · [도구별 설정 위치와 적용 순서](apply.md#qemu-tools)

<!-- settings:entries -->
