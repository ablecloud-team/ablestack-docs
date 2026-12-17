# Mold · VPC 오퍼링 { .gui-guide }

같은 형태의 다계층 네트워크를 여러 프로젝트에 제공할 때 VPC 오퍼링에서 공통 서비스를 정의합니다.

**화면 경로**　Mold → 서비스 오퍼링 → VPC 오퍼링

## 대상과 작업 범위 확인

라우팅, VPN, 부하 분산과 방화벽 요구 사항을 확인합니다. 계층별 네트워크 오퍼링과 VPC 제공자가 함께 동작할 수 있어야 합니다.

![Mold → 서비스 오퍼링 → VPC 오퍼링 화면](../../assets/images/gui-europa/m59.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## VPC 오퍼링 추가

VPC 오퍼링 추가에서 이름, 인터넷 프로토콜, 제공자, 네트워크 모드와 사용할 서비스를 지정합니다. 라우터에 필요한 컴퓨트 오퍼링도 확인합니다.

![VPC 오퍼링 추가 입력 화면](../../assets/images/gui-europa/m59f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

VPC 추가 화면에서 선택할 수 있는지 확인합니다. 시험용 계층을 연결한 후 라우팅과 접근 정책을 검증합니다.

## 동영상으로 따라 하기

- [VPC 오퍼링 생성과 적용](../../video-guide/offerings.md?v=of-05)

## 이어서 보기

[VPC](mold-admin-guide-network-vpc.md) · [네트워크 오퍼링](mold-admin-guide-offerings-network-offerings.md)
