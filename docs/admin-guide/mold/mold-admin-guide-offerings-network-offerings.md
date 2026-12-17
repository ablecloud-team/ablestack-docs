# Mold · 네트워크 오퍼링 { .gui-guide }

부서별 네트워크를 만들 때 DHCP나 가상 라우터가 필요한지, 주소를 외부에서 부여할지에 따라 사용할 오퍼링을 나눕니다.

**화면 경로**　Mold → 서비스 오퍼링 → 네트워크 오퍼링

## 대상과 작업 범위 확인

게스트 유형, IP 프로토콜, 필요한 서비스와 제공자가 물리 네트워크에서 지원되는지 확인합니다. VLAN을 직접 지정하려면 사전에 할당받은 번호가 있어야 합니다.

![Mold → 서비스 오퍼링 → 네트워크 오퍼링 화면](../../assets/images/gui-europa/m58.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 네트워크 오퍼링 추가

네트워크 오퍼링 추가에서 유형과 VLAN 지정 여부를 결정하고 서비스·제공자를 선택합니다. 등록한 오퍼링의 상태를 확인한 후 필요한 범위에서만 활성화합니다.

![네트워크 오퍼링 추가 입력 화면](../../assets/images/gui-europa/m58f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

상세 화면의 **상세**, **서비스 및 제공자**, **사용 네트워크**, **이벤트**, **코멘트** 탭에서 대상별 정보를 구분합니다.

![네트워크 오퍼링 상세 탭](../../assets/images/gui-europa/m58d.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

사용 네트워크와 서비스 및 제공자 탭에서 실제 적용 대상을 확인합니다. 이미 업무에 연결된 오퍼링을 변경하기 전에 기존 사용자가 받을 영향을 확인합니다.

## 동영상으로 따라 하기

- [네트워크 오퍼링과 게스트 네트워크](../../video-guide/offerings.md?v=of-04)

## 이어서 보기

[가상머신용 네트워크](mold-admin-guide-network-guest-networks.md) · [VPC](mold-admin-guide-network-vpc.md)
