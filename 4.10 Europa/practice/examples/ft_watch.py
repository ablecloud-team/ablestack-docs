"""Measure a dedicated lab-ft HTTP endpoint. No retries or implicit redirects."""
import argparse
import csv
import datetime
import http.client
import json
import math
import time
from collections import Counter
from urllib.parse import urlsplit


def sample(target, timeout):
    conn = http.client.HTTPConnection(target.hostname, target.port, timeout=timeout)
    try:
        conn.request("GET", target.path)
        response = conn.getresponse()
        payload = response.read()
        if response.status != 200:
            return str(response.status), "", "", ""
        body = json.loads(payload)
        if body["name"] != "lab-ft" or body["record"] != "approved-83":
            return "Mismatch", "", "", ""
        return "OK", body["boot"], body["seq"], body["record"]
    except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError) as exc:
        return type(exc).__name__, "", "", ""
    finally:
        conn.close()


def measure(url, path, count=120, timeout=0.4, stop=None):
    target = urlsplit(url)
    if target.scheme != "http" or not target.hostname or target.path != "/health":
        raise ValueError("Expected http://HOST:PORT/health")
    with open(path, "x", newline="", buffering=1) as fp:
        out = csv.writer(fp)
        out.writerow(["utc", "start_s", "end_s", "ms", "result", "boot", "seq", "record"])
        base = due = time.monotonic()
        i = 0
        try:
            while (not count or i < count) and not (stop and stop.is_set()):
                start = time.monotonic()
                stamp = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds")
                result = sample(target, timeout)
                end = time.monotonic()
                out.writerow([stamp, round(start-base, 6), round(end-base, 6),
                              round((end-start)*1000, 3), *result])
                i += 1
                due = max(end, due+0.5)
                time.sleep(max(0, due-time.monotonic()))
        except KeyboardInterrupt:
            pass
    return report(path)


def records(stage):
    with open(stage, newline="") as fp:
        return list(csv.DictReader(fp))


def continuity(path):
    rows = records(path)
    ok = [r for r in rows if r["result"] == "OK"]
    if len(ok) < 2:
        return "Not enough valid replies"
    gap = max(float(b["end_s"])-float(a["end_s"]) for a,b in zip(ok,ok[1:]))
    backward = sum(int(b["seq"]) <= int(a["seq"]) for a,b in zip(ok,ok[1:]))
    return (f"Max gap between OK replies {gap:.3f} s\n"
            f"Sequence reversals or repeats {backward}\n"
            f"First/last result {rows[0]['result']} / {rows[-1]['result']}")


def report(path):
    rows = records(path)
    valid = [r for r in rows if r["result"] == "OK"]
    times = sorted(float(r["ms"]) for r in valid)
    lines = [f"Samples {len(rows)}   OK {len(valid)}   Failed {len(rows)-len(valid)}"]
    if rows:
        lines.append(f'UTC {rows[0]["utc"]} to {rows[-1]["utc"]}')
    if times:
        p95 = times[math.ceil(len(times)*0.95)-1]
        lines.append(f"Successful requests (ms)   min {times[0]:.3f}   p95 {p95:.3f}   max {times[-1]:.3f}")
        lines.append(f'Boot ID  {valid[0]["boot"]}  distinct={len(set(r["boot"] for r in valid))}')
        lines.append(f'Sequence {valid[0]["seq"]} -> {valid[-1]["seq"]}   record {valid[-1]["record"]}')
    if len(valid) < len(rows):
        lines.append(str(dict(Counter(r["result"] for r in rows if r["result"] != "OK"))))
    lines.append(continuity(path))
    return "\n".join(lines)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("url")
    cli.add_argument("csv")
    cli.add_argument("--count", type=int, default=120, help="Use 0 to run until Ctrl+C")
    cli.add_argument("--timeout", type=float, default=0.4)
    args = cli.parse_args()
    if args.count < 0 or not (0 < args.timeout <= 60):
        cli.error("Use a nonnegative count and a 0-60 second timeout")
    print(measure(args.url, args.csv, args.count, args.timeout))
