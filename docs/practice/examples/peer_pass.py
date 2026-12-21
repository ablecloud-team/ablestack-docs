#!/usr/bin/python3
"""Root-only, volatile, one-peer password helper for the disposable lab."""
import getpass
import os
import resource
import socket
import struct
import sys

address = b"\0lab-peer-ipmi"
if os.geteuid() != 0:
    raise SystemExit("Run as root")
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
with socket.socket(socket.AF_UNIX) as sock:
    if sys.argv[1:] == ["serve"]:
        sock.bind(address)
        secret = getpass.getpass("Peer vBMC password: ") if sys.stdin.isatty() else sys.stdin.readline().rstrip("\n")
        if not secret:
            raise SystemExit("Password required")
        sock.listen(4)
        while True:
            conn, _ = sock.accept()
            with conn:
                _, uid, _ = struct.unpack("3i", conn.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, 12))
                if uid == 0:
                    try:
                        conn.sendall(secret.encode() + b"\n")
                    except OSError:
                        pass
    elif not sys.argv[1:]:
        sock.connect(address)
        with sock.makefile("rb") as src:
            _, uid, _ = struct.unpack("3i", sock.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, 12))
            if uid != 0:
                raise SystemExit("Invalid server")
            sys.stdout.buffer.write(src.readline())
    else:
        raise SystemExit("Expected serve or no arguments")
