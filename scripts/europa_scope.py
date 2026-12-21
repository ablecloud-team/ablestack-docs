"""Keep the version's menu, search index and published screenshots in sync."""
import re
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
