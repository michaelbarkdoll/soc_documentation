"""Hand a service its runtime credentials once, through a private socket.

The startup process and the sender run as UID 10001. The socket lives in a
container-private tmpfs. No credential is a file, argument, build input or
Compose variable. Host administrators can still inspect a running process.
"""
import json
import os
import pathlib
import socket
import sys
import time

PATH = pathlib.Path('/tmp/boot/s06.sock')


def send():
    for _ in range(100):
        if PATH.exists():
            break
        time.sleep(.05)
    with socket.socket(socket.AF_UNIX) as peer:
        peer.settimeout(8)
        peer.connect(str(PATH))
        peer.sendall(sys.stdin.buffer.read(8192))


def start(role):
    if os.getuid() != 10001 or role not in {'client', 'proxy'}:
        raise SystemExit(2)
    os.umask(0o077)
    PATH.parent.mkdir(mode=0o700, exist_ok=True)
    PATH.unlink(missing_ok=True)
    with socket.socket(socket.AF_UNIX) as server:
        server.settimeout(120)
        server.bind(str(PATH))
        server.listen(1)
        peer, _ = server.accept()
        with peer, peer.makefile('rb') as stream:
            peer.settimeout(10)
            credentials = json.loads(stream.read(8192))
    PATH.unlink()
    if set(credentials) != {'SIU_AI_KEY', 'S06_TOKEN'}:
        raise SystemExit(2)
    os.environ.update(credentials)
    # Quiet the service processes. Health and probes return redacted fields.
    with open(os.devnull, 'wb') as null:
        for fd in (1, 2):
            os.dup2(null.fileno(), fd)
    if role == 'client':
        os.execl(sys.executable, sys.executable, '-B', 'lab.py', '02', '--health-server')
    os.execvp('litellm', ['litellm', '--config', '/app/proxy.yaml', '--host', '127.0.0.1',
                          '--port', '18633', '--num_workers', '1'])


if __name__ == '__main__':
    if sys.argv[1] == 'send':
        send()
    else:
        start(sys.argv[1])
