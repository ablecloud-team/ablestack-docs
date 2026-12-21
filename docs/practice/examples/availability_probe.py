"""Sample both trial HTTP endpoints from a workstation outside the failed host."""
import argparse
import csv
import datetime
import http.client
import json
import threading
import time
from urllib.parse import urlsplit


def monitor(name, url, rows, lock, stop, start, writer):
    target = urlsplit(url)
    due = time.monotonic()
    while not stop.is_set():
        now = time.monotonic()
        stamp = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds")
        conn = http.client.HTTPConnection(target.hostname, target.port, timeout=0.4)
        ok, boot, seq, record, result = False, "", "", "", ""
        try:
            conn.request("GET", target.path)
            response = conn.getresponse()
            result = str(response.status)
            data = json.loads(response.read())
            boot, seq, record = data["boot"], data["seq"], data["record"]
            ok = response.status == 200 and data["name"] == name and record == "approved-83"
        except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError) as exc:
            result = type(exc).__name__
        finally:
            conn.close()
        row = (stamp, name, round(now-start, 3), round(time.monotonic()-start, 3),
               int(ok), result, boot, seq, record)
        with lock:
            rows.append(row)
            writer.writerow(row)
        due = max(due + 0.5, time.monotonic())
        stop.wait(max(0, due - time.monotonic()))


def summary(rows, name):
    records = [r for r in rows if r[1] == name]
    print(name, "samples", len(records), "failed", sum(not int(r[4]) for r in records))
    for i in range(1, len(records)-3):
        if int(records[i-1][4]) and all(not int(r[4]) for r in records[i:i+4]):
            good = records[i-1]
            print("last OK", good[0], "first failure", records[i][0])
            for j in range(i+1, len(records)-2):
                if all(int(r[4]) for r in records[j:j+3]):
                    recovered = records[j]
                    print("first of 3 OK", recovered[0], "gap (s)",
                          round(float(recovered[3])-float(good[3]), 3))
                    print("boot", good[6], "->", recovered[6])
                    print("sequence", good[7], "->", recovered[7])
                    print("record", good[8], "->", recovered[8])
                    break
            else:
                print("recovery not confirmed")


def run_probe(endpoints, output, rows, stop, start):
    with open(output, "x", newline="", buffering=1) as fp:
        writer = csv.writer(fp)
        writer.writerow(["utc", "name", "start_s", "end_s", "ok", "status",
                         "boot_id", "seq", "record"])
        lock = threading.Lock()
        threads = [threading.Thread(target=monitor,
                   args=(name, url, rows, lock, stop, start, writer))
                   for name, url in endpoints.items()]
        for thread in threads:
            thread.start()
        try:
            while not stop.wait(1):
                if not all(thread.is_alive() for thread in threads):
                    raise RuntimeError("monitor stopped")
        except KeyboardInterrupt:
            stop.set()
        finally:
            stop.set()
            for thread in threads:
                thread.join()
    for name in endpoints:
        summary(rows, name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("ha")
    parser.add_argument("ft")
    parser.add_argument("output")
    args = parser.parse_args()
    run_probe({"lab-ha": args.ha, "lab-ft": args.ft}, args.output,
              [], threading.Event(), time.monotonic())
