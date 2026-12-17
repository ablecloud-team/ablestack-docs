# Mold · 템플릿 { .gui-guide }

표준 운영체제로 여러 VM을 배포하려면 먼저 동일한 부팅 이미지를 템플릿으로 등록합니다. 부팅할 Zone과 하이퍼바이저에서 사용할 수 있어야 합니다.

**화면 경로**　Mold → 이미지 → 템플릿

## 대상과 작업 범위 확인

배포처가 제공한 이미지 형식, 체크섬과 실제 게스트 OS를 확인합니다. URL 등록은 저장소가 해당 주소에 접근할 수 있어야 하며 로컬 업로드에는 파일을 읽을 수 있는 관리 PC가 필요합니다.

![Mold → 이미지 → 템플릿 화면](../../assets/images/gui-europa/m29.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## URL로 템플릿 등록

URL로 템플릿 등록 또는 로컬에서 템플릿 업로드를 선택합니다. 이름, Zone, 하이퍼바이저, 형식과 OS 유형을 지정하고 공유 범위를 해당 업무 계정으로 제한합니다.

![URL로 템플릿 등록 입력 화면](../../assets/images/gui-europa/m29f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

상세 화면의 **상세**, **Zone**, **설정**, **이벤트**, **코멘트** 탭에서 대상별 정보를 구분합니다.

![템플릿 상세 탭](../../assets/images/gui-europa/m29d.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

대상 Zone에서 준비가 완료되면 VM 추가의 이미지·컴퓨트 단계에서 같은 템플릿을 선택합니다. 다운로드 오류가 있으면 원본 주소와 인증서, 파일 형식과 체크섬부터 비교합니다.

## 동영상으로 따라 하기

- KVM 템플릿 생성과 준비 상태 확인　[GFS2](../../video-guide/images.md?v=im-02-gfs2) · [Glue](../../video-guide/images.md?v=im-02-glue)
- ISO 설치와 템플릿 VM 부팅 검증　[GFS2](../../video-guide/images.md?v=im-03-gfs2) · [Glue](../../video-guide/images.md?v=im-03-glue)

## 이어서 보기

[게스트 OS](mold-admin-guide-configration-guest-os.md) · [게스트 OS 매핑](mold-admin-guide-configration-guest-os-hypervisor-mapping.md) · [가상머신 생성 6단계](../../gui-guide/europa-create.md)
