"""RAC lab client. Run once against a new, empty RAC_PROBE table."""
import argparse
import csv
import getpass
import time
from datetime import datetime, timezone
from pathlib import Path

import oracledb


def connect(dsn, password):
    conn = oracledb.connect(user="rac_probe", password=password, dsn=dsn,
                            tcp_connect_timeout=2, retry_count=0)
    conn.call_timeout = 2500
    return conn


def audit(conn):
    sql = "select id, amount from rac_probe order by id"
    return list(conn.cursor().execute(sql))


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("dsn", help="SCAN or node host:port/service")
    cli.add_argument("log", type=Path)
    cli.add_argument("--read-only", action="store_true")
    cli.add_argument("--audit", action="store_true")
    cli.add_argument("--stop-file", type=Path, help="Finish after the next confirmed transaction")
    args = cli.parse_args()
    password = getpass.getpass("RAC_PROBE password: ")
    if args.audit:
        with connect(args.dsn, password) as conn:
            rows = audit(conn)
        with args.log.open(newline="") as f:
            expected = [(int(r["id"]), int(r["amount"])) for r in csv.DictReader(f)
                        if r["status"] in ("COMMIT", "FOUND")]
        if not expected or rows != expected or any(k != i or v != i * 10
                                                    for i, (k, v) in enumerate(rows, 1)):
            raise SystemExit("FAIL: compare IDs, amounts and unresolved commits")
        print("PASS rows", len(rows), "sum", sum(v for _, v in rows),
              "first", rows[0][0], "last", rows[-1][0], "marker -1 absent")
        return

    conn = marker = None
    key = 1
    session = 0
    with args.log.open("x", newline="", buffering=1) as f:
        out = csv.writer(f)
        out.writerow(["utc", "elapsed", "session", "instance", "status", "id", "amount"])
        start = time.monotonic()
        while True:
            instance = "-"
            try:
                if conn is None:
                    conn = connect(args.dsn, password)
                    session += 1
                cur = conn.cursor()
                instance, = cur.execute(
                    "select sys_context('USERENV','INSTANCE_NAME') from dual").fetchone()
                if args.read_only:
                    status = "READ"
                else:
                    if key == 1 and marker is None:
                        if audit(conn):
                            raise SystemExit("Use an empty test table")
                        marker = connect(args.dsn, password)
                        other = marker.cursor()
                        node, = other.execute(
                            "select sys_context('USERENV','INSTANCE_NAME') from dual").fetchone()
                        if instance != node:
                            raise SystemExit("Both sessions must use the preferred instance")
                        other.execute("insert into rac_probe values (-1,-10)")
                        print("Uncommitted marker on", node, flush=True)
                    row = cur.execute("select amount from rac_probe where id=:1", [key]).fetchone()
                    if row is None:
                        cur.execute("insert into rac_probe values (:1,:2)", [key, key * 10])
                        conn.commit()
                        status = "COMMIT"
                    elif row == (key * 10,):
                        status = "FOUND"
                    else:
                        raise SystemExit("Unexpected amount")
            except KeyboardInterrupt:
                break
            except oracledb.Error as exc:
                status = str(exc).split(":")[0][:16]
                if conn is not None:
                    try:
                        conn.close()
                    except oracledb.Error:
                        pass
                conn = None
            elapsed = round(time.monotonic() - start, 3)
            utc = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
            out.writerow([utc, elapsed, session, instance, status, key, key * 10])
            print(utc, elapsed, session, instance, status, key, flush=True)
            if status in ("COMMIT", "FOUND"):
                key += 1
            if status in ("COMMIT", "FOUND", "READ") and args.stop_file and args.stop_file.exists():
                break
            try:
                time.sleep(1)
            except KeyboardInterrupt:
                break


if __name__ == "__main__":
    main()
