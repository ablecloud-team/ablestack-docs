"""Keep the version's menu, search index and published screenshots in sync."""
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import unquote

from mkdocs.plugins import event_priority


def menu_pages(nav):
    if isinstance(nav, str):
        if nav.endswith(".md") and "://" not in nav:
            yield nav
    elif isinstance(nav, dict):
        for item in nav.values():
            yield from menu_pages(item)
    elif isinstance(nav, list):
        for item in nav:
            yield from menu_pages(item)


# Used from the landing-page CSS and PDF covers, outside the Markdown body.
THEME_IMAGES = {
    "assets/images/europa-cloud-ai.webp",
    "assets/images/europa-cloud-ai-portrait.webp",
    "assets/images/white-logo-ablestack.png",
}
IMAGE_REF = re.compile(r"""assets/images/[^\n<>"']+?\.(?:png|jpe?g|gif|svg|webp)""", re.I)


@event_priority(-50)
def on_files(files, config, **kwargs):
    # Removing only the menu entry leaves an accessible page and searchable text.
    pages = set(menu_pages(config.nav))
    if not pages:
        raise ValueError("Europa 배포 대상 메뉴를 확인하세요.")
    referenced = set(THEME_IMAGES)
    for file in list(files):
        if not file.is_documentation_page():
            continue
        if file.src_uri not in pages:
            files.remove(file)
            continue
        referenced.update(IMAGE_REF.findall(unquote(file.content_string)))
    for file in list(files):
        if file.src_uri.startswith("assets/images/") and file.src_uri not in referenced:
            files.remove(file)
    return files


# Preserve published bookmarks without changing Material's TOC or the print copy.
ANCHORS = json.loads(Path(__file__).with_name("getting_started_anchors.json").read_text(encoding="utf-8"))
HEADING = re.compile(r'<h[1-6]\b[^>]*?\bid="([^"]+)"[^>]*>')
MATERIAL_CONFIG = re.compile(r'(<script id="__config" type="application/json">)(.*?)(</script>)', re.S)


def without_version_selector(match):
    settings = json.loads(match[2])
    settings.pop("version", None)
    return match[1] + json.dumps(settings).replace("<", "\\u003c") + match[3]


@event_priority(-110)
def on_post_page(output, page, **kwargs):
    # mkdocs-exporter queues page.html for later printing from a temporary file.
    # Only the web response can fetch Mike's versions.json.
    if "pdf" in getattr(page, "formats", {}) and getattr(page, "html", None):
        page.html = MATERIAL_CONFIG.sub(without_version_selector, page.html, count=1)

    groups = ANCHORS.get(page.file.src_uri)
    if not groups:
        return output
    pending = groups.copy()

    def insert_aliases(match):
        aliases = pending.pop(match[1], [])
        return match[0] + "".join(
            f'<span class="legacy-heading" id="{escape(alias)}" aria-hidden="true"></span>'
            for alias in aliases
        )

    output = HEADING.sub(insert_aliases, output)
    if pending:
        raise ValueError(f"{page.file.src_uri}의 이전 링크 연결 대상을 확인하세요. {list(pending)}")
    return output


@event_priority(-120)
def on_post_build(config, **kwargs):
    # Keep the five retired URLs outside the search index and version navigation.
    root = Path(config["site_dir"]) / "getting-started"
    if not (root / "index.html").exists():
        return
    for key, title in {"overview": "설치 준비", "cube": "Cube", "glue": "Glue",
                       "mold": "Mold", "wall": "Wall"}.items():
        folder = root / f"install-guide-hci-filesystem-{key}"
        folder.mkdir(exist_ok=True)
        (folder / "index.html").write_text(f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>HCI Filesystem {title} 안내 | ABLESTACK</title>
<style>:root{{color-scheme:light dark}}main{{max-width:42rem;margin:10vh auto;padding:1rem;
font:1.1rem/1.8 system-ui,sans-serif;word-break:keep-all}}h1{{font-size:1.6rem}}</style></head>
<body><main><h1>HCI Filesystem {title} 문서 안내</h1>
<p>이전 HCI Filesystem 설치 문서는 Europa의 설치 가이드에서 제외되었습니다.
기존 클러스터를 유지하거나 증설할 때는 설치된 버전과 저장 방식을 먼저 확인하세요.
Glue RBD 기반의 신규 설치 절차를 기존 파일시스템에 그대로 적용하면 데이터가 손실될 수 있습니다.</p>
<p>기존 환경은 설치 당시의 구성 기록과 해당 버전의 문서를 확인하고,
저장 방식 변경이 필요하면 작업 전에 기술지원 담당자와 이관 및 복구 계획을 검토하세요.</p>
<p><a href="../">Europa 설치 유형 선택</a> · <a href="../../">문서 홈에서 버전 선택</a></p>
</main></body></html>""", encoding="utf-8")
