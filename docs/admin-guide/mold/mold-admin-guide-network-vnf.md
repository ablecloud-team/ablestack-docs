# Mold · VNF 기기 { .gui-guide }

Link의 VNF 기기는 방화벽이나 라우팅 같은 기능을 가상 어플라이언스로 배치할 때 사용합니다.

**화면 경로**　Mold → 네트워크 → VNF 기기

## 대상과 작업 범위 확인

대상 제품에 맞는 VNF 템플릿과 관리·내부·외부 인터페이스의 연결 순서, 장애 시 우회 경로를 확인합니다.

![Mold → 네트워크 → VNF 기기 화면](../../assets/images/gui-europa/m17.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## VNF 어플라이언스 추가

VNF 어플라이언스 추가에서 배치 위치, 이미지와 컴퓨트, 스토리지 및 네트워크를 차례로 지정합니다. 관리 NIC와 트래픽 처리용 NIC가 서로 바뀌지 않았는지 검토합니다.

![VNF 어플라이언스 추가 입력 화면](../../assets/images/gui-europa/m17f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

기기 상태와 각 NIC 연결을 확인하고 관리 화면에 접속합니다. 시험 트래픽으로 경로와 정책이 올바른지 확인한 뒤 업무 경로를 전환합니다.

## 동영상으로 따라 하기

- [VNF 템플릿 등록과 네트워크 기능 검증](../../video-guide/network.md?v=nw-07)

## 이어서 보기

[템플릿](mold-admin-guide-image-template.md) · [가상머신용 네트워크](mold-admin-guide-network-guest-networks.md)
