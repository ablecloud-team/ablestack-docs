# NetBackup 연동 파일 { .settings-reference }

호스트 구성 도구가 정책과 복원 감시용 파일을 생성합니다. 정책 이름과 호스트 ID를 대조하고, 인증 정보는 연동 도구로 변경합니다.

대상 KVM 호스트의 `/etc/ablestack/netbackup/`에서 정책별 파일, `restore.conf`, `restore-watcher.conf`를 구분합니다. 같은 키도 읽는 작업이 다릅니다. 재구성하면 도구가 이 파일들을 다시 작성할 수 있습니다.

[설정 찾기](index.md) · [적용 범위와 변경 절차](apply.md) · [버전 비교](changes.md)

<!-- settings:entries -->
