# Mold · ISO { .gui-guide }

운영체제를 직접 설치하거나 설치 도구를 제공할 때는 ISO를 등록해 VM의 가상 광학 드라이브에 연결합니다.

**화면 경로**　Mold → 이미지 → ISO

## 대상과 작업 범위 확인

부팅용 이미지와 드라이버 전용 이미지를 구별합니다. CPU 아키텍처, 파일 출처와 체크섬을 확인한 뒤 대상 Zone을 선택합니다.

![Mold → 이미지 → ISO 화면](../../assets/images/gui-europa/m30.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## ISO 등록

ISO 등록 또는 로컬에서 ISO 업로드를 선택합니다. 부팅할 수 있는 이미지에만 부팅 가능을 지정하고 OS 유형을 맞춥니다. VM의 ISO 탭에서 준비된 이미지를 연결합니다.

![ISO 등록 입력 화면](../../assets/images/gui-europa/m30f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

상세 화면의 **상세**, **Zone**, **이벤트**, **코멘트** 탭에서 대상별 정보를 구분합니다.

![ISO 상세 탭](../../assets/images/gui-europa/m30d.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

게스트가 매체를 인식하는지 확인합니다. 설치가 끝나면 ISO를 분리하고 루트 디스크로 부팅되는지 확인합니다. 참조 중인 ISO를 삭제하지 않습니다.

## 동영상으로 따라 하기

- [설치 ISO 등록과 준비 상태 확인](../../video-guide/images.md?v=im-01)
- Rocky 설치 ISO URL 등록　[GFS2](../../video-guide/images.md?v=im-04-gfs2) · [Glue](../../video-guide/images.md?v=im-04-glue)
- Rocky 설치 ISO 로컬 업로드　[GFS2](../../video-guide/images.md?v=im-05-gfs2) · [Glue](../../video-guide/images.md?v=im-05-glue)
- Ubuntu 설치 ISO URL 등록　[GFS2](../../video-guide/images.md?v=im-06-gfs2) · [Glue](../../video-guide/images.md?v=im-06-glue)
- Ubuntu 설치 ISO 로컬 업로드　[GFS2](../../video-guide/images.md?v=im-07-gfs2) · [Glue](../../video-guide/images.md?v=im-07-glue)
- Windows 설치 ISO URL 등록　[GFS2](../../video-guide/images.md?v=im-08-gfs2) · [Glue](../../video-guide/images.md?v=im-08-glue)
- Windows 설치 ISO 로컬 업로드　[GFS2](../../video-guide/images.md?v=im-09-gfs2) · [Glue](../../video-guide/images.md?v=im-09-glue)
- Windows용 Tools ISO 등록　[GFS2](../../video-guide/images.md?v=im-10-gfs2) · [Glue](../../video-guide/images.md?v=im-10-glue)

## 이어서 보기

[템플릿](mold-admin-guide-image-template.md) · [쿠버네티스 ISO](mold-admin-guide-image-kubernetes-iso.md)
