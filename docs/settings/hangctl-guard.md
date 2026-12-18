# hangctl · 보호 검사 { .settings-reference }

공유 스토리지와 libvirt 장애는 여러 VM의 응답에 영향을 줄 수 있습니다. 호스트나 클러스터 전체의 문제를 개별 VM 문제로 오인하지 않도록 보호 조건과 정비 상태를 함께 확인합니다.

기본 파일은 `/etc/ablestack/ablestack-vm-hangctl.conf`입니다. --config로 파일을 먼저 선택하고 기본값과 파일을 읽은 다음 명령행 정책 및 --dry-run을 반영합니다. 잘못된 파일 값은 실행 옵션을 적용하기 전에 거부될 수 있습니다.

서비스는 한 번씩 scan을 실행합니다. 기본 타이머는 부팅 후 2분, 이후 60초 간격으로 요청합니다. 진행 중에 설정이 바뀌면 자동 복구를 보류하고 다음 점검에서 새 파일을 읽습니다.

[설정 찾기](index.md) · [도구별 설정 위치와 적용 순서](apply.md#qemu-tools)

<!-- settings:entries -->
