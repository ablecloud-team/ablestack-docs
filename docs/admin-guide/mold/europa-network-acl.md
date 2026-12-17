# Mold · 네트워크 ACL { .gui-guide }

VPC 계층 사이에서 허용할 통신을 네트워크 ACL로 관리합니다. 규칙이 여러 개이면 적용 순서도 함께 관리합니다.

**화면 경로**　Mold → 네트워크 → 네트워크 ACL

## 대상과 작업 범위 확인

적용할 계층과 방향, 원본·대상 대역과 포트를 표로 정리하고 현재 관리 경로를 보존합니다.

![Mold → 네트워크 → 네트워크 ACL 화면](../../assets/images/gui-europa/m22.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 권한 관리(ACL) 추가

권한 관리(ACL) 추가에서 이름, 설명과 VPC를 지정합니다. 규칙의 방향과 순서를 검토한 뒤 필요한 계층에 연결합니다.

![권한 관리(ACL) 추가 입력 화면](../../assets/images/gui-europa/m22f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

허용할 요청과 차단할 요청을 각각 시험합니다. 문제가 있으면 해당 계층의 기존 ACL로 되돌리고 상위 규칙과 일치 여부를 점검합니다.

## 이어서 보기

[VPC](mold-admin-guide-network-vpc.md) · [보안 그룹](mold-admin-guide-network-security-group.md)
