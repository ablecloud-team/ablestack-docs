"""Check three synthetic Korean help-desk requests and reject invalid input."""
import argparse
import collections
import json
import math
import statistics
import time
import urllib.error
import urllib.request

CASES = [
    ("로그인 암호를 변경하고 싶어요", "account"),
    ("가상머신 디스크에 여유 공간이 없습니다", "storage"),
    ("사무실 인터넷 연결이 자꾸 끊겨요", "network"),
]


def send(url, text):
    req = urllib.request.Request(url + "/route",
                                 data=json.dumps({"text": text}).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as response:
        return json.load(response)


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("url")
    cli.add_argument("--rounds", type=int, default=100)
    args = cli.parse_args()
    if args.rounds < 1:
        cli.error("rounds must be positive")
    times = []
    routes = collections.Counter()
    for _ in range(args.rounds):
        for text, expected in CASES:
            start = time.perf_counter()
            result = send(args.url, text)
            times.append(1000 * (time.perf_counter() - start))
            if result["route"] != expected:
                raise RuntimeError(f"Expected {expected}, got {result['route']}")
            routes[expected] += 1
    print("HTTP 200, expected route:", len(times), dict(routes))
    print("Client latency (ms): median %.2f, p95 %.2f, max %.2f" %
          (statistics.median(times), sorted(times)[math.ceil(len(times) * .95) - 1], max(times)))
    for text in ["", "x" * 201]:
        try:
            send(args.url, text)
        except urllib.error.HTTPError as error:
            if error.code != 400:
                raise
            print("Invalid length", len(text), "HTTP", error.code)
        else:
            raise RuntimeError("Invalid request accepted")
    with urllib.request.urlopen(args.url + "/health", timeout=10) as response:
        print(json.load(response))


if __name__ == "__main__":
    main()
