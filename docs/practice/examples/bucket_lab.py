"""06.2 전용 빈 시험 버킷에서 실행하는 검증 프로그램."""
import hashlib
import os
from pathlib import Path
import sys
import tempfile

import boto3
from botocore.config import Config
from botocore.exceptions import ClientError

MIB = 1024 ** 2
PREFIX = "releases/europa/"
SAMPLES = {
    "check.txt": b"Europa 4.10\n",
    "release.bin": bytes(range(256)) * (4 * MIB // 256),
}


def prepare():
    for name, data in SAMPLES.items():
        with Path(name).open("xb") as out:
            out.write(data)
        print(name, len(data), hashlib.sha256(data).hexdigest())


def client():
    return boto3.client(
        "s3", region_name="us-east-1", endpoint_url=os.environ["S3_ENDPOINT"],
        config=Config(s3={"addressing_style": "path"}, read_timeout=180,
                      retries={"total_max_attempts": 1},
                      request_checksum_calculation="when_required"),
    )


def objects(s3, bucket):
    pages = s3.get_paginator("list_objects_v2").paginate(Bucket=bucket)
    return {obj["Key"]: obj["Size"] for page in pages for obj in page.get("Contents", [])}


def upload(s3, bucket):
    names = objects(s3, bucket)
    if any(k not in ("releases/", PREFIX) or v != 0 for k, v in names.items()):
        raise SystemExit("Use a new bucket. No files written.")
    for name, expected in SAMPLES.items():
        if Path(name).read_bytes() != expected:
            raise SystemExit("Check local file: " + name)
    for name in SAMPLES:
        key = PREFIX + name
        mime = "text/plain" if name.endswith(".txt") else "application/octet-stream"
        s3.put_object(Bucket=bucket, Key=key, Body=Path(name).read_bytes(), ContentType=mime)
        print("STORED", key)


def verify(s3, bucket):
    for name, expected in SAMPLES.items():
        key = PREFIX + name
        body = s3.get_object(Bucket=bucket, Key=key)["Body"]
        try:
            data = body.read(len(expected) + 1)
        finally:
            body.close()
        if data != expected or data != Path(name).read_bytes():
            raise SystemExit("Mismatch: " + key)
        print("MATCH", key, len(data))
        print(hashlib.sha256(data).hexdigest())


def verify_all(s3, bucket):
    """Stream the four expected files and compare with locally derived hashes."""
    expected = {PREFIX + name: len(data) for name, data in SAMPLES.items()}
    expected.update({"quota/fill.bin": 1019 * MIB, "quota/probe.bin": 2 * MIB})
    sizes = objects(s3, bucket)
    for folder in ("releases/", PREFIX, "quota/"):
        if sizes.get(folder) == 0:
            del sizes[folder]
    if sizes != expected:
        raise SystemExit("Check file keys and sizes before verification.")
    zeros = bytes(MIB)
    for key, size in expected.items():
        if key.startswith(PREFIX):
            reference = hashlib.sha256(SAMPLES[key[len(PREFIX):]])
        else:
            reference = hashlib.sha256()
            for _ in range(size // MIB):
                reference.update(zeros)
        response = s3.get_object(Bucket=bucket, Key=key)
        actual = hashlib.sha256()
        received = 0
        stream = response["Body"]
        try:
            for chunk in iter(lambda: stream.read(MIB), b""):
                received += len(chunk)
                actual.update(chunk)
        finally:
            stream.close()
        status = response["ResponseMetadata"]["HTTPStatusCode"]
        if status != 200 or received != size or actual.digest() != reference.digest():
            raise SystemExit("Mismatch: " + key)
        print("MATCH", key, status, received)
        print(actual.hexdigest(), flush=True)


def put_test(s3, bucket, action):
    sizes = objects(s3, bucket)
    expected = {PREFIX + k: len(v) for k, v in SAMPLES.items()}
    fill = "quota/fill.bin"
    probe = "quota/probe.bin"
    if action == "probe":
        expected[fill] = 1019 * MIB
    # 폴더 표시용 오브젝트가 있으면 0바이트인지 확인합니다.
    for key in ("releases/", PREFIX, "quota/"):
        if sizes.get(key) == 0:
            del sizes[key]
    if sizes != expected:
        raise SystemExit("Unexpected bucket contents. Stop before writing.")
    key, size = (fill, 1019 * MIB) if action == "fill" else (probe, 2 * MIB)
    print("PUT", key, size, flush=True)
    try:
        with tempfile.TemporaryFile() as data:
            data.truncate(size)
            data.seek(0)
            s3.put_object(Bucket=bucket, Key=key, Body=data, ContentLength=size)
    except ClientError as exc:
        print("HTTP", exc.response["ResponseMetadata"]["HTTPStatusCode"],
              exc.response["Error"]["Code"])
        print("key exists:", key in objects(s3, bucket))
        sys.exit(1)
    if s3.head_object(Bucket=bucket, Key=key)["ContentLength"] != size:
        raise SystemExit("Size mismatch")
    print("STORED", key, size)


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("prepare", "upload", "verify", "verify-all", "list", "fill", "probe"):
        raise SystemExit("Usage: python bucket_lab.py prepare|upload|verify|verify-all|list|fill|probe")
    action = sys.argv[1]
    if action == "prepare":
        prepare()
        return
    bucket = os.environ["S3_BUCKET"]
    s3 = client()
    if action == "upload":
        upload(s3, bucket)
    elif action == "verify":
        verify(s3, bucket)
    elif action == "verify-all":
        verify_all(s3, bucket)
    elif action == "list":
        sizes = objects(s3, bucket)
        for key, size in sorted(sizes.items()):
            print(size, key)
        print("TOTAL", sum(sizes.values()), "bytes")
    else:
        if input("Confirm dedicated test bucket: ").strip() != bucket:
            raise SystemExit("Cancelled")
        put_test(s3, bucket, action)


if __name__ == "__main__":
    main()
