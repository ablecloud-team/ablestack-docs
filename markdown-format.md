
# ABLESTACK 문서 작성 가이드

## 이해하기 쉬운 설명의 순서

독자가 업무 상황을 이해하고 다음 행동을 결정할 수 있도록 한 절에서 한 가지 질문에 답합니다. 문단의 길이나 문장 수를 일률적으로 맞출 필요는 없습니다.

1. **상황과 목적을 밝힙니다.** 어떤 업무를 처리하는 사람이 무엇을 결정해야 하는지 설명합니다.
2. **이유와 조건을 연결합니다.** 업무의 성격, 기존 장비, 권한이나 제약이 선택에 어떤 영향을 주는지 설명합니다.
3. **사례나 절차로 보여 줍니다.** 같은 상황에서 조건에 따라 선택이 어떻게 달라지는지 구체적인 주체와 동작으로 설명합니다.
4. **결과를 제시합니다.** 선택에 따른 효과나 작업의 성공 여부를 독자가 확인할 수 있도록 마무리합니다.

### 예시 문단

기업은 업무의 특성과 관리 목적에 따라 가상머신을 생성하고 관리하는 방식을 달리할 수 있습니다. 예를 들어 회계 시스템과 같이 안정적인 운영과 철저한 변경 관리가 필요한 업무는 전산팀이 직접 가상머신을 생성하고 관리합니다. 반면 다양한 시험 환경을 수시로 구성해야 하는 개발팀에는 가상머신 생성 권한을 부여하여 사전에 정의된 표준 이미지와 자원 할당 범위 내에서 필요한 환경을 직접 구성할 수 있도록 합니다. 이를 통해 기업은 하나의 데이터센터에서 업무 시스템의 안정성과 개발 환경의 유연성을 동시에 확보할 수 있습니다.

이 예시에서는 변경 관리의 필요성과 시험 환경을 자주 만드는 이유를 먼저 제시합니다. 권한을 위임할 수 있는 조건도 개발팀의 사례에 포함해, 마지막 문장에서 두 운영 방식을 병행하는 효과를 바로 설명할 수 있습니다.

### 문서 유형에 따른 적용

- **제품과 아키텍처** — 기업 전산팀의 운영 목적에서 시작해 구성요소의 역할과 연결 관계를 설명합니다. 필수 구성, 선택 기능, 외부 도구를 연동한 예시의 차이는 기능을 처음 소개할 때 밝힙니다.
- **설치와 관리** — 필요한 권한, 호환 조건, 작업 영향과 중단 기준을 먼저 알립니다. 절차를 수행한 후에는 어떤 화면이나 상태로 결과를 확인하는지 안내합니다.
- **문제 해결** — 관찰한 증상에서 출발해 원인을 구분할 근거를 제시하고, 원인별 조치와 복구 확인 방법을 연결합니다.
- **표와 구성도** — 비교 기준이나 경로의 시작점을 먼저 알려 줍니다. 표 아래에서는 항목을 반복하지 말고 실제 업무에서 어떤 선택을 할 수 있는지 설명합니다.

### 검토 기준

끝 문장이 앞 문장의 조건을 뒤늦게 제한한다면 해당 조건을 본문으로 옮깁니다. 안전과 데이터 보호에 필요한 경고는 생략하지 않고 영향이 발생하는 작업 앞에 둡니다. 같은 용어는 일관되게 쓰고, 독자가 모를 수 있는 약어는 처음 나올 때 풀어 씁니다.

한글 조사가 붙는 강조는 `**가상머신**을`처럼 별표 안쪽에 공백 없이 작성합니다. 최종 화면에서 강조 표시와 링크를 확인하고, 표와 그림은 밝은 테마와 어두운 테마 모두에서 읽을 수 있는지 점검합니다.

## 이미지

```markdown title="가온데 정렬"
![이미지 이름](이미지 상대경로){:class="imgCenter"}
```

```markdown title="이미지 테두리"
![이미지 이름](이미지 상대경로){:class="imgBorder"}
```

## 코드 불럭

!!! example "Code"

    === "기본 코드블럭"

        ``` markdown
            ``` shell
            10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
            ```
        ```

    === "코드블록 타이틀"

        ``` markdown
            ``` shell title="sudo vi /etc/exports"
            10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
            10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
            ```
        ```

    === "코드블록 라인번호"

        ``` markdown
            ``` shell linenums="1 3"
            10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
            10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
            10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
            ```
        ```

    === "코드블록 강조"

        ``` markdown
            ``` shell hl_lines="2"
            10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
            10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
            ```
        ```

!!! example "result"

    === "기본 코드블럭"

        ``` shell
        10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
        ```

    === "코드블록 타이틀"

        ``` shell title="sudo vi /etc/exports"
        10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
        10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
        ```

    === "코드블록 라인번호"

        ``` shell linenums="1"
        10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
        10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
        10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
        ```

    === "코드블록 강조"

        ``` shell hl_lines="2"
        10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
        10.1.1.11:/kubernetes	/home/cloud/nfs	nfs	defaults	0	0
        ```

## Admonitions
추가 정보를 제공하거나 특이사항을 전달하기 위해 사용합니다.

!!! example "Admonitions"

    === "일반 Admonitions"

        !!! info "info 제목"
            info 내용 입력 (필수적으로 추가 설명이 필요한 경우 또는 다른 문서를 참고해야 할 경우 사용합니다.)

        !!! note "note 제목"
            note 내용 입력 (부가적으로 추가 설명이 필요한 경우 사용합니다.)

        !!! warning "warning 제목"
            warning 내용 입력 (자원의 손실 또는 시스템 오류가 발생되어 잠재적인 서비스 중단 위험이 발생할 경우에 사용합니다.)

        !!! danger "danger 제목"
            danger 내용 입력 (자원의 손실 또는 시스템 오류가 발생되어 즉각적인 서비스 중단 위험이 발생할 경우에 사용합니다.)


    === "접을 수 있는 Admonitions"

        ??? info "info 제목"
        Info 내용 입력 (긴 코드에는 접을 수 있는 블록(Collapsible blocks)을 사용합니다.)
