# Mold · 사용자 데이터 라이브러리 { .gui-guide }

같은 초기 설정을 여러 VM에 적용할 때 사용자 데이터 라이브러리에서 배포용 데이터를 버전별로 관리합니다.

**화면 경로**　Mold → 컴퓨트 → 사용자 데이터 라이브러리

## 대상과 작업 범위 확인

사용할 템플릿의 초기화 방식과 데이터 전달 경로를 확인합니다. 시크릿이나 개인 키는 본문에 넣지 않습니다.

![Mold → 컴퓨트 → 사용자 데이터 라이브러리 화면](../../assets/images/gui-europa/m07.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 사용자 데이터 등록

사용자 데이터 등록에서 이름과 본문을 입력하고 원본의 인코딩 여부에 맞게 Base64 옵션을 지정합니다. 입력 매개변수가 있으면 배포 시 필요한 값을 정의합니다.

![사용자 데이터 등록 입력 화면](../../assets/images/gui-europa/m07f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

시험 VM에서 초기화가 실행됐는지 확인합니다. 기존 VM의 데이터를 교체해도 게스트가 자동으로 다시 실행하지 않을 수 있으므로 초기화 로그를 확인합니다.

## 동영상으로 따라 하기

- [사용자 데이터 라이브러리 등록과 VM 적용](../../video-guide/virtual-machines.md?v=vm-08)

## 이어서 보기

[가상머신 생성 6단계](../../gui-guide/europa-create.md) · [템플릿](mold-admin-guide-image-template.md)
