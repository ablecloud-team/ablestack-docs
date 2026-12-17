# Glue · 이미지 { .gui-guide }

블록 장치 이미지는 풀 안에서 디스크 단위로 데이터를 제공합니다. Mold가 관리하는 VM 디스크는 해당 VM과 볼륨의 관계를 먼저 확인합니다.

**화면 경로**　Glue → 블록 장치 → 이미지

## 클러스터와 대상 확인

대상 풀과 이미지 이름으로 조회하고 크기와 사용량, 연결된 스냅샷을 확인합니다. 호출하는 서비스에서 만든 이미지이면 해당 서비스의 변경 절차를 따릅니다.

![Glue → 블록 장치 → 이미지 화면](../../assets/images/gui-europa/g09.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 생성

독립적인 이미지를 준비하는 경우 생성에서 이름과 풀, 크기를 정합니다. 미러링이나 이미지 기능은 연결할 클라이언트와 호환되는 범위에서 선택합니다.

![생성 입력 화면](../../assets/images/gui-europa/g09f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

이미지가 예상한 풀에 나타나고 허용된 클라이언트가 인식하는지 확인합니다. 연결된 이미지를 직접 삭제하거나 휴지통으로 옮기지 않습니다.

## 이어서 보기

[스토리지 풀](glue-admin-guide-pools.md) · [미러링](glue-admin-guide-block-mirroring.md)
