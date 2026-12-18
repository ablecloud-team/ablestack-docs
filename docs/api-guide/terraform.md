# Terraform 연동 { .api-guide }

기존 VM의 상태를 확인할 때는 데이터 소스를 사용합니다. 팀이 새 VM의 구성을 코드로 관리하려면 리소스를 선언하고 Terraform의 상태 파일과 실제 VM을 연결합니다. 두 실습을 서로 다른 폴더에서 진행하면 조회하던 업무 VM을 시험 자원으로 잘못 관리할 위험을 줄일 수 있습니다.

## 공급자와 인증서 준비

[공통 실습 파일과 환경변수](index.md)를 준비합니다. 검증한 버전은 Terraform CLI 1.12.2와 [ABLESTACK Provider 0.2.0](https://github.com/ablecloud-team/terraform-provider-ablestack/releases/tag/v0.2.0)입니다. 검증한 배포본에는 리소스 67종과 데이터 소스 33종이 있습니다.

- 공급자 주소는 `ablecloud-team/ablestack`입니다. 로컬 이름을 `cloudstack`으로 지정해야 `cloudstack_instance`와 같은 기존 형식의 이름이 이 공급자에 연결됩니다. 하위 모듈도 필요한 공급자를 선언합니다.
- `CLOUDSTACK_API_URL`, `CLOUDSTACK_API_KEY`, `CLOUDSTACK_SECRET_KEY`를 런타임에 전달합니다. 0.2.0은 인증서를 기본으로 검증합니다. 사내 CA를 사용하면 `CLOUDSTACK_CA_CERT_FILE`에 PEM 파일의 절대 경로를 지정합니다.
- 설치 시 공급자의 주소, 버전, 서명 키를 확인합니다. 팀 저장소에는 의존성 잠금 파일을 포함하고 비밀값, 상태 파일, 저장한 계획 파일은 제외합니다. 협업 환경의 상태는 접근 제어와 잠금이 적용된 암호화 저장소에서 관리합니다.

## 기존 VM과 영역 조회

`europa-api` 폴더에서 실행합니다. `MOLD_ZONE_ID`와 `MOLD_VM_ID`는 Mold에서 복사한 UUID를 사용합니다.

```bash
terraform version
export TF_VAR_zone_id="$MOLD_ZONE_ID"
export TF_VAR_vm_id="$MOLD_VM_ID"
terraform -chdir=terraform/read init
terraform -chdir=terraform/read validate
terraform -chdir=terraform/read plan
```

`init`은 공급자를 설치하고 `validate`는 구성 형식을 검사합니다. 실제 인증과 읽기 권한은 `plan`에서 확인합니다. 출력의 `inspection`에서 영역 이름, VM ID와 실행 상태를 대조하세요.

두 데이터 소스에는 `filter` 블록이 필요합니다. 필터의 값은 정규식이므로 시작과 끝을 고정해 UUID 전체를 비교합니다. 선택한 영역과 VM의 영역이 다르면 출력 조건 검사에서 중단됩니다.

<!-- sample: terraform/read/main.tf -->

## 배포 입력값 확인 { #inputs }

시험 VM을 배포하려면 일반 사용자용 템플릿이 준비되어 있고 서비스 오퍼링, 호스트, 스토리지와 네트워크가 같은 영역에서 호환되어야 합니다. 새 설치에 시스템 VM 템플릿만 있다면 [템플릿 준비](../video-guide/images.md)와 [오퍼링 등록](../video-guide/offerings.md)을 먼저 진행합니다.

```bash
python3 mold.py listTemplates templatefilter=executable "zoneid=$MOLD_ZONE_ID"
python3 mold.py listServiceOfferings "zoneid=$MOLD_ZONE_ID"
python3 mold.py listNetworks "zoneid=$MOLD_ZONE_ID"
```

템플릿의 `isready`와 하이퍼바이저, 오퍼링의 CPU·메모리와 배치 태그, 네트워크의 연결 방식을 확인합니다. 이름 대신 목록에 표시된 `id`를 하나씩 입력합니다.

```bash
read -r -p '템플릿 UUID > ' MOLD_TEMPLATE_ID
read -r -p '서비스 오퍼링 UUID > ' MOLD_OFFERING_ID
read -r -p '네트워크 UUID > ' MOLD_NETWORK_ID
export MOLD_TEMPLATE_ID MOLD_OFFERING_ID MOLD_NETWORK_ID
```

## 전용 시험 VM 만들기 { #lab }

!!! warning "배포 전 확인"
    배포와 삭제 권한이 있는 시험 계정, 비어 있는 `terraform/lab` 작업 상태, 다른 VM과 겹치지 않는 이름이 필요합니다. 아래 구성은 새 VM 한 대를 시작합니다. 기존 자원의 이름이나 다른 팀의 상태 파일을 사용하지 마세요.

시험 환경에서는 KVM용 QCOW2 템플릿, vCPU 1개, 메모리 1 GiB, 해당 호스트와 RBD 풀에 맞는 태그, L2 네트워크를 사용했습니다. 이 값은 실습 사례입니다. 설치 환경의 정책과 게스트 OS 요구 사항에 맞는 자원을 선택합니다.

<!-- sample: terraform/lab/main.tf -->

작업할 셸에서 계획 파일의 접근 권한을 제한하고 변경 계획을 만듭니다. `docs-` 뒤에는 영문 소문자와 숫자, 하이픈을 조합한 고유 이름을 입력합니다.

```bash
umask 077
export TF_VAR_zone_id="$MOLD_ZONE_ID"
export TF_VAR_template_id="$MOLD_TEMPLATE_ID"
export TF_VAR_offering_id="$MOLD_OFFERING_ID"
export TF_VAR_network_id="$MOLD_NETWORK_ID"
read -r -p '시험 VM 이름 > ' TF_VAR_lab_name
export TF_VAR_lab_name
python3 mold.py listVirtualMachines "name=$TF_VAR_lab_name"
terraform -chdir=terraform/lab init
terraform -chdir=terraform/lab validate
terraform -chdir=terraform/lab plan -out=lab.plan
```

기존 VM 조회 결과가 비어 있고 계획에 `1 to add, 0 to change, 0 to destroy`가 표시될 때만 아래 명령으로 저장한 계획을 적용합니다. 저장한 계획은 추가 승인 질문 없이 실행됩니다.

```bash
terraform -chdir=terraform/lab apply lab.plan
terraform -chdir=terraform/lab output -raw vm_id
terraform -chdir=terraform/lab plan -detailed-exitcode
```

출력한 `vm_id`로 [VM, 볼륨, NIC](operations.md#guest)를 확인합니다. 마지막 명령의 종료 코드가 0이면 추가 변경이 없습니다. 2이면 변경 내용을 검토하고 1이면 오류를 확인합니다. 생성 요청이 실패했다면 [부분 생성 점검](automation.md#partial)을 마칠 때까지 다시 적용하지 않습니다.

## 시험 자원 회수

VM의 소유자, 백업과 연결된 볼륨을 확인합니다. 필요한 데이터를 보존한 뒤 삭제 계획을 만듭니다.

```bash
terraform -chdir=terraform/lab plan -destroy -out=remove.plan
```

계획의 UUID가 방금 만든 VM과 일치하고 `0 to add, 0 to change, 1 to destroy`일 때만 실행합니다. 다른 자원이 보이면 중단하고 작업 폴더와 상태 파일을 확인합니다.

```bash
terraform -chdir=terraform/lab apply remove.plan
```

예제는 `expunge = false`를 사용합니다. Terraform에서 제거된 뒤에도 Mold의 보존 정책에 따라 `Destroyed` 상태가 남을 수 있습니다. 영구 삭제가 필요한 경우 관리자가 해당 시험 자원임을 다시 확인한 뒤 처리합니다.

## 기존 운영 환경에 도입하기

기존 자원을 Terraform에 편입하려면 [가져오기 절차](https://github.com/ablecloud-team/terraform-provider-ablestack/blob/v0.2.0/docs/guides/import-existing-resources.md)를 따릅니다. 다른 공급자가 이미 관리한다면 상태를 백업하고 [공급자 전환 절차](https://github.com/ablecloud-team/terraform-provider-ablestack/blob/v0.2.0/docs/guides/migration-from-cloudstack.md)를 검토합니다. 이전 후 첫 계획에서 예상하지 않은 교체나 삭제가 보이면 적용하지 않습니다. 외부 통신이 제한된 환경에서는 [폐쇄망 설치 안내](https://github.com/ablecloud-team/terraform-provider-ablestack/blob/v0.2.0/docs/guides/air-gapped-installation.md)를 참고하세요.
