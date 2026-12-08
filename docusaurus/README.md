# ABLESTACK 4.0 Diplo · Mold 퀵 가이드 미리보기

Mold 퀵 가이드 한 페이지를 옮긴 Docusaurus 미리보기입니다. 기존 MkDocs와 운영 배포는 상위 디렉터리에서 관리합니다. 가이드 본문과 캡처 설명은 `docs/quick-guide-mold.mdx`에서 편집합니다.

## 로컬에서 보기

Node.js 22 이상을 사용합니다.

```sh
npm ci
npx playwright install chromium
npm run build
npm run serve -- --port 4317
```

[로컬 미리보기](http://127.0.0.1:4317/latest/admin-guide/mold/quick-guide-mold/)에서 편집 결과와 Pagefind 한글 검색을 확인합니다. `npm start`는 내용과 테마를 수정할 때 사용합니다. 검색 인덱스는 `npm run build`에서 생성됩니다.

서버를 실행한 상태에서 다른 터미널에서 다음 명령을 실행합니다.

```sh
npm run pdf
npm run verify
```

PDF는 `output/pdf/ablestack-diplo-mold-quick-guide.pdf`와 기존 두 `index.pdf` 경로에 생성됩니다. 빌드한 미리보기에는 `/latest/admin-guide/mold/quick-guide-mold/`가 있고, `/4.0%20Diplo/admin-guide/mold/quick-guide-mold/`에서 이동할 때 검색 매개변수와 제목 앵커가 유지됩니다. `npm run verify`는 두 주소, 기존 앵커, 한글 검색, 이미지와 캡션, 모바일 레이아웃, PDF 응답을 확인합니다. 시스템 Chrome을 사용하려면 해당 명령에 `BROWSER_CHANNEL=chrome`을 지정합니다.

## 실습 환경에서 캡처 갱신

Mold 접속 주소와 계정 정보는 셸 환경변수 `MOLD_URL`, `MOLD_USER`, `MOLD_PASSWORD`로 주입한 후 `npm run capture`를 실행합니다. 반복 작업에서는 CI의 비밀 변수나 승인된 비밀 저장소를 사용합니다. `MOLD_CAPTURE_REDACT`에는 캡처에서 가릴 실습 환경 이름을 쉼표로 구분해 지정할 수 있습니다.

스크립트는 Mold에 로그인하고 조회 화면과 저장 전 폼을 `output/captures/`에 기록합니다. 오퍼링의 볼륨 배포 탭에 Diplo 호환 옵션이 표시되면 해당 옵션을 선택한 상태로 캡처합니다. 담당자가 가림 처리와 실제 UI 버전을 검토한 이미지만 같은 이름으로 `static/img/mold/`에 복사하면 화면과 PDF가 함께 갱신됩니다.
