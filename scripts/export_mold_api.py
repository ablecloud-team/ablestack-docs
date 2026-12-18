"""Build the offline Mold command index from a pinned Git object.

Run with Python 3.12, tree-sitter and tree-sitter-java. These dependencies
are needed only when refreshing the catalog, never by MkDocs or the browser.
"""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
import subprocess

import tree_sitter_java
from tree_sitter import Language, Parser

REV = "60095593223996f0c7c0981a60bbf135934868c9"
EXCLUDE = ("/solidfire-intg-test/", "/simulator/", "/desktop-service/")
PARSER = Parser(Language(tree_sitter_java.language()))


def files(repo, ref):
    git = ["git", "-C", str(repo)]
    paths = subprocess.check_output(git + ["ls-tree", "-r", "--name-only", ref]).decode().splitlines()
    with subprocess.Popen(git + ["cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as proc:
        for path in paths:
            if "/src/main/java/" not in path or not path.endswith(".java"):
                continue
            proc.stdin.write(f"{ref}:{path}\n".encode())
            proc.stdin.flush()
            size = int(proc.stdout.readline().split()[-1])
            body = proc.stdout.read(size)
            assert proc.stdout.read(1) == b"\n"
            yield path, body


def raw(node):
    return node.text.decode("utf8") if node else ""


def attr(node, name):
    return node.child_by_field_name(name)


def annotations(node):
    mods = next((n for n in node.children if n.type == "modifiers"), None)
    result = {}
    for tag in mods.named_children if mods else []:
        if tag.type not in ("annotation", "marker_annotation"):
            continue
        args = attr(tag, "arguments")
        pairs = {}
        for arg in args.named_children if args else []:
            if arg.type == "element_value_pair":
                pairs[raw(attr(arg, "key"))] = raw(attr(arg, "value"))
            else:
                pairs["value"] = raw(arg)
        pairs["line"] = tag.start_point.row + 1
        result[raw(attr(tag, "name")).split(".")[-1]] = pairs
    return result


def parse_classes(body, path, types):
    def visit(node):
        name = raw(attr(node, "name"))
        sup = raw(attr(node, "superclass")).removeprefix("extends ").split("<")[0].split(".")[-1]
        fields = []
        for entry in attr(node, "body").named_children:
            if entry.type == "class_declaration":
                visit(entry)
            elif entry.type == "field_declaration":
                tags = annotations(entry)
                if "Parameter" in tags or "SerializedName" in tags:
                    fields.append((tags, raw(attr(entry, "type"))))
        types[name].append((path, sup, annotations(node), fields))

    for node in PARSER.parse(body).root_node.named_children:
        if node.type == "class_declaration":
            visit(node)


def collect(repo, ref):
    types, constants = defaultdict(list), defaultdict(set)
    for path, body in files(repo, ref):
        if b"String " in body and ("api/" in path or "Constants" in path or "KubernetesNodeComputeOffering" in path):
            for key, value in re.findall(rb'\bString\s+(\w+)\s*=\s*"([^"\n]*)"\s*;', body):
                for prefix in ("", Path(path).stem + "."):
                    constants[prefix + key.decode()].add(value.decode())
        if (any(s in body for s in (b"@APICommand", b"@Parameter", b"@SerializedName"))
                or (b"extends" in body and ("Cmd" in path or "Response" in path))):
            parse_classes(body, path, types)
    return types, constants


def describe(value):
    return "".join(re.findall(r'"((?:\\.|[^"\\])*)"', value)).replace(r'\"', '"').strip()


def roles(tag):
    return re.findall(r"RoleType\.(\w+)", tag.get("authorized", ""))


def build(repo, ref):
    types, constants = collect(repo, ref)
    commands, responses = defaultdict(list), {}
    failures = set()

    def resolve(token, path):
        token = re.sub(r"[()\s]", "", token) if not token.startswith('"') else token
        if token.startswith('"'):
            return describe(token)
        for name in (Path(path).stem + "." + token.split(".")[-1], token, token.split(".")[-1]):
            if len(constants[name]) == 1:
                return next(iter(constants[name]))
        failures.add(token)
        return token

    def ancestry(name, path):
        seen = set()
        while name in types and name not in seen:
            seen.add(name)
            src, parent, _, fields = max(types[name], key=lambda t: (
                t[0] == path, "/api/" in t[0], "/command/" in t[0], t[0].startswith("api/")))
            yield name, src, fields
            name = parent

    for cls, variants in types.items():
        for path, _, tags, _ in variants:
            tag = tags.get("APICommand")
            if not tag or tag.get("includeInApiDoc") == "false" or any(skip in path for skip in EXCLUDE):
                continue
            name = resolve(tag["name"], path)
            chain = list(ancestry(cls, path))
            params = {}
            for base, src, fields in chain:
                if base in ("BaseCmd", "BaseAsyncCmd", "BaseAsyncCreateCmd"):
                    break
                for attrs, _ in fields:
                    p = attrs.get("Parameter")
                    if not p or "false" in (p.get("expose"), p.get("includeInApiDoc")):
                        continue
                    key = resolve(p["name"], src)
                    kind = p.get("type", "OBJECT").split(".")[-1].lower()
                    if kind == "list":
                        kind += "<" + p.get("collectionType", "OBJECT").split(".")[-1].lower() + ">"
                    params.setdefault(key, [kind, p.get("required") == "true", describe(p.get("description", "")), roles(p)])
            obj = tag.get("responseObject", "").removesuffix(".class").split(".")[-1]
            if obj not in responses:
                out = {}
                for _, src, fields in ancestry(obj, path):
                    for attrs, typ in fields:
                        if "SerializedName" in attrs:
                            key = resolve(attrs["SerializedName"]["value"], src)
                            out.setdefault(key, [typ, describe(attrs.get("Param", {}).get("description", ""))])
                responses[obj] = out
            method = describe(tag.get("httpMethod", "")) or (
                "GET" if re.fullmatch(r"(get|list|query|find)\w+", name.lower()) else "POST")
            folder = path.split("/")
            group = folder[2] if folder[0] == "plugins" and folder[2] != "src" else folder[-2]
            commands[name].append(dict(
                path=path, line=tag["line"], group=group, roles=roles(tag),
                description=describe(tag.get("description", "")), method=method, response=obj,
                asynchronous=any(x[0] in ("BaseAsyncCmd", "BaseAsyncCreateCmd") for x in chain),
                deprecated="Deprecated" in tags, params=params))
    if failures:
        raise ValueError(f"Unresolved constants: {sorted(failures)}")
    return {"commit": ref, "commands": commands, "responses": responses}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("--ref", default=REV)
    parser.add_argument("--discovery", type=Path, help="Optional listApis JSON response from the test installation")
    parser.add_argument("--out", type=Path, default=Path("docs/api-guide/catalog.json"))
    args = parser.parse_args()
    result = build(args.repo, args.ref)
    print(len(result["commands"]), "commands,", len(result["responses"]), "response classes")
    if args.discovery:
        discovery = json.loads(args.discovery.read_text(encoding="utf-8"))
        for api in discovery.get("listapisresponse", discovery)["api"]:
            variants = result["commands"].get(api["name"])
            if not variants:
                continue
            available = {p["name"] for p in api.get("params", [])}
            outputs = {p["name"] for p in api.get("response", []) if "name" in p}
            union = set().union(*(v["params"] for v in variants))
            fields = set().union(*(result["responses"][v["response"]] for v in variants))
            if not available <= union or not outputs <= fields:
                raise ValueError(f"Source and server field names differ for {api['name']}")
            for v in variants:
                if v["asynchronous"] != api["isasync"] or v["method"] != api["httprequesttype"]:
                    raise ValueError(f"Source and server invocation differ for {api['name']}")
                v["observed"] = True
                v["extraParams"] = sorted(set(v["params"]) - available)
                v["extraFields"] = sorted(set(result["responses"][v["response"]]) - outputs)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    # Keep one command or response per line so version changes remain reviewable.
    def section(data):
        return "{\n" + ",\n".join(json.dumps(k) + ":" + json.dumps(
            v, sort_keys=True, ensure_ascii=False, separators=(",", ":")
        ) for k, v in sorted(data.items())) + "\n}"
    args.out.write_text('{"commit":' + json.dumps(args.ref) + ',"commands":' +
                        section(result["commands"]) + ',"responses":' + section(result["responses"]) +
                        "}\n", encoding="utf-8", newline="\n")
