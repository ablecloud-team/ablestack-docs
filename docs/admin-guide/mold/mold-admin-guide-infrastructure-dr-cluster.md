# Mold · DR 사이트 { .gui-guide }

주 센터의 업무를 복구 센터에서 실행하려면 사이트 연결, VM과 디스크의 복제 상태, 네트워크 매핑을 함께 확인해야 합니다.

**화면 경로**　Mold → 재해복구 → DR 사이트

!!! warning "작업 전 확인"
    원본과 복구 VM이 동일한 데이터에 동시에 쓰지 않도록 원본 격리와 복귀 절차를 먼저 확인합니다.

!!! note "DR 서비스 필요"
    cloud.dr.service.enabled와 사이트 접근 권한을 확인합니다. 복구 대상 센터와 통신할 수 있어야 복구 계획의 실행 결과를 검증할 수 있습니다.

## 대상과 작업 범위 확인

두 센터의 시간, 관리 연결, 저장소 접근과 대상 용량을 확인합니다. 하이퍼바이저가 다른 경우 디스크 형식, 부팅 모드와 드라이버 호환성을 먼저 검증합니다.

![DR 사이트 목록](../../assets/images/gui-europa/plus-62.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## DR 사이트 추가

대상 사이트와 보호할 VM을 복구 계획에 연결합니다. 초기 동기화 뒤 변경분 반영과 복구 지점을 확인합니다. 복구 연습은 원본과 격리된 네트워크에서 진행합니다.

![DR 사이트 추가 입력 화면](../../assets/images/gui-europa/extra-62.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 원격 사이트 등록 전 확인

Mold 유형의 사이트를 선택하면 관리 API 주소와 키 쌍, TLS 인증서 검증 항목이 나타납니다. 양쪽 센터에서 서로 구분되는 이름을 사용합니다. 원격 접속에 필요한 인증서는 관리 조직에서 신뢰한 발급자를 기준으로 확인합니다. 접근 키는 원격 사이트 작업에 필요한 범위로 제한합니다.

![DR 사이트·계획 서비스 활성화와 적용 시점](../../assets/images/gui-europa/cfg-dr.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

원본 사이트와 대상 사이트가 등록되면 [DR 계획](../../gui-guide/europa-dr-plan.md)에서 복구 순서를 구성합니다. 다른 하이퍼바이저를 연결하는 절차는 지원하는 원본과 디스크 변환 조건을 확인한 뒤 [교차 하이퍼바이저 DR 영상](../../video-guide/protection.md?v=dr-05)에서 확인합니다.

## 결과 확인

실제 전환 전에 원본의 쓰기 차단과 복구 기준 시각을 확인합니다. 대상에서 부팅과 서비스 검증을 마친 뒤 역방향 동기화와 원복 순서를 결정합니다.

## 동영상으로 따라 하기

- [DR 사이트 등록과 복구 계획 생성](../../video-guide/protection.md?v=dr-01)

## 이어서 보기

[DR 계획](../../gui-guide/europa-dr-plan.md) · [FT 장애보호](europa-fault-tolerance.md) · [백업](mold-admin-guide-storage-backup.md)
