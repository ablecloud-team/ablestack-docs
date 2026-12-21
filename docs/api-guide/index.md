# API 가이드 { .api-guide }

전산팀이 사내 포털에 가상머신의 실행 상태를 표시하려면 먼저 포털이 어느 VM을 조회할지 정해야 합니다. 서로 다른 부서에서 같은 이름을 사용할 수 있으므로 Mold 화면에서 선택한 VM의 고유 식별자(UUID)를 기준으로 삼습니다. 첫 실습에서는 그 VM을 변경하지 않고 화면의 상태와 API 응답을 대조합니다.

[실습 파일 모두 받기](europa-api.zip){ .md-button .md-button--primary }
[명령과 인자 찾기](reference.md){ .md-button }

## 업무에 맞는 시작점

한 가지 도구만 필요하면 아래에서 해당 절을 선택하세요. 모든 예제는 같은 방식으로 대상 영역과 VM을 지정합니다.

| 하려는 일 | 먼저 읽을 문서 | 확인할 결과 |
| --- | --- | --- |
| 계정에 허용된 명령과 인자 확인 | [Mold API](mold.md) · [API 레퍼런스](reference.md) | 필수 인자와 권한, 처리 방식 |
| 터미널에서 한 대씩 점검 | [CMK CLI](cmk.md) | 영역과 VM의 UUID |
| 사내 포털과 운영 도구 개발 | [Java](java.md) · [Python](python.md) · [Go](go.md) | 같은 VM의 이름과 실행 상태 |
| 운영 대상 목록 만들기 | [Ansible](ansible.md) | 실행 중인 VM과 기본 NIC의 접속 주소 |
| 승인받은 구성으로 VM 배포 | [Terraform](terraform.md) | 변경 계획, 생성된 VM ID, 재실행 결과 |
| GPU, 이관, 보호 상태 점검 | [Europa 운영 예제](operations.md) · [오류 처리](automation.md) | 작업 결과와 실제 자원 상태 |

## 1. 접속 주소와 권한 확인

사내 관리망에서 Mold에 접속할 수 있는 PC를 준비합니다. 아래 명령은 Linux 또는 WSL의 Bash와 Python 3.10 이상을 기준으로 합니다. Java, Go, CMK, Ansible, Terraform은 각 절에서 필요한 도구만 설치합니다.

1. 관리자가 안내한 Mold 접속 주소를 확인합니다. 예를 들어 웹 화면이 `https://mold.example.com:18443/client`라면 API 주소는 `https://mold.example.com:18443/client/api`입니다. 프록시를 사용하는 환경은 [웹 서버와 API 접속](../settings/server.md)에서 외부 주소를 확인합니다.
2. 사내 인증서를 사용하면 관리자가 제공한 루트 CA 또는 인증서 묶음의 지문을 대조하고 PEM 파일의 절대 경로를 준비합니다. 접속 이름이나 IP가 인증서의 대체 이름(SAN)에 포함되어야 합니다.
3. Mold의 **계정**에서 실습할 사용자와 역할을 확인합니다. 관리자가 허용한 API 키 쌍을 준비하고, 조회 권한부터 부여합니다. 기존 업무 시스템의 키를 교체하면 해당 연동이 끊길 수 있으므로 별도 키 쌍을 사용합니다. [역할 설정 영상](../video-guide/access.md?v=id-04)에서 권한 설정 순서를 확인할 수 있습니다.

## 2. 예제 준비

다운로드한 ZIP 파일이 있는 폴더에서 **새 Bash 세션**을 엽니다. 키 입력값이 셸 기록에 남지 않도록 아래 스크립트는 터미널에서 입력을 받습니다. 디버그 출력이나 명령 추적은 끕니다.

```bash
unzip europa-api.zip
cd europa-api
set +x
source ./connect.sh
```

API 주소와 CA 파일 경로를 차례로 입력합니다. 운영체제가 이미 신뢰하는 인증서라면 CA 경로에서 Enter를 누릅니다. 이어서 API Key와 Secret Key를 입력합니다. 두 키는 화면에 표시되지 않습니다.

`connect.sh`는 현재 셸에 필요한 환경변수를 설정합니다. 개별 클라이언트를 직접 구성할 때는 다음 이름을 사용합니다.

| 사용 도구 | 접속 주소 | API 키와 시크릿 |
| --- | --- | --- |
| Python · Java · Go · Ansible | `MOLD_ENDPOINT` | `MOLD_KEY` · `MOLD_SECRET` |
| CMK | `CMK_URL` | `CMK_API_KEY` · `CMK_SECRET_KEY` |
| Terraform | `CLOUDSTACK_API_URL` | `CLOUDSTACK_API_KEY` · `CLOUDSTACK_SECRET_KEY` |

## 3. 영역과 VM 선택

이후 예제는 압축을 푼 `europa-api` 폴더에서 실행합니다. 먼저 현재 계정의 접근 범위를 확인합니다. 응답에는 내부 인프라 정보가 포함될 수 있으므로 필요한 필드만 업무 기록에 옮깁니다.

```bash
python3 mold.py listCapabilities
python3 mold.py listZones
```

`capability`와 `zone`이 반환되면 사용할 영역의 `id`를 복사합니다. `read` 명령에서 복사한 값을 입력하고 Enter를 누릅니다.

```bash
read -r -p '영역 UUID > ' MOLD_ZONE_ID
export MOLD_ZONE_ID
python3 mold.py inventory
```

각 행은 VM의 UUID, 이름, 상태 순서입니다. 목록이 비어 있으면 계정의 소유 범위와 프로젝트를 확인합니다. 새로 설치한 환경에 VM이 없다면 [Terraform의 전용 시험 VM 만들기](terraform.md#lab)부터 진행할 수 있습니다.

```bash
read -r -p 'VM UUID > ' MOLD_VM_ID
export MOLD_VM_ID
python3 mold.py listVirtualMachines "id=$MOLD_VM_ID"
```

`virtualmachine` 배열에서 `id`와 `zoneid`가 선택한 값과 일치하는지 확인합니다. `state`가 `Running`이면 하이퍼바이저에서 VM이 실행 중입니다. 업무 서비스가 정상인지 판단하려면 별도로 게스트의 서비스 상태와 접속 여부를 확인합니다.

## 실습을 마칠 때

조회만 했다면 실습 셸을 닫아 환경변수를 해제합니다. VM을 만든 경우에는 생성에 사용한 도구의 회수 절차를 먼저 따릅니다. 팀에서 관리하는 Terraform 상태 파일은 다음 변경과 회수에 필요하므로 보존합니다. 비밀값이나 서명된 요청 주소를 명령 기록, 화면 캡처, Git에 남기지 않습니다.

!!! note "검증 환경"
    4.10 Europa의 KVM 시험 환경에서 조회용 명령과 별도 실습 VM을 사용했습니다. 서버의 내부 빌드 문자열에는 `4.23.0.0-Mold.Europa`가 표시될 수 있습니다. 설치한 플러그인과 역할에 따라 사용할 수 있는 명령은 달라집니다.
