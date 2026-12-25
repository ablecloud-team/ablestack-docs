# ABLESTACK Online Docs

ABLESTACK Online Docs는 ABLESTACK의 아키텍처, 설치, 운영, 사용자 가이드를 제공하는 문서 저장소입니다. 문서는 [MkDocs](https://www.mkdocs.org/)와 [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)로 빌드하며, 운영 배포본은 `mike`를 사용해 버전별 정적 사이트 구조로 관리합니다.

현재 운영 배포 구조는 단일 `site/` 디렉터리를 웹 서버 루트에 복사하는 방식이 아니라, `versions.json`, `latest` alias, 버전별 디렉터리를 포함하는 `mike` 산출물 구조입니다. 따라서 운영 배포 시에는 `mkdocs build` 결과물만 복사하지 않고 `mike` 기반 배포 절차를 사용해야 합니다.

## 문서 구조

- `docs/`: Markdown 문서와 정적 자산
- `docs/assets/`: 이미지, CSS, drawio 등 문서 자산
- `resources/`: PDF export용 스타일시트와 cover 템플릿
- `mkdocs.yml`: MkDocs 사이트, 테마, 플러그인, 목차 설정
- `pdf-title-hook.py`: H1 제목이 없는 페이지에 제목을 자동 추가하는 MkDocs hook
- `markdown-format.md`: 문서 작성 형식 예시

## 로컬 개발 환경

Python 가상환경을 만들고 저장소에서 관리하는 의존성 파일을 기준으로 패키지를 설치합니다. OS 패키지 매니저로 MkDocs를 직접 설치하면 운영 빌드와 버전이 달라질 수 있으므로 권장하지 않습니다.

```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
```

Windows PowerShell에서는 가상환경 활성화 명령만 다음과 같이 실행합니다.

```powershell
.\.venv\Scripts\Activate.ps1
```

PDF export까지 로컬에서 확인해야 하는 경우 Playwright 브라우저가 필요합니다. GitHub Actions에서는 `playwright install --with-deps chromium` 방식으로 필요한 런타임을 함께 설치합니다.

## 로컬 미리보기

문서를 작성하는 동안에는 MkDocs 개발 서버로 결과를 확인합니다.

```bash
mkdocs serve
```

브라우저에서 다음 주소로 접속합니다.

```text
http://127.0.0.1:8000
```

다른 장비에서 접속해 확인해야 하는 경우 다음과 같이 실행합니다.

```bash
mkdocs serve -a 0.0.0.0:8000
```

## 로컬 빌드 검증

HTML 정적 사이트만 검증할 때는 다음 명령을 사용합니다.

```bash
mkdocs build
```

운영 배포와 동일하게 PDF export까지 포함해 검증하려면 `MKDOCS_EXPORTER_PDF` 환경변수를 활성화합니다.

```bash
MKDOCS_EXPORTER_PDF=true mkdocs build
```

Windows PowerShell에서는 다음과 같이 실행합니다.

```powershell
$env:MKDOCS_EXPORTER_PDF = "true"
mkdocs build
```

문서 링크 품질까지 엄격하게 확인할 때는 `mkdocs build --strict`를 별도로 실행합니다. `--strict`는 경고도 실패로 처리하므로, 운영 배포 전 품질 게이트로 사용하는 것을 권장합니다.

## 동영상 가이드

동영상 가이드는 `resources/video-guide.json`의 단계 코드별로 화면을 구성합니다. 같은 작업을 두 환경에서 시연한 경우 하나의 주제에 GFS2와 Glue 영상을 함께 등록합니다. 영상 한 편의 식별자는 해당 영상의 MP4 파일과 WebP 표지의 파일명으로 사용합니다.

영상을 갱신할 때는 `docs/video-guide/media/`의 원본과 표지, 목록의 재생 시간·설명·SHA-256을 함께 갱신합니다. 새 분류는 `docs/video-guide/`에 Markdown 페이지를 추가하고 `mkdocs.yml`의 동영상 가이드 메뉴에 등록합니다. 빌드 시 `scripts/video_guide.py`가 목록과 분류 페이지를 생성합니다.

Mike가 영상과 표지를 각 버전의 `video-guide/media/`에 포함합니다. 로컬 배포 후 `python scripts/serve_mike.py 8001`을 실행하면 현재 저장소의 `gh-pages`에서 직접 읽어 [동영상 가이드](http://127.0.0.1:8001/latest/video-guide/)를 제공합니다. 이 서버는 루프백 주소에서만 수신하며 MP4 구간 요청을 지원합니다.

## 버전 배포 방식

운영 사이트는 `mike`를 사용해 문서 버전과 alias를 관리합니다. 루트 `index.html`은 기본 alias로 redirect하고, `versions.json`과 버전별 디렉터리는 `mike`가 생성합니다.

예를 들어 `4.10 Europa` 버전을 `latest` alias로 배포하려면 다음과 같은 형태를 사용합니다.

```bash
MKDOCS_EXPORTER_PDF=true mike deploy --update-aliases "4.10 Europa" latest
mike set-default latest
```

빌드할 버전과 별칭은 `.github/docs-deploy.yml`에서 정합니다. GitHub Actions를 수동으로 실행할 때 입력한 값은 해당 빌드에만 우선 적용됩니다.

## 운영 사이트 배포

GitHub Actions는 문서를 빌드하고, 운영자는 내부 관리 PC에서 검증한 정적 파일을 Doc VM에 전달합니다. 운영 SSH 접속은 승인된 관리망 주소의 TCP 22로만 허용합니다. Doc VM에 GitHub runner를 설치하거나 외부 접속을 열 필요가 없습니다.

### 배포할 빌드 선택

PR에서는 단위 테스트와 엄격한 HTML 빌드를 실행합니다. 기능 브랜치에서는 PDF와 Nginx 이미지도 확인합니다. 업스트림 `master`의 빌드는 Mike 버전과 기본 별칭을 `gh-pages`에 기록하고, 운영용 `docs-deploy-payload`를 7일간 보관합니다. 이 시점까지 운영 Nginx에서 제공하는 문서는 그대로 유지됩니다.

1. 업스트림의 Actions 화면에서 현재 `master` 커밋과 일치하는 실행을 찾습니다.
2. `build` 작업이 성공했고 `docs-deploy-payload`가 남아 있는지 확인합니다. 실행 URL의 `/actions/runs/` 뒤 숫자가 실행 ID입니다.
3. 내부 Linux 관리 PC에서 검토를 마친 배포 스크립트와 Python 3.12, GitHub CLI, OpenSSH, sshpass, rsync를 준비합니다. `gh` 계정에는 업스트림 실행 기록과 산출물, `docs-production` 환경 변수의 조회 권한이 필요합니다. 임시 디렉터리에 ZIP, 압축 파일과 전체 사이트를 함께 보관할 공간을 확보합니다.

### 사전 검증과 전환

운영자는 `docs-production`에 등록한 `DOCS_DEPLOY_HOST`, `DOCS_DEPLOY_HOST_KEY`, `DOCS_DEPLOY_VM_UUID`가 콘솔에서 확인한 주소, Ed25519 호스트 공개 키, VM UUID와 일치하는지 확인합니다. 스크립트는 세 값을 함께 검증하므로 등록값만 바꿔 접속 대상을 변경할 수 없습니다. VM을 교체하면 콘솔에서 새 식별 정보를 대조하고 `TARGET_PIN` 변경을 별도로 검토합니다.

저장소 루트에서 다음 명령을 실행합니다. SSH 비밀번호는 프롬프트에서만 입력합니다. 운영 비밀번호를 GitHub Actions에 전달하거나 파일에 기록하지 않습니다.

```bash
read -rp 'Actions 실행 ID: ' RUN_ID
python3.12 -I scripts/deploy_docs_internal.py "$RUN_ID"
```

스크립트는 ZIP의 SHA-256을 GitHub 기록과 대조하고, Mike 별칭과 커밋, PDF, 검색 색인, 이전 버전 목록을 검사합니다. SSH 호스트 키와 VM UUID를 확인한 뒤 VM 내부에서 현재 Nginx 응답을 검사합니다. `Dry run passed`가 표시되면 대상 버전과 전송량을 검토하고 같은 실행 ID로 전환합니다. 이미 받은 원본 ZIP을 재사용하려면 두 명령에 모두 `--artifact 경로/파일.zip`을 추가합니다.

```bash
python3.12 -I scripts/deploy_docs_internal.py "$RUN_ID" --apply
```

전환할 때는 기존 사이트를 서비스하면서 같은 파일시스템의 비공개 디렉터리에 새 사이트를 만듭니다. 전체 파일 비교와 커밋 재확인을 통과하면 두 디렉터리를 한 번에 교환합니다. VM 안에서 루트, 버전 목록, 최신 문서, PDF, 검색 색인의 HTTP 응답을 빌드 파일과 대조합니다. `Published`와 버전, 커밋, 백업 경로가 출력되면 전환이 완료된 것입니다. `Already deployed and verified`는 같은 파일이 이미 서비스 중임을 뜻합니다.

전환 후 검사에 실패하면 이전 디렉터리를 다시 교환하고 응답을 확인합니다. SSH 연결이 중간에 끊기면 먼저 사전 검증 명령으로 현재 버전을 확인합니다. 이전 사이트는 `/var/backups/ablestack-docs-deploy/<실행 ID>-<시도 번호>-<임의 값>/site`에 보존합니다. 운영자는 배포 결과와 여유 공간을 확인한 뒤 보존 정책에 따라 백업을 관리합니다.

## Air-gapped 이미지

GitHub Actions는 `mike`로 생성한 `gh-pages` 산출물을 그대로 포함하는 nginx Docker 이미지를 함께 생성합니다. 이 이미지는 Python, MkDocs, `mike` 없이 컨테이너 실행만으로 문서 사이트를 제공합니다.

이미지 산출물 기본값은 `.github/docs-deploy.yml`의 `image` 섹션에서 관리합니다. 기본 이미지 이름은 `ablestack-docs-nginx`이며, release mode에서는 `release.id` 값을 Docker tag로 변환한 태그와 `latest` 태그를 함께 생성합니다. 예를 들어 자동 release id `4.10-Europa-20261215-143015`는 같은 이름의 Docker tag로 사용됩니다. GitHub Actions 환경에서는 commit 추적을 위해 `sha-<short-sha>` tag도 함께 생성합니다.

컨테이너 이미지는 `docker/nginx/Dockerfile`과 `docker/nginx/default.conf`를 사용합니다. 이미지에는 `mike` 산출물 전체가 `/usr/share/nginx/html/`로 복사되며, `latest` alias는 컨테이너 안에서 바로 서비스되도록 실제 디렉터리로 풀어 복사합니다.

workflow는 이미지를 만든 뒤 컨테이너를 직접 실행해서 다음 경로를 검증합니다. 컨테이너 내부 nginx는 80 포트를 사용하고, 기본 호스트 노출 포트는 8090입니다.

- `http://127.0.0.1:8090/`
- `http://127.0.0.1:8090/latest/`
- `http://127.0.0.1:8090/latest/index.pdf`

검증이 끝나면 `docker save | gzip`으로 air-gapped 전달용 tar.gz를 만들고 GitHub Actions artifact로 업로드합니다. artifact 이름은 기본적으로 다음 형태입니다.

```text
ablestack-docs-nginx-4.10-Europa-20261215-143015.tar.gz
```

업스트림 `master`에 변경 사항을 병합하면 이미지 파일을 첨부한 GitHub Release 초안이 생성됩니다. 운영자는 내부 배포 결과와 초안의 커밋을 대조한 뒤 공개합니다. 이미 공개한 릴리즈는 자동으로 덮어쓰지 않습니다.

GitHub Release에서 받을 때는 같은 릴리즈의 이미지 파일과 `SHA256SUMS`를 모두 빈 디렉터리에 저장합니다. 압축 파일이 2 GiB 미만이면 단일 파일로 제공하고, 2 GiB 이상이면 1,800 MiB 단위로 나눕니다. 마지막 조각은 더 작을 수 있습니다. 분할본은 릴리즈 본문에 표시된 순서대로 합칩니다. 아래는 두 조각인 경우의 예입니다.

```bash
(
  set -eu
  image=ablestack-docs-nginx-4.10-Europa-20261224-225108.tar.gz
  cat "$image.part01" "$image.part02" > "$image"
  sha256sum -c SHA256SUMS
  docker load -i "$image"
)
```

단일 파일은 결합 단계를 생략합니다. 분할본은 각 조각과 합친 파일 모두 검증을 통과해야 합니다. 실패한 업로드를 재시도하면 같은 커밋의 초안에서 크기와 SHA-256이 일치하는 파일은 유지하고 빠진 파일만 추가합니다. 기존 파일이 다르면 덮어쓰지 않고 중단합니다.

GitHub Actions 화면에서 artifact를 다운로드하면 zip 파일로 내려받아질 수 있습니다. 이 경우 먼저 압축을 풀어 내부의 tar.gz 파일을 꺼냅니다.

```bash
unzip ablestack-docs-nginx-4.10-Europa-20261215-143015.tar.gz.zip
```

폐쇄망 환경에서는 tar.gz 파일을 옮긴 뒤 다음과 같이 이미지를 로드하고 실행합니다.

```bash
docker load -i ablestack-docs-nginx-4.10-Europa-20261215-143015.tar.gz

docker run -d \
  --name ablestack-docs \
  --restart unless-stopped \
  -p 8090:80 \
  ablestack-docs-nginx:4.10-Europa-20261215-143015
```

컨테이너 실행 후에는 다음 명령으로 기본 페이지와 최신 버전 PDF를 확인합니다.

```bash
curl -fI http://127.0.0.1:8090/
curl -fI http://127.0.0.1:8090/latest/
curl -fI http://127.0.0.1:8090/latest/index.pdf
```

## 운영 배포 구조

운영 nginx 서버의 문서 루트는 `/usr/share/nginx/html/`입니다. 이 디렉터리는 `mike` 산출물 전용으로 관리합니다.

4.10 Europa 배포 후의 예시 구조는 다음과 같습니다.

```text
/usr/share/nginx/html/
├── index.html
├── versions.json
├── latest -> 4.10 Europa
├── 1.0 Allo/
├── 2.0 Bronto/
├── 3.0 Cerato/
├── 4.0 Diplo/
└── 4.10 Europa/
```

`site/` 디렉터리만 직접 복사하면 버전 목록, 기본 alias, PDF 링크, 과거 버전 유지 구조가 깨질 수 있습니다. 운영 반영은 GitHub Actions에서 생성한 `mike` 산출물을 기준으로 수행합니다.

## 문서 작성 형식

이미지 정렬, 이미지 테두리, 코드블록, admonition 등 문서 작성 형식은 `markdown-format.md`를 참고합니다.

```markdown
![이미지 이름](이미지 상대경로){:class="imgCenter"}
```

문서 작성 시 기본 Markdown과 MkDocs Material 확장 문법을 함께 사용할 수 있습니다.

## 참고

- [MkDocs 가이드](https://www.mkdocs.org/)
- [Material for MkDocs 가이드](https://squidfunk.github.io/mkdocs-material/)
- [mike](https://github.com/jimporter/mike)
