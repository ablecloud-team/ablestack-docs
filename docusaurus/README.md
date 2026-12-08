# ABLESTACK 4.0 Diplo 문서 미리보기

운영 Diplo의 홈, 아키텍처, 시작하기, 관리 가이드, 레퍼런스 가이드, 릴리즈노트, 지식베이스를 포함한 Docusaurus 미리보기입니다. 운영 검색에만 등록되어 있던 문서도 기존 경로와 검색으로 열립니다. `docs/`에서 MDX 본문을 편집하고 `catalog.json`에서 기존 경로, 제목 앵커, 메뉴 순서를 확인할 수 있습니다. 새 문서를 추가할 때는 MDX 경로와 같은 항목을 `catalog.json`의 페이지 목록과 해당 섹션에 등록합니다. 기존 제목을 고칠 때는 공개 앵커를 유지합니다. 기존 이미지와 자료는 저장소 루트의 `docs/assets/`와 `docs/downloads/`에서 빌드 때 가져옵니다.

## 미리보기와 PDF

Node.js 22 이상을 사용합니다. 첫 실행에서 Chromium을 설치합니다.

```sh
npm ci
npx playwright install chromium
npm run build
npm run serve -- --port 4317
```

[Diplo 전체 미리보기](http://127.0.0.1:4317/latest/)를 엽니다. 검색 인덱스는 정적 빌드에서 생성됩니다. 내용과 테마만 편집할 때는 `npm start`를 사용할 수 있습니다.

서버를 실행한 상태에서 다른 터미널에서 실행합니다.

```sh
npm run pdf
npm run verify:site
```

PDF는 각 문서의 `/latest/…/index.pdf`와 `/4.0%20Diplo/…/index.pdf`, 그리고 `output/pdf/` 아래에 생성됩니다. `npm run pdf -- --quick`으로 Mold 퀵 가이드만, `npm run pdf -- --route /architecture/network-architecture/`로 특정 문서만 뽑을 수 있습니다. `DOCS_PDF_WORKERS`로 동시 변환 수를 조정할 수 있습니다. 검증 스크립트는 기존 주소와 앵커, 본문의 내부 링크, PDF 응답, 원본 이미지, 대표 한글 검색어와 모바일 레이아웃을 확인합니다. PDF 생성 전에는 `npm run verify:site -- --html-only`로 HTML을 점검할 수 있습니다. `npm run verify:admin`으로 기존 관리 가이드만 별도로 점검할 수 있습니다. 시스템 Chrome을 쓰려면 명령에 `BROWSER_CHANNEL=chrome`을 지정합니다.

## 실습 화면 다시 캡처하기

Cube, Mold, Wall 인스턴스에서 조회 화면을 캡처합니다. 원하는 제품의 `CUBE_URL`·`CUBE_USER`·`CUBE_PASSWORD`, `MOLD_URL`·`MOLD_USER`·`MOLD_PASSWORD`, 또는 `WALL_URL`·`WALL_USER`·`WALL_PASSWORD`를 셸이나 비밀 저장소에서 주입합니다. 자체 서명 인증서를 사용하는 실습 환경은 필요할 때 `DOCS_CAPTURE_LAB_TLS=1`을 지정합니다.

```sh
npm run capture:admin
```

이미지와 대응 목록은 `output/admin-captures/`에 생성됩니다. 캡처 목록에서 메뉴가 문서와 맞는지, 계정·장비·데이터 식별자가 보이지 않는지 확인합니다. 검토된 파일만 `static/img/admin-captures/`에 반영하고 해당 항목을 `src/captures.json`에 갱신합니다. 일부 제품만 다시 찍었을 때는 기존 항목과 합쳐 관리합니다. 캡처가 연결되지 않은 문서는 기존 절차 이미지를 표시합니다.

Mold 퀵 가이드의 양식은 `MOLD_URL`, `MOLD_USER`, `MOLD_PASSWORD`를 사용해 `npm run capture`로 재촬영합니다. `MOLD_CAPTURE_REDACT`에는 가릴 환경 이름을 쉼표로 구분해 지정할 수 있습니다. `output/captures/`에서 검토한 이미지를 기존 이름으로 `static/img/mold/`에 반영합니다.

## 전환 전 공개 Diplo 보관본과 대조하기

`scripts/collect-diplo.py`와 `scripts/import-diplo.py`는 Python의 `lxml`을 사용합니다. 전환 전에 공개 사이트를 보관하고, 보관본에서 비교용 MDX를 별도 디렉터리에 생성할 때 사용합니다. 운영 전환 후에는 보관해 둔 HTML을 입력으로 사용합니다. 기존 MDX에 한 편집 내용을 보존하려면 새로 생성한 파일과 비교해서 필요한 부분만 반영합니다.

```sh
python3 scripts/collect-diplo.py output/public-diplo
mkdir -p output/import-review
python3 scripts/import-diplo.py output/public-diplo --destination output/import-review
```
