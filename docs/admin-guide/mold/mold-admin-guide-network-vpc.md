# Mold · VPC { .gui-guide }

웹·업무·DB 계층을 서로 다른 네트워크로 분리하고 한 관리 경계 안에서 라우팅하려면 VPC를 사용합니다.

**화면 경로**　Mold → 네트워크 → VPC

## 대상과 작업 범위 확인

기존 사내망과 원격 VPN망을 포함해 중복되지 않는 주소 범위를 계획합니다. 필요한 라우팅과 보안 기능을 제공하는 VPC 오퍼링을 확인합니다.

![Mold → 네트워크 → VPC 화면](../../assets/images/gui-europa/m16.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## VPC 추가

VPC 추가에서 Zone, 소유자, 이름과 오퍼링을 선택하고 전체 CIDR을 입력합니다. 계층별 네트워크에는 전체 CIDR 안에서 겹치지 않는 범위를 배정합니다.

![VPC 추가 입력 화면](../../assets/images/gui-europa/m16f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

각 계층과 연결된 ACL을 확인합니다. 허용한 업무 포트와 차단해야 하는 접근을 각각 시험해 계층 간 경계를 검증합니다.

## 동영상으로 따라 하기

- [VPC 계층·ACL·라우팅 구성](../../video-guide/network.md?v=nw-03)

## 이어서 보기

[네트워크 ACL](europa-network-acl.md) · [VPC 오퍼링](mold-admin-guide-offerings-vpc-offerings.md)
