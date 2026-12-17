# Mold · Public IP 주소 { .gui-guide }

경계 라우터에서 외부 통신에 사용하는 주소와 내부 VM의 실제 연결 관계를 확인합니다. 주소를 확보해도 서비스 포트가 자동으로 열리지는 않습니다.

**화면 경로**　Mold → 네트워크 → Public IP 주소

## 대상과 작업 범위 확인

대상 네트워크나 VPC를 정하고 주소 소유자와 사용 중인 규칙을 확인합니다. 사내 경계망에서 할당한 대역인지 네트워크 담당자와 대조합니다.

![Mold → 네트워크 → Public IP 주소 화면](../../assets/images/gui-europa/m18.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 화면에서 확인하는 순서

주소 상세에서 원본 NAT, 정적 NAT, 포트 전달 또는 부하 분산에 사용되는지 확인합니다. 허용할 원본 범위와 대상 서비스 포트를 정해 필요한 규칙만 적용합니다.

## 결과 확인

허용 구간에서 서비스가 응답하고 다른 구간에서는 접근이 제한되는지 확인합니다. 회수 전에는 연결된 규칙과 DNS 참조를 정리합니다.

## 동영상으로 따라 하기

- [공인 IP와 방화벽·로드밸런싱](../../video-guide/network.md?v=nw-02)

## 이어서 보기

[VPC](mold-admin-guide-network-vpc.md) · [사이트 간 VPN 연결](europa-vpn-link.md)
