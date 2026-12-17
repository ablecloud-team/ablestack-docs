# Mold · GPU 카드 유형 { .gui-guide }

GPU를 사용하는 분석 업무를 배치할 때는 물리 장치 식별 정보와 VM에 제공할 규격을 구분합니다.

**화면 경로**　Mold → 구성 → GPU 카드 유형

## 대상과 작업 범위 확인

인프라스트럭쳐의 호스트 상세에서 장치와 GPU 탭을 확인합니다. 벤더, 장치 ID와 장치별 비디오 메모리를 준비합니다.

![Mold → 구성 → GPU 카드 유형 화면](../../assets/images/gui-europa/m67.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## GPU 카드 추가

GPU 카드 추가에서 장치 이름과 ID, 벤더 이름과 ID, 비디오 RAM을 입력합니다. 장치가 없는 환경에서 유형만 등록해도 할당 가능한 GPU가 생기지는 않습니다.

![GPU 카드 추가 입력 화면](../../assets/images/gui-europa/m67f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

vGPU 프로필과 컴퓨트 오퍼링의 연결을 확인합니다. 이동하려면 원본과 대상의 장치·프로필 및 드라이버 호환성을 검토하고 이동 후 사용량과 게스트 인식을 확인합니다.

## 이어서 보기

[호스트](mold-admin-guide-infrastructure-hosts.md) · [컴퓨트 오퍼링](mold-admin-guide-offerings-compute-offerings.md) · [쿠버네티스](mold-admin-guide-compute-kubernetes.md)
