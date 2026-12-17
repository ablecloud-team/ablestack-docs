# Mold · API 문서 { .gui-guide }

관리 화면에서 수행하는 작업을 사내 포털과 연결하려면 현재 계정으로 사용할 수 있는 API를 확인합니다.

**화면 경로**　Mold → API 문서

## 대상과 작업 범위 확인

API 문서를 열고 해당 자원 이름과 조회 명령을 찾습니다. 다른 사용자의 역할에서 본 명령이 현재 계정에서는 보이지 않을 수 있습니다.

![Mold → API 문서 화면](../../assets/images/gui-europa/m74.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

명령 설명에서 필수 인자와 반환 필드를 확인합니다. VM을 조회하는 명령의 id와 VM에 연결된 볼륨을 조회할 때의 virtualmachineid처럼 같은 대상도 인자 이름이 달라집니다.

## 화면과 API 결과 연결

가상머신 상세에서 ID를 복사한 뒤 [API 레퍼런스](../../api-guide/reference.md)에서 `listVirtualMachines`를 찾습니다. 권한에 따라 표시되는 요청 인자와 응답이 달라지는 이유는 [Mold API](../../api-guide/mold.md)에 정리했습니다.

## 결과 확인

API 가이드의 조회 예제로 같은 UUID를 확인합니다. 키와 서명을 화면에 노출하지 않고 변경 작업은 권한과 실행 이력을 별도로 관리합니다.
