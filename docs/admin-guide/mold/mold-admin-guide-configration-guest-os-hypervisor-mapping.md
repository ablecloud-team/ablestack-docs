# Mold · 게스트 OS 매핑 { .gui-guide }

Mold의 OS 유형을 대상 하이퍼바이저가 사용하는 게스트 유형과 연결합니다. 버전이 바뀌면 동일한 이미지도 연결 방식이 달라질 수 있습니다.

**화면 경로**　Mold → 구성 → 게스트 OS 매핑

## 대상과 작업 범위 확인

템플릿의 게스트 OS 유형과 배치할 하이퍼바이저 버전을 확인합니다. 기존 매핑이 있다면 어떤 템플릿에서 사용하는지 먼저 파악합니다.

![Mold → 구성 → 게스트 OS 매핑 화면](../../assets/images/gui-europa/m66.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 게스트 OS 하이퍼바이저 매핑 추가

게스트 OS 하이퍼바이저 매핑 추가에서 OS 유형, 하이퍼바이저, 버전과 대응하는 이름을 입력합니다.

![게스트 OS 하이퍼바이저 매핑 추가 입력 화면](../../assets/images/gui-europa/m66f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

대상 버전에서 시험 VM의 부팅, NIC와 디스크 인식을 확인합니다. 문제가 발생하면 기존 매핑과 이미지 드라이버를 대조합니다.

## 이어서 보기

[게스트 OS](mold-admin-guide-configration-guest-os.md) · [템플릿](mold-admin-guide-image-template.md)
