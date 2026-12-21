"""Build one searchable guide and its chapter pages from version-local video assets."""
import json
import re
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from mkdocs.plugins import event_priority

RESOURCES = Path(__file__).resolve().parents[1] / "resources"
CATALOG = RESOURCES / "video-guide.json"
TEMPLATE = RESOURCES / "templates" / "video-guide.html.j2"
DIRECTORY = "video-guide"
MARKER = "<!-- video-guide -->"


def load_topics(docs, chapters):
    topics = json.loads(CATALOG.read_text(encoding="utf-8"))
    ids = set()
    for code, topic in topics.items():
        if topic["section"] not in chapters or not topic["clips"]:
            raise ValueError(f"{code}의 영상 분류와 목록을 확인하세요.")
        doc = topic["doc"].rstrip("/")
        if not ((docs / (doc + ".md")).is_file() or (docs / doc / "index.md").is_file()):
            raise ValueError(f"{code}의 관련 문서가 없습니다. {doc}")
        for clip in topic["clips"]:
            name = clip["id"]
            if name in ids or not re.fullmatch(r"[a-z0-9-]+", name):
                raise ValueError(f"영상 식별자를 확인하세요. {name}")
            ids.add(name)
            for ext in ("mp4", "webp"):
                if not (docs / DIRECTORY / "media" / f"{name}.{ext}").is_file():
                    raise ValueError(f"{code}의 미디어가 없습니다. {name}.{ext}")
            minutes, seconds = divmod(round(clip["seconds"]), 60)
            clip["time"] = f"{minutes}:{seconds:02d}"

    # Prefer the same storage environment when linking to another procedure.
    for topic in topics.values():
        if not topic.get("related"):
            continue
        other = topics[topic["related"]]
        for clip in topic["clips"]:
            target = next((c for c in other["clips"]
                           if c.get("environment") == clip.get("environment")), other["clips"][0])
            clip["related_url"] = f'../{other["section"]}/?v={target["id"]}'
            clip["related_title"] = other["title"]
    return topics


def render_guide(slug, config):
    items = next(section["동영상 가이드"] for section in config.nav if "동영상 가이드" in section)
    chapters = {Path(path).stem: label for item in items for label, path in item.items()
                if path != f"{DIRECTORY}/index.md"}
    topics = load_topics(Path(config.docs_dir), chapters)
    index = slug == "index"
    if not index:
        topics = {code: topic for code, topic in topics.items() if topic["section"] == slug}
    if not topics:
        raise ValueError(f"등록된 영상이 없습니다. {slug}")
    films = [clip for topic in topics.values() for clip in topic["clips"]]
    minutes, seconds = divmod(round(sum(clip["seconds"] for clip in films)), 60)
    hours, minutes = divmod(minutes, 60)
    duration = (f"{hours}시간 " if hours else "") + f"{minutes}분 {seconds}초"
    env = Environment(loader=FileSystemLoader(str(TEMPLATE.parent)), autoescape=True,
                      undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
    return env.get_template(TEMPLATE.name).render(
        index=index, slug=slug, chapters=chapters, topics=topics, count=len(films),
        duration=duration, version=config.extra["release"]["version"], prefix="./" if index else "../"
    )


@event_priority(-40)
def on_page_markdown(markdown, page, config, **kwargs):
    if page.file.src_uri.startswith(DIRECTORY + "/") and MARKER in markdown:
        return markdown.replace(MARKER, render_guide(Path(page.file.src_uri).stem, config))
    return markdown


def on_serve(server, **kwargs):
    server.watch(str(CATALOG))
    server.watch(str(TEMPLATE))
    return server
