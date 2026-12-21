"""06.4  Run repeat, random, pattern in order. Use check after remount."""
import hashlib
import os
from pathlib import Path
import sys

roots = [Path('/mnt/plain'), Path('/mnt/kvdo')]
mib = 1024 ** 2
files = [f'copy-{i}.bin' for i in range(1, 5)] + ['random.bin', 'pattern.bin']


def check_mounts():
    for p in roots:
        if p.is_symlink() or not p.is_mount():
            raise SystemExit(f'Not a mount point: {p}')
    if len({p.stat().st_dev for p in roots + [Path('/')]}) != 3:
        raise SystemExit('Use two separate test devices, distinct from root')


def verify(count):
    for i, name in enumerate(files[:count]):
        paths = [p / name for p in roots]
        hashes = []
        for path in paths:
            if path.is_symlink() or path.stat().st_size != (64 if i < 4 else 256) * mib:
                raise SystemExit(f'Size or path error: {path}')
            digest = hashlib.sha256()
            with path.open('rb') as src:
                for chunk in iter(lambda: src.read(mib), b''):
                    digest.update(chunk)
            hashes.append(digest.hexdigest())
        if i == 0:
            first = hashes[0]
        if hashes[0] != hashes[1] or (i < 4 and hashes[0] != first):
            raise SystemExit(f'Mismatch: {name}')
        print(name, hashes[0], 'MATCH')
    print(f'{count} files per volume checked')


def write_pair(name, chunks):
    with (roots[0] / name).open('xb') as a, (roots[1] / name).open('xb') as b:
        for block in chunks:
            a.write(block)
            b.write(block)
        for f in (a, b):
            f.flush()
            os.fsync(f.fileno())


if __name__ == '__main__':
    check_mounts()
    stage = sys.argv[1:]
    if stage == ['repeat']:
        data = os.urandom(64 * mib)
        for name in files[:4]:
            write_pair(name, [data])
        count = 4
    elif stage == ['random']:
        verify(4)
        write_pair(files[4], (os.urandom(mib) for _ in range(256)))
        count = 5
    elif stage == ['pattern']:
        verify(5)
        write_pair(files[5], (i.to_bytes(8, 'little') + b'A' * 4088
                              for i in range(65536)))
        count = 6
    elif stage == ['check']:
        count = 6
    else:
        raise SystemExit('python3 kvdo_lab.py repeat|random|pattern|check')
    os.sync()
    verify(count)
