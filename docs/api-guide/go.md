# Go 연동 { .api-guide }

운영 도구가 Mold의 VM 상태를 주기적으로 확인할 때는 SDK가 제공하는 VM 조회 메서드를 사용합니다. 게스트 네트워크처럼 전용 메서드가 없는 명령은 입력과 결과 구조를 직접 지정합니다. 한 프로그램에서 두 방법으로 같은 VM을 조회해 봅니다.

## SDK 준비

Go 1.23 이상과 [공통 접속 환경](index.md)을 준비합니다. 동봉한 `go/go.mod`와 `go/go.sum`은 [ABLESTACK Mold Go SDK v2.19.2-mold.1](https://github.com/ablecloud-team/ablestack-mold-go/tree/v2.19.2-mold.1)을 기준으로 합니다. 모듈을 처음 내려받으려면 외부 저장소 또는 사내 Go 프록시에 접근할 수 있어야 합니다.

```bash
go version
go -C go mod download
go -C go mod verify
go -C go run .
```

`all modules verified`가 표시되면 모듈 검증이 끝난 것입니다. 실행 결과의 UUID, VM 이름, 실행 상태를 [Python 조회 결과](python.md)와 대조합니다. 키가 허용하지 않는 VM이거나 결과가 한 건이 아니면 프로그램이 오류로 종료됩니다.

## 게스트 네트워크 수집 상태 읽기

```bash
go -C go run . guest-network
```

`listVirtualMachines`는 `id`를 받지만 `getVirtualMachineGuestNetworkState`에는 `virtualmachineid`를 전달합니다. 이 버전의 `Custom` 필드는 인터페이스로 제공되므로 실제 구현이 `*cloudstack.CustomService`인지 확인한 다음 `CustomRequest`를 호출합니다. 반환 데이터의 `guestnetworkstate.status`를 출력합니다.

실제 검증 VM에서는 게스트 주소 수집 전이라 `NOT_COLLECTED`가 표시됐습니다. VM의 실행 여부와 게스트 내부의 관측 상태는 각각 확인해야 합니다. [게스트 IP 점검](operations.md#guest)에서 NIC 정보와 비교하는 방법을 설명합니다.

## 전체 코드

`NewClient`의 마지막 인자에 `true`를 지정해 TLS 인증서를 검증합니다. 사설 CA를 사용하면 Bash 설정에서 지정한 `SSL_CERT_FILE`을 읽습니다. SDK 오류에 요청 URL이 포함될 수 있으므로 이 예제는 오류 원문을 출력하지 않습니다.

<!-- sample: go/main.go -->

## 서비스에 포함할 때

반복 조회 시에는 클라이언트를 재사용합니다. 반복 주기보다 요청 처리가 길어질 경우 같은 대상의 호출이 쌓이지 않도록 이전 요청의 종료 여부를 확인합니다. 변경 작업은 [비동기 작업 처리](automation.md) 절차에 따라 작업 ID를 기록하고 상태 조회와 분리합니다.
