"""시험 VM의 고정 응답과 부팅 ID를 확인합니다. Ctrl+C로 종료합니다."""
import argparse
from datetime import datetime, timezone
import time
from urllib.request import ProxyHandler, build_opener

parser = argparse.ArgumentParser()
parser.add_argument("url")
parser.add_argument("boot_id")
args = parser.parse_args()
expected = ("maintenance-ok " + args.boot_id + "\n").encode()
http = build_opener(ProxyHandler({}))
print("utc,status,elapsed_ms", flush=True)
try:
    while True:
        stamp = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
        begin = time.monotonic()
        try:
            with http.open(args.url, timeout=3) as response:
                body = response.read(len(expected) + 1)
                ok = response.status == 200 and body == expected
                status = "OK" if ok else "MISMATCH"
        except Exception as exc:
            status = type(exc).__name__
        ms = (time.monotonic() - begin) * 1000
        print(f"{stamp},{status},{ms:.2f}", flush=True)
        time.sleep(0.5)
except KeyboardInterrupt:
    pass
