# Mold · 인스턴스 가져오기와 이관 { .gui-guide }

VMware와 Nutanix에서 사내 업무 VM을 이전할 때는 원본이 아직 서비스를 제공하는 단계와 최종 전환 단계를 구분합니다.

**화면 경로**　Mold → 도구 → 인스턴스-볼륨 가져오기

## 대상과 작업 범위 확인

원본에서 사용할 접근 권한, 대상 Zone과 클러스터, 임시 공간과 전환 시간을 정합니다. 원본마다 디스크 순서와 NIC 연결, 업무가 복구되는 기준을 기록합니다.

![Mold → 도구 → 인스턴스-볼륨 가져오기 화면](../../assets/images/gui-europa/m71.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## VMware 인스턴스 가져오기

인스턴스-볼륨 가져오기에서 VMware 버튼 또는 Nutanix 아이콘을 선택합니다. 원본 연결과 가상머신 선택을 마친 뒤 기본 정보, 컴퓨트·스토리지, 네트워크를 검토합니다.

![VMware 인스턴스 가져오기 입력 화면](../../assets/images/gui-europa/m71f.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 이전할 원본 선택

| 도구 | 선택할 때 확인하는 조건 |
| --- | --- |
| VMware 인스턴스 가져오기 | 연결 대상, 원본 VM, 디스크 순서와 증분 추적 조건 |
| Nutanix 인스턴스 가져오기 | Prism 환경, 클러스터, 원본 VM과 복구 지점 |
| KVM 인스턴스 가져오기 | 원본 호스트와 기존 디스크, 관리 대상 등록 여부 |
| 저장소에서 이미지 가져오기 | 원본 파일 형식과 연결할 이미지 종류 |
| 데이터 볼륨 가져오기 | 개별 디스크와 목적지 풀 |
| 인스턴스 관리 해제·지정 | 실제 VM 전원 상태와 Mold 관리 관계 |
| 원본 측 Credential 관리 | 원본에 접속하는 전용 계정의 범위와 만료 시각 |

다음은 원본 연결 단계입니다. 각 화면의 입력 항목은 원본 유형에 따라 달라집니다. 실제 업무의 전환은 운영 승인과 원복 계획을 갖춘 경우에만 수행합니다.

![원본과 작업 이력을 찾기 위한 검색 범위](../../assets/images/gui-europa/m71search.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### Nutanix의 변경분 이관

도구 모음의 Nutanix 인스턴스 가져오기 아이콘에서 시작합니다. 원본 연결과 복구 지점, 각 디스크의 복사 결과를 확인합니다. 최종 동기화에 필요한 시간은 최초 복사 이후의 변경량에 따라 달라집니다.

![Nutanix의 변경분 이관](../../assets/images/gui-europa/m71fn.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 등록되지 않은 KVM 인스턴스

KVM 인스턴스 가져오기에서는 기존 VM이 있는 호스트와 대상 Zone을 일치시킵니다. 관리 해제·지정은 원본 VM의 관리 범위를 바꾸는 작업이므로 이전과 구분합니다.

![등록되지 않은 KVM 인스턴스](../../assets/images/gui-europa/m71fk.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

이관 목록에서 원본과 작업 상태, 결과를 추적합니다. 증분 이관은 초기 복사 뒤 변경분을 동기화하고 최종 전환 전에 원본 쓰기를 중지합니다. 대상 업무 검증 전 원본을 삭제하지 않습니다.

## 동영상으로 따라 하기

- [미관리 인스턴스와 볼륨 등록](../../video-guide/storage.md?v=st-04)

## 이어서 보기

[데이터 볼륨 가져오기](mold-admin-guide-tools-import-data-volumes.md) · [가상머신 생성 6단계](../../gui-guide/europa-create.md) · [이벤트](mold-admin-guide-events.md)
