"""Ubuntu 26.04 전용 시험 볼륨에서만 일반 사용자로 실행합니다."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time

mount = Path("/mnt/lab")
work = mount / "io72"
phases = [("before", 300, 1, 40), ("load", 120, 16, 1500), ("after", 300, 1, 40)]


def check_mount():
    if os.geteuid() == 0 or not mount.is_mount() or mount.resolve() != mount:
        sys.exit("일반 사용자와 /mnt/lab 전용 마운트를 확인하세요.")
    if os.stat(mount).st_dev == os.stat("/").st_dev:
        sys.exit("루트 파일시스템에서는 실행할 수 없습니다.")


def fio(name, *options):
    check_mount()
    subprocess.run([
        "/usr/bin/fio", "--name=" + name, "--filename=io72.bin",
        "--size=512M", "--direct=1", "--ioengine=libaio",
        "--output-format=json", "--output=" + name + ".json", *options
    ], check=True, cwd=work)


def report(name):
    data = json.loads((work / (name + ".json")).read_text())
    job = data["jobs"][0]
    wr = job["write"]
    lat = wr["clat_ns"]
    if job["error"] or not wr["total_ios"]:
        sys.exit("쓰기 오류 또는 표본 부족")
    print(f"{name:7} {wr['total_ios']:8} {wr['iops']:7.1f} "
          f"{wr['bw_bytes']/2**20:7.2f} {lat['mean']/1e6:7.3f} "
          f"{lat['percentile']['95.000000']/1e6:7.3f} "
          f"{lat['percentile']['99.000000']/1e6:7.3f} {job['error']:4}", flush=True)


def run(start):
    check_mount()
    if not 15 <= start - time.time() <= 600:
        sys.exit("15~600초 뒤의 공통 시작 시각을 지정하세요.")
    work.mkdir(mode=0o700, exist_ok=False)
    fio("prepare", "--rw=write", "--bs=1M", "--end_fsync=1")
    if (work / "io72.bin").stat().st_size != 512 * 2**20:
        sys.exit("시험 파일의 크기를 확인하세요.")
    print("Ready", os.uname().nodename, "start (UTC)", time.ctime(start), flush=True)
    for name, duration, depth, rate in phases:
        time.sleep(max(0, start - time.time()))
        now = time.time()
        if now > start + 4:
            sys.exit("시작 시각을 놓쳤습니다. 세 VM의 일정을 다시 맞추세요.")
        print(name, time.strftime("%F %T UTC"), f"epoch={now:.3f}", flush=True)
        fio(name, "--rw=randwrite", "--bs=16k", "--time_based=1",
            "--allow_file_create=0", "--runtime=" + str(duration),
            "--iodepth=" + str(depth), "--rate_iops=" + str(rate))
        report(name)
        start += duration + 5


if __name__ == "__main__":
    os.environ["TZ"] = "UTC"
    time.tzset()
    if len(sys.argv) != 2:
        sys.exit("python3 io72.py START_EPOCH | python3 io72.py report")
    if sys.argv[1] == "report":
        print(os.uname().nodename, " 16 KiB random write, completion latency (ms)")
        print("stage        ios    IOPS   MiB/s    mean     p95     p99  err")
        for phase, *_ in phases:
            report(phase)
    else:
        run(int(sys.argv[1]))
