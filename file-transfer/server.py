"""File transfer server. Run on the server device:  python server.py"""
import argparse
import os
import socket
import threading
import uuid
from datetime import datetime
from pathlib import Path

from protocol import (PORT, ProtocolError, check_name, file_hash, parse_header, recv_file, recv_line,
                      send_file, send_line)

IDLE_TIMEOUT = 600                  # seconds a client may stay connected without a command
TRANSFER_TIMEOUT = 30               # seconds without any data during a transfer
save_lock = threading.Lock()        # only one thread at a time may add a finished file


def log(text):
    print(f"{datetime.now():%H:%M:%S}  {text}", flush=True)


def my_address():
    """Address of this device on the network. No packet is sent: connect on UDP only picks the interface."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(("198.51.100.10", 9))
            return s.getsockname()[0]
        except OSError:
            return "unknown, check ipconfig"


def list_files(sock, folder):
    files = sorted(p for p in folder.iterdir() if p.is_file() and not p.name.startswith("."))
    send_line(sock, f"FILES {len(files)}")
    for p in files:
        send_line(sock, f"{p.stat().st_size} {p.name}")


def receive_upload(sock, folder, header, who):
    size, sha, name = parse_header(header)
    if (folder / name).exists():
        raise ProtocolError("a file with this name already exists")
    part = folder / f".{uuid.uuid4().hex}.part"     # hidden until it is complete and checked
    try:
        send_line(sock, "READY")
        sock.settimeout(TRANSFER_TIMEOUT)
        if recv_file(sock, part, size) != sha:
            raise ProtocolError("SHA-256 does not match, the file was not saved")
        with save_lock:
            if (folder / name).exists():            # another client may have finished first
                raise ProtocolError("a file with this name already exists")
            part.rename(folder / name)
    finally:
        part.unlink(missing_ok=True)
    send_line(sock, "OK file saved, SHA-256 matches")
    log(f"{who} uploaded {name} ({size} bytes)")


def send_download(sock, folder, name, who):
    path = folder / check_name(name)
    if not path.is_file():
        raise ProtocolError("file not found")
    size = path.stat().st_size
    send_line(sock, f"FILE {size} {file_hash(path)} {name}")
    sock.settimeout(TRANSFER_TIMEOUT)
    send_file(sock, path, size)
    log(f"{who} downloaded {name} ({size} bytes)")


def handle_client(sock, address, folder):
    """Runs in its own thread, one per client, so a slow or broken client cannot stop the others."""
    who = f"{address[0]}:{address[1]}"
    log(f"{who} connected")
    try:
        with sock:
            while True:
                sock.settimeout(IDLE_TIMEOUT)
                command, _, rest = recv_line(sock).partition(" ")
                try:
                    if command == "HELLO":
                        who = f"{rest[:30]} ({address[0]}:{address[1]})"
                        send_line(sock, "OK welcome")
                        log(f"{who} said hello")
                    elif command == "LIST":
                        list_files(sock, folder)
                    elif command == "UPLOAD":
                        receive_upload(sock, folder, rest, who)
                    elif command == "DOWNLOAD":
                        send_download(sock, folder, rest, who)
                    elif command == "QUIT":
                        send_line(sock, "OK goodbye")
                        break
                    else:
                        raise ProtocolError("unknown command")
                except ProtocolError as e:          # a wrong request: tell the client and carry on
                    log(f"{who} request refused: {e}")
                    send_line(sock, f"ERROR {e}")
        log(f"{who} left")
    except ProtocolError as e:
        log(f"{who} removed: {e}")
    except TimeoutError:
        log(f"{who} removed: no data received in time")
    except OSError as e:                            # includes a client that disconnects suddenly
        log(f"{who} disconnected: {e}")


def main():
    a = argparse.ArgumentParser(description="Healthcare file transfer server")
    a.add_argument("--host", default="0.0.0.0", help="address to listen on (default: every interface)")
    a.add_argument("--port", type=int, default=PORT)
    a.add_argument("--folder", default=Path(__file__).parent / "server_files", type=Path)
    a = a.parse_args()
    a.folder.mkdir(parents=True, exist_ok=True)
    for old in a.folder.glob(".*.part"):            # left over if the server was stopped during an upload
        old.unlink()
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)      # IPv4, TCP
    if os.name != "nt":                             # on Linux and Mac, allow a quick restart on the same port
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    with server:
        try:
            server.bind((a.host, a.port))
            server.listen()
        except (OSError, OverflowError) as e:
            raise SystemExit(f"Cannot use port {a.port}: {e}\nIs another server already running?")
        server.settimeout(1)                        # wake up every second so Ctrl+C works on Windows
        log(f"Server ready on {my_address() if a.host == '0.0.0.0' else a.host} port {a.port}. Press Ctrl+C to stop.")
        try:
            while True:
                try:
                    sock, address = server.accept()
                except TimeoutError:
                    continue
                threading.Thread(target=handle_client, args=(sock, address, a.folder), daemon=True).start()
        except KeyboardInterrupt:
            log("Server stopped")


if __name__ == "__main__":
    main()
