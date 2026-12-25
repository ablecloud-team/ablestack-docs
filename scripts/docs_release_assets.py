#!/usr/bin/env python3
"""Prepare a docker-save archive and verify uploads to an existing GitHub draft."""

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

LIMIT = 2**31  # GitHub requires each asset to be strictly smaller than 2 GiB.
PART_SIZE = 1800 * 1024**2
BUFFER = 4 * 1024**2


def layout(name, size):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*\.tar\.gz", name) or size <= 0:
        raise ValueError("Expected a non-empty image archive with a safe basename")
    if size < LIMIT:
        return [name]
    count = (size + PART_SIZE - 1) // PART_SIZE
    width = max(2, len(str(count)))
    return [f"{name}.part{i:0{width}d}" for i in range(1, count + 1)]


def digest(path):
    with path.open("rb") as src:
        return hashlib.file_digest(src, "sha256").hexdigest()


def prepare(archive, directory):
    """Read once, hash the whole file and each part, and keep the input intact."""
    size = archive.stat().st_size
    names = layout(archive.name, size)
    directory.mkdir()
    whole = hashlib.sha256()
    checks = []
    remaining = size
    with archive.open("rb") as src:
        for name in names:
            part = hashlib.sha256()
            left = min(PART_SIZE, remaining) if len(names) > 1 else remaining
            with (directory / name).open("xb") as dst:
                while left:
                    chunk = src.read(min(left, BUFFER))
                    if not chunk:
                        raise ValueError("Truncated archive")
                    dst.write(chunk)
                    part.update(chunk)
                    whole.update(chunk)
                    left -= len(chunk)
                    remaining -= len(chunk)
            checks.append(f"{part.hexdigest()}  {name}\n")
        if remaining or src.read(1):
            raise ValueError("Archive size changed during packaging")
    if len(names) > 1:
        checks.append(f"{whole.hexdigest()}  {archive.name}\n")
    (directory / "SHA256SUMS").write_text("".join(checks), encoding="ascii")
    return names


def instructions(image, names, refs):
    if not refs or not all(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:/-]*", ref) for ref in refs):
        raise ValueError("Invalid image reference")
    files = ", ".join(f"`{name}`" for name in [*names, "SHA256SUMS"])
    commands = ["set -eu"]
    if len(names) > 1:
        commands.append(f"cat {' '.join(names)} > {image}")
    commands.extend(
        [
            "sha256sum -c SHA256SUMS",
            f"docker load -i {image}",
            f"docker run -d --name ablestack-docs --restart unless-stopped -p 8090:80 {refs[0]}",
        ]
    )
    return (
        f"\n## 컨테이너 이미지\n\n- 첨부 파일: {files}\n- 이미지 태그: {' '.join(refs)}\n\n"
        "첨부 파일을 모두 같은 빈 디렉터리에 복사한 뒤 아래 명령을 실행합니다. "
        "검증에 실패하면 이미지를 불러오기 전에 중단합니다.\n\n"
        "```bash\n(\n  " + "\n  ".join(commands) + "\n)\n```\n"
    )


def missing_assets(release, tag, commit, expected):
    if not (release["draft"] and release["tag_name"] == tag and release["target_commitish"] == commit):
        raise ValueError("Refusing to change a published release or a different build")
    missing = set(expected)
    for asset in release["assets"]:
        name = asset["name"]
        actual = (asset["size"], asset.get("digest"))
        if name not in missing or asset["state"] != "uploaded" or actual != expected[name]:
            raise ValueError(f"Unexpected or mismatched asset: {name}")
        missing.remove(name)
    return sorted(missing)


def upload(directory, repo, tag, commit):
    expected = {p.name: (p.stat().st_size, "sha256:" + digest(p)) for p in directory.iterdir()}
    if "SHA256SUMS" not in expected or len(expected) < 2:
        raise ValueError("Incomplete release assets")
    rid = subprocess.check_output(
        ["gh", "release", "view", tag, "--repo", repo, "--json", "databaseId", "--jq", ".databaseId"],
        text=True,
    ).strip()

    def pending():
        data = subprocess.check_output(["gh", "api", f"repos/{repo}/releases/{int(rid)}"])
        return missing_assets(json.loads(data), tag, commit, expected)

    names = pending()
    if names:
        subprocess.run(
            ["gh", "release", "upload", tag, "--repo", repo, *(str(directory / name) for name in names)],
            check=True,
        )
    if pending():
        raise RuntimeError("Missing release assets after upload")
    print(f"Verified {len(expected)} release assets for {tag}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    package = commands.add_parser("prepare")
    package.add_argument("archive", type=Path)
    package.add_argument("notes", type=Path)
    package.add_argument("refs", nargs="+")
    publish = commands.add_parser("upload")
    publish.add_argument("repo")
    publish.add_argument("tag")
    publish.add_argument("commit")
    args = parser.parse_args()
    directory = Path("release-assets")
    if args.action == "prepare":
        names = prepare(args.archive, directory)
        with args.notes.open("a", encoding="utf8") as notes:
            notes.write(instructions(args.archive.name, names, args.refs))
    else:
        upload(directory, args.repo, args.tag, args.commit)


if __name__ == "__main__":
    main()
