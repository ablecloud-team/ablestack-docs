"""Audit a release catalog against a local Mold Git revision or sanitized API metadata.

Run with --cloud PATH [--ref REV]. An optional --snapshot JSON file can contain a
listConfigurations response or {"settings": [...]}. Never print live values.
"""
import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "resources" / "settings"
JAVA_KEY = re.compile(
    r'new\s+(?:Validated)?ConfigKey\s*(?:<[^>]*>)?\s*\(\s*'
    r'(?:(?:"[^"]+"|\w+)\s*,\s*\w+\.class|\w+\.class)\s*,\s*"([\w.-]+)"'
)


def read_catalog():
    meta = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    rows = [r for slug in meta["titles"]
            for r in json.loads((ROOT / f"{slug}.json").read_text(encoding="utf-8"))]
    return meta, rows


def check_source(repo, ref, meta, rows):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args]).decode("utf-8")

    rev = git("rev-parse", "--verify", ref + "^{commit}").strip()
    print("Mold", rev)
    sources = set(git("ls-tree", "-r", "--name-only", rev).splitlines())
    referenced = {r["source"] for r in rows if "dynamic" in r}
    errors = ["소스 경로 누락 " + f for f in sorted(referenced - sources)]
    ui = "ui/src/locales/global-settings/ko_KR.json"
    ui_keys = set(json.loads(git("show", rev + ":" + ui)))
    known = {r["key"] for r in rows if "path" not in r}
    errors.extend("UI 키 누락 " + k for k in sorted(ui_keys - known))
    files = {}
    for row in rows:
        if "path" in row:
            files.setdefault(row["path"], set()).add(row["key"])

    def require(path, expected):
        errors.extend(f"파일 키 누락 {path} {k}" for k in sorted(expected - files.get(path, set())))

    for source, target in [
        ("agent/conf/agent.properties", "agent/agent.properties"),
        ("agent/conf/uefi.properties.in", "agent/uefi.properties"),
        ("agent/conf/environment.properties.in", "agent/environment.properties"),
        ("client/conf/server.properties.in", "management/server.properties"),
        ("client/conf/environment.properties.in", "management/environment.properties"),
        ("client/conf/db.properties.in", "management/db.properties"),
        ("usage/conf/db.properties.in", "usage/db.properties"),
    ]:
        template = git("show", rev + ":" + source)
        keys = set(re.findall(r"^#?[ \t]*([\w.-]+)[ \t]*=", template, re.M))
        require("/etc/cloudstack/" + target, keys)

    agent_dir = "agent/src/main/java/com/cloud/agent/"
    props = git("show", rev + ":" + agent_dir + "properties/AgentProperties.java")
    agent = git("show", rev + ":" + agent_dir + "Agent.java")
    agent_keys = set(re.findall(r'new Property<>\(\s*"([\w.-]+)"', props))
    agent_keys.update(re.findall(r'getProperties\(\).getProperty\("([\w.-]+)"', agent))
    require("/etc/cloudstack/agent/agent.properties", agent_keys)

    # A second route catches new modules that have not been localized yet.
    candidates = git("grep", "-l", "-E", r"new[[:space:]]+(Validated)?ConfigKey", rev,
                     "--", "*/src/main/*.java").splitlines()
    declared = set()
    for path in candidates:
        java = git("show", path)
        java = re.sub(r"/\*.*?\*/|^\s*//.*?$", "", java, flags=re.S | re.M)
        declared.update(JAVA_KEY.findall(java))
    errors.extend("Java 키 누락 " + k for k in sorted(declared - known - set(meta["internal"])))
    print(f"UI {len(ui_keys)}, Java 리터럴 {len(declared)}, 에이전트 {len(agent_keys)}")
    return errors


def check_snapshot(payload, rows):
    """Compare only public metadata. Do not emit values or assume optional plugins exist."""
    known = {r["key"]: r for r in rows if "scope" in r}
    data = payload.get("listconfigurationsresponse", payload)
    snapshot = data.get("configuration", data.get("settings"))
    if not isinstance(snapshot, list) or not snapshot:
        raise ValueError("설정 메타데이터 목록이 필요합니다.")
    if data.get("count", len(snapshot)) > len(snapshot):
        raise ValueError("페이지를 모두 수집한 설정 목록이 필요합니다.")
    errors = []
    for setting in snapshot:
        key = setting["name"]
        row = known.get(key)
        if not row:
            errors.append("미분류 설정 " + key)
            continue
        if "isdynamic" in setting and row["dynamic"] is not None:
            if setting["isdynamic"] != row["dynamic"]:
                errors.append("동적 적용 차이 " + key)
        default = row["default"]
        if "defaultvalue" in setting and default.isascii() and setting["defaultvalue"] is not None:
            if str(setting["defaultvalue"]).lower() != default.lower():
                errors.append("기본값 차이 " + key)
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cloud", type=Path)
    parser.add_argument("--ref")
    parser.add_argument("--snapshot", type=Path)
    args = parser.parse_args()
    if not args.cloud and not args.snapshot:
        parser.error("--cloud 또는 --snapshot을 지정하세요.")
    meta, rows = read_catalog()
    errors = []
    if args.cloud:
        errors.extend(check_source(args.cloud, args.ref or meta["europa"], meta, rows))
    if args.snapshot:
        errors.extend(check_snapshot(json.loads(args.snapshot.read_text(encoding="utf-8")), rows))
    for msg in errors:
        print(msg)
    print(f"점검 결과 확인할 항목 {len(errors)}개")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
