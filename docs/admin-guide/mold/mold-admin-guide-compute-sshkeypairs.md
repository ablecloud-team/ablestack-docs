# Mold · SSH 키 쌍 { .gui-guide }

Linux VM을 배포할 때 운영자별 공개 키를 등록하면 공용 비밀번호를 여러 사람이 공유하지 않고 접속할 수 있습니다.

**화면 경로**　Mold → 컴퓨트 → SSH 키 쌍

## 대상과 작업 범위 확인

대상 계정을 선택하고 템플릿이 초기 부팅 때 공개 키를 적용할 수 있는지 확인합니다. 기존 키를 쓸 때는 공개 키 부분만 준비합니다.

![Mold → 컴퓨트 → SSH 키 쌍 화면](../../assets/images/gui-europa/m06.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## SSH 키 쌍 생성

SSH 공개 키 등록에서 이름과 공개 키를 입력합니다. 새 키를 생성하는 경우에는 표시되는 개인 키를 승인된 보관소에 즉시 저장하고 다른 사람에게 공유하지 않습니다.

![SSH 키 쌍 생성 입력 화면](../../assets/images/gui-europa/m06f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 이미 발급한 공개 키가 있는 경우

공개 키만 복사해 등록합니다. 개인 키 파일은 관리자 PC의 보호된 위치에 남겨 두고 이름과 지문을 대조합니다.

![이미 발급한 공개 키가 있는 경우](../../assets/images/gui-europa/m06fp.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

VM 생성의 네트워크·접속 단계에서 키를 선택합니다. 재설정 전에 콘솔 등 대체 접속 경로를 확보하고 새 세션에서 로그인한 뒤 이전 접근 권한을 정리합니다.

## 동영상으로 따라 하기

- [사용자 인증 설정과 SSH 키 쌍](../../video-guide/access.md?v=ac-02)

## 이어서 보기

[가상머신 생성 6단계](../../gui-guide/europa-create.md) · [계정](mold-admin-guide-accounts.md)
