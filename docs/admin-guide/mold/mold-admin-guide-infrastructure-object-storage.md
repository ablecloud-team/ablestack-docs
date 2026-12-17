# Mold · 오브젝트 스토리지 { .gui-guide }

Silo의 버킷을 제공하려면 사용할 오브젝트 저장소를 관리 인프라에 연결해야 합니다. 저장소를 등록하는 관리자와 버킷을 소유하는 계정을 구분합니다.

**화면 경로**　Mold → 인프라스트럭쳐 → 오브젝트 스토리지

## 대상과 작업 범위 확인

게이트웨이의 서비스 상태, 접속 주소와 인증서, 사용할 제공자와 계정 권한을 확인합니다. 인증 정보는 관리자가 별도로 전달합니다.

![Mold → 인프라스트럭쳐 → 오브젝트 스토리지 화면](../../assets/images/gui-europa/m46.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 오브젝트 스토리지 추가

오브젝트 스토리지 추가에서 제공자에 맞는 정보를 입력합니다. 여러 서비스가 있다면 이름에 제공 범위를 반영해 잘못된 계정 연결을 방지합니다.

![오브젝트 스토리지 추가 입력 화면](../../assets/images/gui-europa/m46f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

연결 상태가 정상인지 확인하고 허용한 계정의 버킷 생성 화면에서 해당 저장소를 찾습니다. 저장소 제거 전에는 버킷과 데이터 보존 상태를 점검합니다.

## 이어서 보기

[개요](../glue/glue-admin-guide-og-overview.md) · [버킷](mold-admin-guide-storage-bucket.md)
