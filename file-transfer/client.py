"""File transfer client. Run on any other device:  python client.py <server address>"""
import argparse
import csv
import socket
import time
from datetime import datetime
from pathlib import Path

from protocol import (MAX_FILE, PORT, ProtocolError, check_name, file_hash, parse_header, progress_bar, recv_file,
                      recv_line, send_file, send_line)

HERE = Path(__file__).parent
HELP = """Commands:
  list               show the files on the server
  upload <path>      send a file to the server
  download <name>    get a file from the server
  help               show this list
  quit               leave"""


def expect(sock, word):
    """Read the server's answer. Return the text after `word`, or raise the server's error message."""
    first, _, rest = recv_line(sock).partition(" ")
    if first == "ERROR":
        raise ProtocolError(f"Server refused: {rest}")
    if first != word:
        raise ConnectionError("unexpected answer, is this the right server?")
    return rest


def record(args, direction, name, size, seconds):
    """Add one line to transfers.csv, used for the measurements table in the report."""
    path, speed = HERE / "transfers.csv", size * 8 / 1_000_000 / max(seconds, 0.001)
    new = not path.exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["time", "condition", "direction", "file", "bytes", "seconds", "mbit_per_s"])
        w.writerow([f"{datetime.now():%Y-%m-%d %H:%M:%S}", args.condition, direction, name, size, f"{seconds:.3f}", f"{speed:.1f}"])
    print(f"Time {seconds:.2f} s, speed {speed:.1f} Mbit/s")


def list_files(sock):
    send_line(sock, "LIST")
    count = int(expect(sock, "FILES"))
    if not count:
        print("The server has no files yet.")
    for _ in range(count):
        size, _, name = recv_line(sock).partition(" ")
        print(f"{int(size):>12,} bytes  {name}")


def upload(sock, text, args):
    path = Path(text.strip("\"'")).expanduser()
    if not path.is_file():
        print(f"File not found on this device: {path}")
        return
    size, name = path.stat().st_size, check_name(path.name)
    if size > MAX_FILE:
        print(f"This file is larger than {MAX_FILE // 1024 // 1024} MB.")
        return
    try:
        sha = file_hash(path)
    except OSError as e:
        print(f"Cannot read this file: {e.strerror}")
        return
    send_line(sock, f"UPLOAD {size} {sha} {name}")
    expect(sock, "READY")
    start = time.perf_counter()
    send_file(sock, path, size, progress_bar("Uploading"))
    print("Upload complete:", expect(sock, "OK"))       # the server answers after it has checked the hash
    record(args, "upload", name, size, time.perf_counter() - start)


def download(sock, name, args):
    send_line(sock, f"DOWNLOAD {check_name(name)}")
    size, sha, name = parse_header(expect(sock, "FILE"))
    folder = HERE / "downloads"
    folder.mkdir(exist_ok=True)
    target, n = folder / name, 1
    while target.exists():                              # never overwrite: report.txt, report (1).txt, ...
        target, n = folder / f"{Path(name).stem} ({n}){Path(name).suffix}", n + 1
    part = target.with_name(target.name + ".part")
    start = time.perf_counter()
    try:
        received_sha = recv_file(sock, part, size, progress_bar("Downloading"))
        seconds = time.perf_counter() - start
        if received_sha != sha:
            print("SHA-256 does NOT match. The damaged file was deleted, please try again.")
            return
        part.rename(target)
    finally:
        part.unlink(missing_ok=True)
    print(f"Download complete: SHA-256 matches. Saved as {target}")
    record(args, "download", name, size, seconds)


def session(sock, args):
    """Read commands from the user until they quit."""
    send_line(sock, f"HELLO {args.name}")
    expect(sock, "OK")
    print(f"Connected to {args.server} port {args.port}.\n{HELP}")
    while True:
        command, _, rest = input("\n> ").strip().partition(" ")
        command, rest = command.lower(), rest.strip()
        try:
            if command == "list":
                list_files(sock)
            elif command in ("upload", "download") and not rest:
                print(f"Write the file after the command, for example: {command} report.txt")
            elif command == "upload":
                upload(sock, rest, args)
            elif command == "download":
                download(sock, rest, args)
            elif command == "help":
                print(HELP)
            elif command == "quit":
                send_line(sock, "QUIT")
                expect(sock, "OK")
                return
            elif command:
                print("Unknown command. Type help to see the commands.")
        except ProtocolError as e:                      # a refused request, the connection is still good
            print(e)


def main():
    a = argparse.ArgumentParser(description="Healthcare file transfer client")
    a.add_argument("server", nargs="?", help="address of the server device")
    a.add_argument("--port", type=int, default=PORT)
    a.add_argument("--name", help="your name or department")
    a.add_argument("--condition", default="", help='network used, saved with each result, for example "home wifi"')
    a = a.parse_args()
    try:
        a.server = a.server or input("Server address: ").strip()
        if not a.server:
            raise SystemExit("A server address is needed, for example: python client.py 192.168.1.10")
        a.name = " ".join((a.name or input("Your name or department: ")).split())[:30] or "Guest"
        while True:
            try:
                with socket.create_connection((a.server, a.port), timeout=5) as sock:
                    sock.settimeout(60)
                    session(sock, a)
                print("Goodbye.")
                return
            except ConnectionRefusedError:
                print(f"Cannot connect: no server is running on {a.server} port {a.port}.")
            except socket.gaierror:
                print(f"Cannot connect: '{a.server}' is not a valid address.")
            except TimeoutError:
                print(f"No answer from {a.server}. Check the address, the Wi-Fi and the server's firewall.")
            except (OSError, ProtocolError, ValueError, OverflowError) as e:
                print(f"\nConnection lost: {e}")
            if input("Try again? (y/n): ").strip().lower() != "y":
                return
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye.")


if __name__ == "__main__":
    main()
