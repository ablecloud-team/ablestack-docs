# Ansible 연동 { .api-guide }

여러 VM을 관리할 때 고정된 IP 목록을 수작업으로 갱신하면 새 VM을 빠뜨리기 쉽습니다. 이 실습에서는 Ansible 제어 노드가 Mold에서 VM을 조회하고 인벤토리를 만듭니다. 조회와 VM 생성은 Mold API로 처리하므로 게스트의 SSH 계정이 없어도 됩니다.

## 설치 범위 선택

[ABLESTACK Mold Collection](https://github.com/ablecloud-team/ansible-collection-ablestack)의 검증 커밋은 `835f7a95`입니다. 검증 당시에는 Galaxy에 공개된 버전이 없어 소스에서 후보 패키지를 만들었습니다. 다음 두 패키지는 버전이 같아도 포함하는 모듈이 다릅니다.

| 패키지 | 사용 범위 |
| --- | --- |
| 0.1.0 첫 배포 후보 | `zone_info`, `instance_info`, `instance` 모듈과 `instance` 인벤토리 플러그인으로 아래 실습을 진행합니다. |
| 개발판 | 71개 모듈과 인벤토리 플러그인을 제공합니다. 네트워크, SharedFS, NAS 백업 등은 [개발판의 확장 범위](https://github.com/ablecloud-team/ansible-collection-ablestack/blob/835f7a95c7f220880139c82649468a5d5f3eb022/docs/mold-extensions.md)를 확인하세요. |

[공통 실습 파일](index.md)을 풀고 `europa-api` 폴더로 이동합니다. Python 3.12, curl과 tar가 필요합니다. 다음 절차는 첫 배포 후보에 한정합니다. 운영용 키를 주입하기 전에 설치 파일을 준비하는 편이 좋습니다.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install ansible-core==2.19.15 cs==5.2.0
export ANSIBLE_COLLECTIONS_PATH="$VIRTUAL_ENV/collections"
build=$(mktemp -d)
rev=835f7a95c7f220880139c82649468a5d5f3eb022
url=https://codeload.github.com/ablecloud-team/ansible-collection-ablestack
curl -fL "$url/tar.gz/$rev" -o "$build/source.tgz"
mkdir "$build/source" "$build/candidate"
tar -xzf "$build/source.tgz" --strip-components=1 -C "$build/source"
(
  set -eu
  cd "$build/source"
  python .github/release/package.py --tag v0.1.0 --out "$build/candidate"
  cd "$build/candidate"
  sha256sum --check SHA256SUMS
)
```

체크섬 검사가 성공하면 후보 파일을 설치합니다. 폐쇄망에서는 같은 방법으로 외부에서 패키지를 만든 후 승인된 패키지와 Python 의존성을 제어 노드로 반입합니다.

```bash
ansible-galaxy collection install "$build/candidate/ablestack-mold-0.1.0.tar.gz" \
  --offline -p "$ANSIBLE_COLLECTIONS_PATH"
ansible-doc -t module -l ablestack.mold
ansible-doc -t inventory -l ablestack.mold
```

새 셸을 열었다면 가상환경을 다시 활성화하고 `ANSIBLE_COLLECTIONS_PATH`를 지정합니다. `source ./connect.sh`로 인증값을 설정합니다. 컬렉션의 전용 클라이언트가 HMAC-SHA256 서명을 처리하므로 Python cs 패키지 자체는 수정하지 않습니다.

## VM 한 대 확인

[대상 선택](index.md)에서 지정한 `MOLD_ZONE_ID`와 `MOLD_VM_ID`를 사용합니다. 제어 노드에서 실행하도록 `localhost,`의 끝에 쉼표를 붙입니다.

```bash
ansible-playbook -i localhost, ansible/inspect.yml
```

출력에서 영역 이름, VM UUID와 실행 상태가 맞고 `failed=0`, `changed=0`이면 조회에 성공했습니다. 플레이북은 전체 API 응답을 출력하지 않고 일치하는 한 대의 식별자와 상태만 보여 줍니다.

<!-- sample: ansible/inspect.yml -->

## 실행 중인 VM으로 인벤토리 구성

게스트에 접속하려면 기본 NIC에 사용할 수 있는 주소가 있어야 합니다. 아래 구성은 주소가 없는 VM을 건너뜁니다. 인벤토리 파일 이름은 `mold-instances.yml`로 끝나야 플러그인이 인식합니다.

<!-- sample: ansible/mold-instances.yml -->

```bash
ansible-inventory -i ansible/mold-instances.yml --graph
ansible-inventory -i ansible/mold-instances.yml --list
```

`--graph`에서 VM 이름과 영역·상태 그룹을 확인합니다. `--list`의 `_meta.hostvars`에서 해당 VM의 `ansible_host`를 찾으면 실제 접속 주소를 확인할 수 있습니다. 같은 이름의 VM이 여러 대라면 UUID로 대상을 구분합니다.

시험한 L2 환경에서는 Mold가 기본 NIC의 IP를 보유하지 않아 첫 구성에서 두 VM을 모두 건너뛰었습니다. 이때는 다음 명령으로 자산 목록부터 확인합니다.

```bash
ansible-inventory -i ansible/mold-names.mold-instances.yml --graph
```

이 파일은 이름을 주소로 선택하며 주소가 없는 VM도 목록에 표시합니다. 게스트 작업을 실행하기 전에는 제어 노드에서 이름이 올바른 VM으로 해석되는지, 필요한 접속 권한이 있는지 확인합니다.

## 별도 시험 VM 생성과 재실행

!!! warning "변경 작업"
    승인된 시험용 영역에 전용 템플릿, 서비스 오퍼링, 네트워크와 여유 용량이 필요합니다. [배포 입력값 확인](terraform.md#inputs)에서 네 UUID를 설정합니다. Terraform이 관리하는 VM과 겹치지 않는 새 이름을 사용하세요. 같은 이름의 기존 VM이 있으면 실행하지 않습니다.

아래 명령은 실행 계획을 먼저 보여 줍니다. 첫 결과에서 대상이 새 VM 한 대인지 확인합니다. `--check`는 실제 배치를 수행하지 않으므로 호스트와 저장소의 최종 배치 결과까지 보장하지 않습니다.

```bash
read -r -p '새 시험 VM 이름 (docs-ans-로 시작) > ' MOLD_LAB_NAME
export MOLD_LAB_NAME
python3 mold.py listVirtualMachines "name=$MOLD_LAB_NAME"
ansible-playbook -i localhost, ansible/provision.yml --check
```

대상이 비어 있고 새 VM 생성이 필요할 때만 다음 명령을 실행합니다. 완료 후 같은 명령을 한 번 더 실행합니다.

```bash
ansible-playbook -i localhost, ansible/provision.yml
```

첫 실행은 `changed=1`, 같은 구성의 두 번째 실행은 `changed=0`이며 둘 다 `failed=0`이어야 합니다. 변경 의도가 없는 재실행에서 값이 바뀐다면 VM 이름, 오퍼링과 실행 상태를 비교합니다.

<!-- sample: ansible/provision.yml -->

실습을 마치면 Mold에서 새로 만든 VM의 이름, UUID와 연결 볼륨을 확인합니다. 보존해야 할 데이터가 없을 때 해당 시험 VM만 회수합니다. 운영 조직의 보존 정책에 따라 영구 삭제 시점을 결정합니다.
