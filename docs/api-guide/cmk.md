# CMK CLI { .api-guide }

야간 점검 중 한 대의 VM이 어느 영역에서 실행 중인지 확인할 때는 터미널에서 CMK를 사용합니다. [공통 준비](index.md)에서 설정한 키로 먼저 영역을 조회하고, 같은 VM을 명령줄과 대화형 셸에서 찾아봅니다.

## 배포본 선택과 설치

[ABLESTACK CloudMonkey v6.6.1](https://github.com/ablecloud-team/ablestack-cloudmonkey/releases/tag/v6.6.1)은 Mold의 HMAC-SHA256 서명을 지원합니다. Linux와 macOS는 CPU에 맞는 압축 파일, Windows는 해당 ZIP, Rocky Linux 9.9는 x86_64 또는 aarch64 RPM을 선택할 수 있습니다. 운영망에서 직접 다운로드할 수 없으면 관리망에서 배포 파일과 체크섬을 받아 반입합니다.

다음은 Linux x86_64용 설치 절차입니다. 검증에 성공한 파일만 사용자 실행 경로에 설치합니다.

```bash
(
  set -eu
  package=ablestack-cloudmonkey-6.6.1-linux-amd64
  base=https://github.com/ablecloud-team/ablestack-cloudmonkey/releases/download/v6.6.1
  work=$(mktemp -d)
  cd "$work"
  curl -fL -O "$base/$package.tar.gz"
  curl -fL -O "$base/SHA256SUMS"
  grep -F "$package.tar.gz" SHA256SUMS | sha256sum -c -
  tar -xzf "$package.tar.gz"
  install -Dm755 "$package/cmk" "$HOME/.local/bin/cmk"
)
export PATH="$HOME/.local/bin:$PATH"
cmk -v
```

실행 파일의 이름은 `cmk`입니다. 버전 출력에는 기반 프로젝트 이름도 표시됩니다. 검증한 빌드는 `6.6.1`, 커밋 앞부분은 `930aa1ea`입니다. 다른 버전이 표시되면 `command -v cmk`로 실행 경로를 확인합니다.

## 접속 대상과 프로필 선택

한 번만 접속할 때는 `source ./connect.sh`로 설정한 환경변수를 사용합니다. `CMK_URL`, `CMK_API_KEY`, `CMK_SECRET_KEY`가 한 쌍의 자격증명과 해당 서버를 가리켜야 합니다. 사설 CA는 Linux에서 `SSL_CERT_FILE`로 전달됩니다.

여러 관리망을 구분할 때는 보호된 설정 파일의 프로필을 사용합니다. `CMK_CONFIG`는 기존 파일을, `CMK_PROFILE` 또는 `-p`는 기존 프로필을 선택합니다. 이때 프로필에 저장된 주소와 키가 적용됩니다. 운영 프로필을 선택한 상태에서 시험 서버의 환경변수만 바꾸면 잘못된 대상으로 요청할 수 있습니다.

키 쌍과 로그인 정보가 모두 있으면 CMK는 키를 먼저 사용합니다. ID·비밀번호 방식이 필요한 환경에서는 키가 없는 별도 프로필을 사용하고 세션을 관리합니다. 기존 프로필의 이전 서명 설정은 SHA256으로 이관됩니다. [프로필 이관 규칙](https://github.com/ablecloud-team/ablestack-cloudmonkey/blob/v6.6.1/MOLD_COMPATIBILITY.md)을 확인하세요.

## 명령 동기화와 첫 조회

새 서버로 바꾸거나 권한이 변경되면 명령 캐시부터 갱신합니다. 이후 세 명령은 목록 확인, 명령 설명 확인, 대상 VM 확인 순서입니다.

```bash
cmk sync
cmk -o json listZones
cmk -o json listApis name=listVirtualMachines
cmk -o json listVirtualMachines "id=$MOLD_VM_ID"
```

`sync`가 발견한 API 개수를 출력하면 명령 탐색이 완료된 것입니다. 계정마다 수가 다를 수 있습니다. 마지막 응답에서 선택한 VM의 `id`와 `state`를 확인합니다. 결과를 프로그램에 넘길 때는 `-o json`, 사람이 행 단위로 읽을 때는 `-o table`을 사용합니다.

## 터미널에서 반복 점검

```bash
cmk -o table listVirtualMachines "zoneid=$MOLD_ZONE_ID" page=1 pagesize=20
cmk -o table listVolumes "virtualmachineid=$MOLD_VM_ID"
cmk -o table listNics "virtualmachineid=$MOLD_VM_ID"
```

VM 상태가 정상이어도 업무에 필요한 볼륨이나 NIC가 없을 수 있습니다. 볼륨의 상태와 NIC의 네트워크를 [관리 화면](../video-guide/virtual-machines.md?v=vm-01)에서 선택한 구성과 비교합니다. 대화형으로 확인하려면 `cmk`만 실행하고 셸 안에서 `listZones`처럼 명령 이름을 입력합니다. 마칠 때는 `exit`를 입력합니다.

명령이 보이지 않으면 현재 프로필과 `sync` 결과를 확인합니다. 서명이 거부되면 [오류 처리 순서](automation.md)를 따릅니다. 디버그 출력에는 요청 정보가 포함될 수 있으므로 원문을 그대로 공유하지 않습니다.
