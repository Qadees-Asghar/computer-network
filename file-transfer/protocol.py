"""Rules shared by the server and the client: port, message format, file sending and checking."""
import hashlib
import time

X = 39                              # last two digits of the group leader's roll number
PORT = 5000 + X                     # 5039
CHUNK = 64 * 1024                   # bytes read or sent at a time
MAX_LINE = 1024                     # longest text message allowed
MAX_FILE = 500 * 1024 * 1024        # largest file allowed (500 MB)
BAD_CHARACTERS = '<>:"/\\|?*'       # not allowed in Windows file names
RESERVED = {"CON", "PRN", "AUX", "NUL"} | {f"{n}{i}" for n in ("COM", "LPT") for i in range(1, 10)}


class ProtocolError(Exception):
    """The other side sent something that does not follow the protocol."""


def send_line(sock, text):
    """Send one text message. Every message ends with a newline."""
    sock.sendall((text + "\n").encode("utf-8"))


def recv_line(sock):
    """Read one text message, one byte at a time, so we never read into the file bytes after it."""
    data = b""
    while not data.endswith(b"\n"):
        if len(data) >= MAX_LINE:
            raise ProtocolError("message is too long")
        byte = sock.recv(1)
        if not byte:                # recv returns nothing when the other side has closed
            raise ConnectionError("the other side closed the connection")
        data += byte
    try:
        return data.decode("utf-8").rstrip("\r\n")
    except UnicodeDecodeError:
        raise ProtocolError("message is not valid text")


def send_file(sock, path, size, progress=None):
    """Send exactly `size` bytes of the file."""
    sent = 0
    with open(path, "rb") as f:
        while sent < size:
            chunk = f.read(min(CHUNK, size - sent))
            if not chunk:
                raise OSError("the file became shorter while it was being sent")
            sock.sendall(chunk)
            sent += len(chunk)
            if progress:
                progress(sent, size)


def recv_file(sock, path, size, progress=None):
    """Receive exactly `size` bytes into the file. Returns the SHA-256 of what arrived."""
    sha, received = hashlib.sha256(), 0
    with open(path, "wb") as f:
        while received < size:
            chunk = sock.recv(min(CHUNK, size - received))
            if not chunk:
                raise ConnectionError("the connection closed before the whole file arrived")
            f.write(chunk)
            sha.update(chunk)
            received += len(chunk)
            if progress:
                progress(received, size)
    return sha.hexdigest()


def file_hash(path):
    """SHA-256 of a file on this device."""
    sha = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(CHUNK):
            sha.update(chunk)
    return sha.hexdigest()


def parse_header(text):
    """Split '<size> <sha256> <name>' and check each part. The name is last because it may contain spaces."""
    parts = text.split(" ", 2)
    if len(parts) != 3 or not (parts[0].isascii() and parts[0].isdigit()):
        raise ProtocolError("file header must be: size sha256 name")
    size, sha, name = int(parts[0]), parts[1].lower(), parts[2]
    if size > MAX_FILE:
        raise ProtocolError(f"file is larger than {MAX_FILE // 1024 // 1024} MB")
    if len(sha) != 64 or any(c not in "0123456789abcdef" for c in sha):
        raise ProtocolError("SHA-256 value is not valid")
    return size, sha, check_name(name)


def check_name(name):
    """Accept a plain file name only, so nobody can reach files outside the shared folder."""
    bad = (not name or len(name) > 150 or name[0] in ". " or name[-1] in ". "
           or any(c in BAD_CHARACTERS or not c.isprintable() for c in name)
           or name.split(".")[0].strip().upper() in RESERVED)
    if bad:
        raise ProtocolError("file name is not allowed")
    return name


def progress_bar(label):
    """Return a function that draws one line such as: Uploading [#####-----] 50% 25.0/50.0 MB 11.2 MB/s"""
    start, last = time.perf_counter(), -1

    def show(done, total):
        nonlocal last
        percent = done * 100 // total
        if percent != last:
            last = percent
            mb, speed = 1024 * 1024, done / max(time.perf_counter() - start, 0.001) / (1024 * 1024)
            bar = "#" * (percent // 5) + "-" * (20 - percent // 5)
            print(f"\r{label} [{bar}] {percent:3}% {done / mb:.1f}/{total / mb:.1f} MB {speed:.1f} MB/s ",
                  end="" if done < total else "\n", flush=True)
    return show
