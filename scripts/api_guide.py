"""Render tested source files verbatim and bundle only reviewed sample files."""
from io import BytesIO
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from bs4 import BeautifulSoup
from mkdocs.plugins import event_priority
from mkdocs.structure.files import File

EXAMPLES = Path(__file__).resolve().parents[1] / "docs/api-guide/examples"
FILES = (
    "connect.sh", "Mold.java", "mold.py", "tag_job.py",
    "go/main.go", "go/go.mod", "go/go.sum",
    "ansible/inspect.yml", "ansible/provision.yml", "ansible/mold-instances.yml",
    "ansible/mold-names.mold-instances.yml", "terraform/read/main.tf", "terraform/lab/main.tf",
)
LANG = {".java": "java", ".go": "go", ".yml": "yaml", ".tf": "hcl", ".sh": "bash", ".py": "python"}


def bundle():
    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        for filename in FILES:
            path = EXAMPLES / filename
            content = path.read_bytes().replace(b"\r\n", b"\n")
            archive.writestr(ZipInfo("europa-api/" + filename), content, compress_type=ZIP_DEFLATED)
    return buffer.getvalue()


def on_files(files, config, **kwargs):
    # Do not publish a local .terraform directory, plan or state left by a reader.
    for file in list(files):
        if file.src_uri.startswith("api-guide/examples/"):
            files.remove(file)
    files.append(File.generated(config, "api-guide/europa-api.zip", content=bundle()))
    return files


@event_priority(-40)
def on_page_markdown(markdown, page, **kwargs):
    if not page.file.src_uri.startswith("api-guide/"):
        return markdown

    def sample(match):
        filename = match[1]
        if filename not in FILES:
            raise ValueError(f"Unknown API sample {filename}")
        path = EXAMPLES / filename
        code = path.read_text(encoding="utf-8").rstrip()
        return f'```{LANG[path.suffix]} title="{filename}"\n{code}\n```'

    return re.sub(r"^<!-- sample: ([\w./-]+) -->$", sample, markdown, flags=re.M)


def on_serve(server, **kwargs):
    server.watch(str(EXAMPLES))
    return server


@event_priority(-110)
def on_post_page(output, page, **kwargs):
    """Keep line breaks in long examples when Paged.js splits a highlighted block."""
    if page.file.src_uri.startswith("api-guide/") and "pdf" in getattr(page, "formats", {}):
        # The PDF renderer reads page.html after the web output has been returned.
        doc = BeautifulSoup(page.html, "lxml")
        for code in doc.select("article pre > code"):
            lines = code.get_text().expandtabs(4).splitlines()
            code.clear()
            for text in lines:
                line = doc.new_tag("span", attrs={"class": "api-print-line"})
                line.string = text or " "
                code.append(line)
        page.html = str(doc)
    return output
