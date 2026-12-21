"""05.3: one new HTTP connection per sample. Interactive phases, no retries."""
import argparse
import csv
import datetime
import http.client
import math
import threading
import time
from collections import Counter, defaultdict
from urllib.parse import urlsplit

NODES = ("web-01", "web-02", "web-03")
PHASES = ("baseline", "build", "add", "expanded", "remove", "drained",
          "offline", "start", "ready", "return", "restored")
EXPECTED = {"baseline": NODES[:2], "build": NODES[:2], "expanded": NODES,
            "drained": NODES[1:], "offline": NODES[1:], "start": NODES[1:],
            "ready": NODES[1:], "restored": NODES}
HEADER = ("utc", "phase", "status", "node", "error", "ms")


def probe(url):
    conn = http.client.HTTPConnection(url.hostname, url.port, timeout=3)
    try:
        conn.request("GET", "/", headers={"Connection": "close", "Cache-Control": "no-cache"})
        res = conn.getresponse()
        name = res.read(128).decode("ascii", errors="replace").strip()
        if res.status != 200:
            return res.status, "", "http-" + str(res.status)
        if name not in NODES:
            return res.status, "", "unexpected-body"
        return 200, name, ""
    except (OSError, http.client.HTTPException) as exc:
        return 0, "", type(exc).__name__
    finally:
        conn.close()


def report(path):
    phases = defaultdict(list)
    with open(path, newline="", encoding="utf-8") as src:
        for row in csv.DictReader(src):
            phases[row["phase"]].append(row)
    if not phases:
        raise SystemExit("No samples")
    print("phase       total    01    02    03   fail   max-ms   check")
    total = failed = 0
    issues = []
    for phase in PHASES:
        rows = phases.get(phase, [])
        if not rows:
            issues.append(phase)
            continue
        counts = Counter(r["node"] for r in rows if not r["error"] and r["status"] == "200")
        bad = len(rows) - sum(counts.values())
        total += len(rows)
        failed += bad
        peak = max(float(r["ms"]) for r in rows)
        verdict = "OK"
        if bad or (phase in EXPECTED and
                   (set(counts) != set(EXPECTED[phase]) or len(rows) < 12)):
            verdict = "CHECK"
            issues.append(phase)
        values = "".join(f"{counts[n]:6d}" for n in NODES)
        print(f"{phase:11} {len(rows):5}{values} {bad:6} {peak:8.1f}   {verdict}")
    print(f"Samples {total}   Valid {total - failed}   Failures {failed}")
    if issues:
        print("Missing or needs review:", ", ".join(issues))
    return bool(issues)


def watch(url, path, interval):
    stop = threading.Event()
    lock = threading.Lock()
    current = [PHASES[0]]
    results = defaultdict(Counter)

    def worker():
        try:
            while not stop.is_set():
                with lock:
                    phase = current[0]
                start = time.monotonic()
                stamp = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds")
                code, name, error = probe(url)
                elapsed = time.monotonic() - start
                writer.writerow([stamp, phase, code, name, error, f"{elapsed*1000:.1f}"])
                dst.flush()
                with lock:
                    counts = results[phase]
                    counts[name or "fail"] += 1
                    n = sum(counts.values())
                if error or n % 12 == 0:
                    print(stamp, phase, n, code, name or error, flush=True)
                stop.wait(max(0, interval - elapsed))
        finally:
            stop.set()

    with open(path, "x", newline="", encoding="utf-8") as dst:
        writer = csv.writer(dst)
        writer.writerow(HEADER)
        task = threading.Thread(target=worker)
        task.start()
        print("Phase: baseline. Type the next phase, status or stop.", flush=True)
        print(" -> ".join(PHASES), flush=True)
        try:
            while not stop.is_set():
                cmd = input().strip()
                if cmd == "stop":
                    break
                with lock:
                    phase = current[0]
                    i = PHASES.index(phase)
                    if cmd == "status":
                        print(phase, dict(results[phase]), flush=True)
                    elif i + 1 < len(PHASES) and cmd == PHASES[i+1]:
                        current[0] = cmd
                        print("Phase:", cmd, flush=True)
                    else:
                        print("Current:", phase, "Next:", (PHASES + ("stop",))[i+1], flush=True)
        except (KeyboardInterrupt, EOFError):
            pass
        finally:
            stop.set()
            task.join()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--url", help="Authorized lab HTTP endpoint, root path only")
    mode.add_argument("--report", action="store_true")
    parser.add_argument("--log", default="pool.csv")
    parser.add_argument("--interval", type=float, default=0.5)
    args = parser.parse_args()
    if not args.report:
        dest = urlsplit(args.url)
        if dest.scheme != "http" or not dest.hostname or dest.username is not None or dest.path not in ("", "/") or dest.query or dest.fragment:
            parser.error("Use http://host:port/ without credentials")
        if not math.isfinite(args.interval) or args.interval < 0.2 or args.interval > 60:
            parser.error("Choose an interval from 0.2 to 60 seconds")
        watch(dest, args.log, args.interval)
    raise SystemExit(int(report(args.log)))
