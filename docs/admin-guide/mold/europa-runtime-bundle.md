# Mold · Storage Service 런타임 번들 { .gui-guide }

스토리지 서비스의 실행 구성요소를 갱신할 때는 배포 파일과 대상 환경이 호환되는지 먼저 확인합니다.

**화면 경로**　Mold → 도구 → Storage Service 런타임 번들

## 대상과 작업 범위 확인

제품이 제공하는 서명된 번들과 매니페스트, 서명 키 ID와 지원 버전을 준비합니다. 영향을 받는 서비스와 복구할 이전 버전을 기록합니다.

![Mold → 도구 → Storage Service 런타임 번들 화면](../../assets/images/gui-europa/m73.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 번들 등록

번들 등록에서 버전, 런타임 ABI, 설정 스키마와 배포 주소를 지정합니다. 검증 결과와 서비스 영향 범위를 확인하기 전에는 운영 대상에 적용하지 않습니다.

![번들 등록 입력 화면](../../assets/images/gui-europa/m73f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

등록과 실행 중인 버전의 변경을 구분합니다. 적용 이력과 대상 서비스의 실제 버전을 확인하고, 참조 중인 번들은 제거하지 않습니다.
