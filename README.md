# ABLESTACK 문서 운영

[docs.ablecloud.io](https://docs.ablecloud.io)의 4.0 Diplo 문서는 Docusaurus로 빌드합니다. 문서 본문은 `docusaurus/docs/`의 MDX에서 편집합니다. 메뉴, 기존 주소와 앵커는 `docusaurus/catalog.json`에서 관리합니다. 이전 문서에서 사용하는 이미지와 다운로드는 각각 `docs/assets/`, `docs/downloads/`에 있습니다. 화면을 새로 캡처하는 방법은 [문서 편집 가이드](docusaurus/README.md#실습-화면-다시-캡처하기)를 참고하세요.

## 로컬에서 빌드하고 확인하기

Node.js 24 LTS를 사용합니다. 첫 실행에서 Chromium을 설치합니다.

```sh
cd docusaurus
npm ci
npx playwright install chromium
npm run build
npm run serve -- --port 4317
```

브라우저에서 [문서 홈](http://127.0.0.1:4317/latest/)을 엽니다. 서버가 실행 중일 때 다른 터미널에서 PDF를 만들고 최종 결과를 검사합니다.

```sh
cd docusaurus
npm run pdf
npm run verify:site
```

운영 빌드와 동일한 결과가 필요하면 `npm run build` 자리에 아래 명령을 실행하고 PDF 생성·검증을 이어서 실행합니다.

```sh
DOCS_BUILD_TARGET=production DOCS_RELEASE_COMMIT="$(git rev-parse HEAD)" npm run build
```

웹에 올릴 파일은 `docusaurus/build/`에 있습니다. 문서와 PDF는 `/latest/`와 `/4.0%20Diplo/` 주소에서 열리고, 운영 빌드에는 사이트맵과 빌드 커밋을 담은 `release.json`이 포함됩니다.

## PR마다 미리보기 받기

Diplo 문서를 수정하고 PR을 열거나 업데이트하면 GitHub Actions의 **Diplo documentation preview**가 정적 빌드, 내부 링크·앵커, 한글 검색, PDF 생성을 확인합니다. 성공한 실행의 Artifacts에서 `diplo-preview-site`를 받은 뒤 로컬 웹 서버로 열 수 있습니다.

```sh
mkdir -p diplo-preview
tar -xzf docs-site.tar.gz -C diplo-preview
python3 -m http.server 8080 --bind 127.0.0.1 --directory diplo-preview
```

[다운로드한 미리보기](http://127.0.0.1:8080/latest/)를 엽니다. GitHub는 미리보기 산출물을 하루 동안 보관합니다. 포크 PR의 실행에 승인이 필요한 경우 원본 저장소의 쓰기 권한자가 PR 화면에서 승인합니다.

Codex 자동 리뷰는 원본 저장소에 쓰기 또는 관리자 권한이 있는 사람이 [Codex 설정](https://chatgpt.com/codex/settings/code-review)에서 저장소를 연결하고 **Review code → Automatic review**를 활성화합니다. 저장소별 리뷰 기준은 [AGENTS.md](AGENTS.md)에 있습니다. 연결이 끝나면 PR에 `@codex review`를 댓글로 남겨 개별 리뷰도 요청할 수 있습니다.

## 운영 Nginx에 배포하기

1. PR 검증을 확인하고 원본 저장소의 `master`에 병합합니다.
2. GitHub에서 **Actions → Deploy Docusaurus to production → Run workflow**를 열고 `master`를 선택합니다. 첫 실행은 `dry_run`을 켜서 빌드와 운영 서버 대상 동기화를 점검합니다.
3. 검증 결과를 확인하고 같은 워크플로를 `dry_run`을 끈 상태로 실행합니다. 내부 러너가 기존 사이트를 백업한 뒤 검증한 빌드를 Nginx의 `/usr/share/nginx/html/`에 동기화합니다.
4. [운영 문서](https://docs.ablecloud.io/latest/)와 [Diplo 기존 주소](https://docs.ablecloud.io/4.0%20Diplo/)에서 검색과 PDF를 확인합니다. [release.json](https://docs.ablecloud.io/release.json)의 `commit`이 실행한 커밋과 일치하는지 확인합니다.

운영 워크플로는 `docs-production-deploy` 그룹, `docs-deploy` 러너 라벨, `docs-production` 환경을 사용합니다. 기존 환경의 `DOCS_DEPLOY_HOST`, `DOCS_DEPLOY_HOST_KEY`, `DOCS_DEPLOY_VM_UUID`를 변수로 유지하고 `DOCS_DEPLOY_PASSWORD`는 Secret으로 관리합니다. 서버의 `1.0 Allo/`, `2.0 Bronto/`, `3.0 Cerato/`는 정적 보관본으로 유지합니다. 새 서버를 사용할 경우 기존 서버나 보관본에서 이 세 디렉터리부터 복사합니다.

배포 직후 공개 주소 검증이 실패하면 워크플로가 직전 사이트를 복원합니다. 수동 복원이 필요하면 운영 서버의 `/var/backups/ablestack-docs-deploy/<run-id>-<attempt>/site/`를 해당 실행의 백업으로 확인한 뒤 운영 문서 루트에 복원합니다.

### 별도 웹 서버에서 실행하기

검증한 `docusaurus/build/`의 내용 전체를 정적 웹 서버의 문서 루트에 배치하고 `index.html`을 디렉터리 인덱스로 설정합니다. PowerFlex 등 삭제된 주소가 404를 반환하도록 일반 파일과 디렉터리만 제공하는 설정을 사용합니다. 이 저장소의 [Nginx 예시 설정](docker/nginx/default.conf)으로도 확인할 수 있습니다. 저장소 루트에서 실행합니다.

```sh
docker build -f docker/nginx/Dockerfile -t ablestack-docs:diplo .
docker run --rm -p 127.0.0.1:8080:80 ablestack-docs:diplo
```

별도 서버에서 자체 도메인으로 호스팅할 때는 `docusaurus/docusaurus.config.js`의 `url`을 해당 도메인에 맞추고 다시 빌드합니다.
