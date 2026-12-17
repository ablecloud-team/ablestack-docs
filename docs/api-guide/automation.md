# 운영 자동화와 오류 처리 { .api-guide }

사내 결재 시스템이 VM 생성 요청을 전송한 직후 연결이 끊기면 요청이 실패했는지, 이미 처리 중인지 바로 알기 어렵습니다. 같은 요청을 다시 보내기 전에 기존 작업을 찾을 수 있도록 사내 요청 번호, Mold 작업 ID, 실제 자원 ID를 구분해 기록합니다.

## 태그 한 개로 비동기 흐름 확인

[공통 환경](index.md)을 설정하고 `docs-`로 시작하는 전용 시험 VM을 선택합니다. 이 예제에는 `listVirtualMachines`, `listTags`, `createTags`, `deleteTags`, `queryAsyncJobResult` 권한이 필요합니다. **기존 업무 VM에는 실행하지 마세요.** 태그 기반 자동화 규칙이 있는 조직은 시험용 키 `docs-europa-check`가 작동 조건에 포함되지 않는지 먼저 확인합니다.

```bash
read -r -p '시험 VM의 정확한 이름 > ' MOLD_TAG_VM_NAME
export MOLD_TAG_VM_NAME
python3 tag_job.py
```

프로그램은 UUID와 이름을 대조하고 같은 키가 없을 때만 태그를 만듭니다. 생성 작업과 삭제 작업의 UUID가 순서대로 출력되고 마지막에 `태그 생성과 회수 완료`가 표시됩니다. 각 작업을 접수한 시점, 작업이 성공한 시점, 자원의 상태가 확인된 시점을 구분합니다.

<!-- sample: tag_job.py -->

## 응답이 끊긴 경우

실행이 중단됐다면 출력된 마지막 작업 UUID로 조회합니다. `wait`는 기존 작업을 기다리며 태그를 새로 만들지 않습니다.

```bash
read -r -p '확인할 작업 UUID > ' MOLD_JOB_ID
python3 mold.py queryAsyncJobResult "jobid=$MOLD_JOB_ID"
python3 mold.py wait "$MOLD_JOB_ID"
python3 mold.py listTags "resourceid=$MOLD_VM_ID" resourcetype=UserVm
```

`jobstatus`가 0이면 아직 실행 중입니다. 1이면 자원에서 변경 결과를 대조하고, 2이면 오류 코드와 업무 이력을 확인합니다. 생성 후 삭제 전에 중단되어 시험 태그가 남았다면 콘솔에서 대상 UUID와 `trial-` 뒤의 UUID가 일치하는지 확인한 후 해당 키와 값만 제거합니다.

## 생성 실패 후 부분 생성 점검 { #partial }

작업 ID를 받지 못했을 때는 신청한 이름과 영역, 계정, 작업 시각으로 기존 자원을 먼저 찾습니다. [Terraform 실습](terraform.md#lab)에서는 오류가 반환됐어도 `Error` 상태의 VM이 남는 경우가 있었습니다.

```bash
python3 mold.py listAsyncJobs page=1 pagesize=10
python3 mold.py listEvents page=1 pagesize=10
python3 mold.py listWebhookDeliveries page=1 pagesize=10
```

1. 요청 시각 전후의 이벤트를 찾아 실제 생성 작업이 접수됐는지 확인합니다. 다음 페이지가 있으면 `page`를 증가시킵니다.
2. VM이 남아 있으면 해당 UUID로 [볼륨과 NIC](operations.md#guest)를 확인합니다. Terraform 상태와 달라졌다면 먼저 기존 VM을 관리할지, 실패한 시험 자원을 회수할지 결정합니다.
3. 호스트를 찾을 수 없다는 오류가 표시되면 호스트 상태와 아키텍처, 오퍼링의 호스트·스토리지 태그, 스토리지 접근, 네트워크 서비스 조건을 비교합니다. 시험 환경에서는 대상 호스트와 RBD 풀의 태그를 지정하고 L2 네트워크를 사용한 조합으로 배포했습니다.
4. 이후 처리만 실패했다면 VM을 다시 만들지 않고 실패한 단계부터 진행합니다. 예를 들어 게스트 구성 실패 시 같은 UUID를 사용해 해당 Ansible 작업만 다시 실행합니다.

## 오류를 구분하는 기준

HTTP 상태 코드만으로 원인을 확정하기 어려울 때는 명령 이름과 서버의 오류 설명을 함께 확인합니다. 오류 원문에는 내부 정보가 포함될 수 있으므로 공유 전 비밀값을 가립니다.

| 관측 결과 | 먼저 확인할 내용 | 다음 행동 |
| --- | --- | --- |
| TLS 연결 실패 | 발급 CA, 인증서 유효 기간, 접속 이름과 SAN | 신뢰할 수 있는 CA 경로와 주소를 수정합니다. |
| 인증 실패 또는 접근 거부 | 키 쌍, 사용자 상태, 시각 차이, 역할과 프로젝트 | 동일한 계정에서 `listApis`로 허용 범위를 확인합니다. |
| HTTP 431 | 필수 인자 누락 또는 기능 비활성화 | 예를 들어 프로세스 조회에서는 VM UUID와 전역 설정을 확인합니다. |
| HTTP 432 | 명령의 사용 조건 | 시험 서버는 `api.throttling.enabled`가 꺼져 있어 `getApiLimit`을 호출할 수 없었습니다. |
| HTTP 530 | 명령 탐색 실패 또는 자원 배치 실패 등 서버의 상세 사유 | `listApis`에서의 실패와 VM 생성 중 실패를 구분하고 해당 작업 이력을 확인합니다. |
| 시간 초과 | 접수 ID 유무와 자원 상태 | 읽기 요청은 간격을 두고 재시도합니다. 변경은 선행 작업의 결과를 먼저 확인합니다. |

## 사내 포털과 연결하기

Webhook 수신부에서는 같은 알림을 여러 번 받아도 처리 결과가 바뀌지 않도록 이벤트 식별자를 기록합니다. 알림이 늦게 도착하면 현재 VM 상태를 다시 조회해 오래된 결과로 화면을 덮어쓰지 않습니다. 수신 시스템의 인증과 접근 권한, 보관 정책은 조직에서 설정합니다.

[정책 자동화와 API 연동](../architecture/operations-automation.md)의 승인 절차에 맞춰 Terraform은 인프라 구성을 관리하고, Ansible 또는 [Genie](../architecture/book-of-genie.md)는 게스트 설정을 맡도록 업무를 분리할 수 있습니다.
