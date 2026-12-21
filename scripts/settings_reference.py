"""Render the versioned settings catalog without contacting a Mold server."""
from functools import lru_cache
import json
import re
from html import escape
from pathlib import Path

from mkdocs.plugins import event_priority

ROOT = Path(__file__).resolve().parents[1] / "resources" / "settings"
GLOBAL = "Mold → 구성 → 글로벌 설정"
SCOPES = {
    "Zone": "인프라스트럭쳐 → Zone",
    "Cluster": "인프라스트럭쳐 → 클러스터",
    "StoragePool": "인프라스트럭쳐 → 기본 스토리지",
    "ImageStore": "인프라스트럭쳐 → 2차 스토리지",
    "ManagementServer": "인프라스트럭쳐 → 관리 서버",
    "Domain": "도메인",
    "Account": "계정",
}
LABELS = {
    "dynamic": "동적 적용",
    "restart": "재시작 필요",
    "next": "다음 실행에 적용",
    "browser": "화면 새로고침",
    "mixed": "일부 동적 적용",
    "ignored": "해당 경로에서 미사용",
    "external": "데몬 재시작",
    "policy": "정책 재구성",
    "invocation": "실행 시 지정",
    "scheduler": "DR 프로세스 재시작",
    "module": "모듈 초기화",
    "retired": "이전 키",
}


def label(r):
    if r["slug"] == "retired":
        return LABELS["retired"]
    return LABELS[r.get("mode", "dynamic" if r["dynamic"] else "restart")]


@lru_cache(maxsize=1)
def load_catalog(root=ROOT):
    meta = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    records = {}
    for slug in meta["titles"]:
        rows = json.loads((root / f"{slug}.json").read_text(encoding="utf-8"))
        for r in rows:
            identity = r.get("path", GLOBAL), r["key"]
            if identity in records:
                raise ValueError(f"중복된 설정 {identity}")
            anchor = "cfg-" + re.sub(r"[^a-zA-Z0-9_.-]+", "-", r["key"]).strip("-")
            if slug == "agent-netbackup":
                anchor += "-" + Path(r["path"]).stem.split("-")[-1].replace("{정책명}", "policy")
            if slug == "retired":
                r["location"] = "이전 키 · 신규 구성에서 사용하지 않음"
            elif r.get("tool"):
                r["location"] = r["path"] + " · " + r.get("context", r["tool"])
            elif "path" in r:
                r["location"] = r["path"]
            else:
                locations = [GLOBAL] + [
                    f"Mold → {SCOPES[s]} → 대상 선택 → 설정"
                    for s in r["scope"] if s != "Global"
                ]
                r["location"] = " / ".join(locations)
            records[identity] = dict(r, slug=slug, anchor=anchor)
    return meta, records


def timing(r):
    if r.get("apply"):
        return r["apply"]
    if "path" not in r:
        if r["dynamic"]:
            return "변경 후 해당 작업이나 주기가 값을 다시 읽을 때"
        return "값을 읽는 관리 서버의 mold.service 재시작 후"
    if r["path"].startswith(("/etc/cloudstack/usage/", "/etc/default/cloudstack-usage")):
        return "mold-usage.service 시작 시"
    if r["path"].startswith(("/etc/cloudstack/agent/", "/etc/default/cloudstack-agent")):
        return "대상 호스트의 mold-agent.service 시작 시"
    return "해당 관리 서버의 mold.service 시작 시"


def index_html(meta, records, changed):
    index = []
    for row in records.values():
        slug = row["slug"]
        if changed and not row.get("change"):
            continue
        area = "이전 키" if slug == "retired" else "설정 파일" if "path" in row else "Mold 글로벌 설정"
        if row.get("tool"):
            area = row["tool"]
        index.append([row["key"], row["name"], area, meta["titles"][slug],
                      row["location"], label(row),
                      row.get("change", ""), slug, row["anchor"]])
    data = escape(json.dumps(sorted(index), ensure_ascii=False))
    return f"""<div class="cfg-finder" hidden>
    <div class="cfg-controls">
      <label>검색<input type="search" placeholder="설정 키, 이름, 파일 경로" autocomplete="off"></label>
      <label>설정 위치<select aria-label="설정 위치"><option value="">전체 위치</option></select></label>
      <label>적용 시점<select aria-label="적용 시점"><option value="">전체 시점</option></select></label>
      <label>버전 비교<select aria-label="버전 비교"><option value="">전체 항목</option></select></label>
    </div>
    <div class="cfg-status" role="status"></div>
    <ul class="cfg-results"></ul>
    <button class="md-button" type="button">더 보기</button>
    <span hidden class="cfg-data" data-index="{data}"></span>
</div>"""


def render_entry(meta, records, r):
    key, slug = r["key"], r["slug"]
    heading = f'## {r["name"]} {{ #{r["anchor"]} }}'
    parts = [heading, "", '<div class="cfg-entry">', f'<code class="cfg-key">{escape(key)}</code>']
    if r.get("change"):
        parts.append(f'<span class="cfg-tag">Europa {r["change"]}</span>')
    parts.append(f'<p>{escape(r["description"])}</p>')
    if slug != "retired":
        fields = [("설정 위치", r["location"]), ("기본값", r["default"])]
        if "initial" in r:
            fields.append(("설치 파일", r["initial"]))
        fields.append(("설정 가능 값", f'{r["type"]} · {r["allowed"]}'))
        if "mode" in r:
            dynamic = {"mixed": "일부 경로만 가능", "ignored": "이 경로에서는 적용되지 않음"}
            fields.append(("동적 적용", dynamic.get(r["mode"], "가능" if r["dynamic"] else "불가")))
        fields.append(("적용 시점", f'{label(r)} · {timing(r)}'))
        if "previous" in r:
            fields.append(("Diplo", r["previous"]))
        parts.append('<dl>' + ''.join(f"<dt>{label}</dt><dd>{escape(text)}</dd>"
                                      for label, text in fields) + '</dl>')
    if r.get("note"):
        parts.append(f'<p class="cfg-note">{escape(r["note"])}</p>')
    if r.get("parent"):
        parent = records.get((r.get("path", GLOBAL), r["parent"]))
        if parent:
            href = ("" if parent["slug"] == slug else "../" + parent["slug"] + "/") + "#" + parent["anchor"]
            parts.append(f'<p>관련 설정 <a href="{href}">{escape(parent["key"])}</a></p>')
    links = []
    for i, src in enumerate([r["source"], *r.get("readers", [])]):
        tool_source = r.get("tool") and not src.startswith(("plugins/", "server/", "api/"))
        repo = "ablestack-qemu-exec-tools" if tool_source else "ablestack-cloud"
        ref = meta["tools"] if tool_source else meta["europa"]
        if slug == "retired" and src.endswith(".java"):
            ref = meta["diplo"]
        url = f'https://github.com/ablecloud-team/{repo}/blob/{ref}/{src}'
        file, _, lines = src.partition("#L")
        text = Path(file).name + (":" + lines.replace("-L", "–") if lines else "")
        links.append(f'<a href="{escape(url)}">{escape(text)}</a>')
    parts.append('<div class="cfg-source">소스 · ' + " · ".join(links) + '</div>')
    parts.append('</div>')
    return "\n".join(parts)


def on_pre_build(**kwargs):
    load_catalog.cache_clear()


def on_serve(server, **kwargs):
    server.watch(str(ROOT))
    return server


@event_priority(-40)
def on_page_markdown(markdown, page, **kwargs):
    if not page.file.src_uri.startswith("settings/"):
        return markdown
    slug = Path(page.file.src_uri).stem
    if slug == "apply":
        return markdown
    meta, records = load_catalog()
    if slug in ("index", "changes"):
        return markdown.replace("<!-- settings:finder -->", index_html(meta, records, slug == "changes"))
    content = "\n\n".join(render_entry(meta, records, r)
                           for r in records.values() if r["slug"] == slug)
    if not content:
        raise ValueError(f"등록되지 않은 설정 문서 {slug}")
    return markdown.replace("<!-- settings:entries -->", content)
