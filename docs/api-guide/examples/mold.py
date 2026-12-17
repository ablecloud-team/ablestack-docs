"""Mold Europa 읽기 전용 예제. Python 3.10 이상, 외부 패키지 불필요."""
import argparse
import base64
import hashlib
import hmac
import http.client
import json
import os
import ssl
import time
from datetime import datetime, timedelta, timezone
from urllib.parse import quote, urlencode, urlsplit


def sign(params, secret):
    pairs = []
    for name, value in sorted(params.items()):
        encoded = quote(value, safe="*").replace("~", "%7E")
        pairs.append(f"{name}={encoded}")
    message = "&".join(pairs).lower().encode("utf-8")
    digest = hmac.digest(secret.encode("utf-8"), message, hashlib.sha256)
    return base64.b64encode(digest).decode("ascii")


def query(command, **args):
    if not command.startswith(("list", "get", "query", "find")):
        raise ValueError("이 예제는 조회 명령만 처리합니다.")
    return _request(command, args)


def _request(command, args):
    if set(k.lower() for k in args) & {
        "command", "apikey", "response", "signature", "signatureversion", "expires"
    }:
        raise ValueError("인증 필드는 직접 지정하지 마세요.")
    url = urlsplit(os.environ["MOLD_ENDPOINT"])
    if (url.scheme != "https" or not url.hostname or url.username is not None
            or url.query or url.fragment or not url.path.endswith("/client/api")):
        raise ValueError("MOLD_ENDPOINT 주소를 확인하세요.")
    expires = datetime.now(timezone.utc) + timedelta(minutes=5)
    params = dict(args, command=command, apikey=os.environ["MOLD_KEY"],
                  response="json", signatureversion="3",
                  expires=expires.strftime("%Y-%m-%dT%H:%M:%SZ"))
    params["signature"] = sign(params, os.environ["MOLD_SECRET"])
    context = ssl.create_default_context(cafile=os.getenv("MOLD_VERIFY") or None)
    conn = http.client.HTTPSConnection(url.hostname, url.port, timeout=30, context=context)
    try:
        conn.request("POST", url.path, urlencode(params),
                     {"Content-Type": "application/x-www-form-urlencoded"})
        response = conn.getresponse()
        if response.status != 200:
            raise RuntimeError(f"{command} HTTP {response.status}")
        data = json.load(response)
        if "errorresponse" in data or len(data) != 1:
            raise RuntimeError(f"{command} 응답 형식을 확인하세요.")
        return next(iter(data.values()))
    finally:
        conn.close()


def inventory(zone):
    seen = set()
    for page in range(1, 10001):
        data = query("listVirtualMachines", zoneid=zone, page=str(page), pagesize="50")
        items = data.get("virtualmachine", [])
        if not items:
            return
        before = len(seen)
        for vm in items:
            if vm["id"] not in seen:
                print(vm["id"], vm["name"], vm["state"])
                seen.add(vm["id"])
        if len(seen) == before:
            raise RuntimeError("페이지가 반복됩니다. 조회 조건을 확인하세요.")
        if "count" in data and len(seen) >= int(data["count"]):
            return
    raise RuntimeError("범위를 줄여 다시 조회하세요.")


def wait_job(job_id, seconds=180):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        data = query("queryAsyncJobResult", jobid=job_id)
        state = int(data["jobstatus"])
        if state == 1:
            return data["jobresult"]
        if state != 0:
            raise RuntimeError(f"작업 실패 {job_id}, 결과 코드 {data.get('jobresultcode')}")
        time.sleep(3)
    raise TimeoutError(f"작업 진행 여부를 다시 확인하세요. {job_id}")


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("command")
    cli.add_argument("params", nargs="*")
    args = cli.parse_args()
    try:
        if args.command == "inventory":
            inventory(os.environ["MOLD_ZONE_ID"])
        elif args.command == "wait":
            if len(args.params) != 1:
                cli.error("작업 UUID 한 개를 입력하세요.")
            result = wait_job(args.params[0])
            print("완료", sorted(result))
        else:
            response = query(args.command, **dict(arg.split("=", 1) for arg in args.params))
            print(json.dumps(response, indent=2, ensure_ascii=False))
    except KeyError as exc:
        cli.exit(1, f"필수 변수 또는 응답 필드 누락 {exc}\n")
    except (ValueError, RuntimeError, OSError, http.client.HTTPException) as exc:
        cli.exit(1, f"{exc}\n")
