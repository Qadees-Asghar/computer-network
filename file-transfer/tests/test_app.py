"""Tests the real server.py and client.py programs on this computer:  python tests/test_app.py
These prove the program logic. The project also needs a run between real devices."""
import hashlib
import os
import socket
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(APP))
from protocol import PORT, recv_line, send_line      # noqa: E402

HOST, TEST_PORT = "127.0.0.1", PORT + 10000                      # does not disturb a running server
PY = [sys.executable, "-X", "utf8", "-u"]


def sha(data):
    return hashlib.sha256(data).hexdigest()


class AppTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.dir = Path(self.tmp.name)
        self.files = self.dir / "server"
        self.files.mkdir()
        for n in ("client.py", "protocol.py"):                   # a separate copy, like another device
            (self.dir / n).write_bytes((APP / n).read_bytes())
        self.start_server()

    def start_server(self):
        self.log = open(self.dir / "log.txt", "a+", encoding="utf-8")
        self.server = subprocess.Popen(PY + [str(APP / "server.py"), "--host", HOST, "--port", str(TEST_PORT), "--folder", str(self.files)], stdout=self.log, stderr=subprocess.STDOUT)
        self.wait_log("Server ready")

    def stop_server(self):
        self.server.kill()
        self.server.wait()
        self.log.close()

    def tearDown(self):
        alive = self.server.poll() is None
        self.stop_server()
        text = self.read_log()
        self.tmp.cleanup()
        self.assertTrue(alive, "the server crashed:\n" + text)
        self.assertNotIn("Traceback", text)

    def read_log(self):
        return (self.dir / "log.txt").read_text(encoding="utf-8")

    def wait_log(self, text):
        for _ in range(100):
            if text in self.read_log():
                return
            time.sleep(0.1)
        self.fail(f"'{text}' is not in the server log:\n{self.read_log()}")

    def client(self, *commands, name="Laboratory", port=TEST_PORT, host=HOST):
        p = subprocess.Popen(PY + [str(self.dir / "client.py"), host, "--port", str(port), "--name", name, "--condition", "test"],
                             stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8")
        p.stdin.write("\n".join(commands) + "\n")
        p.stdin.flush()
        return p

    def run_client(self, *commands, **kw):
        out = self.client(*commands, **kw).communicate(timeout=120)[0]
        self.assertNotIn("Traceback", out)
        return out

    def raw(self):
        s = socket.create_connection((HOST, TEST_PORT), timeout=10)
        self.addCleanup(s.close)
        return s

    def sample(self, name, size):
        path = self.dir / name
        path.write_bytes(os.urandom(size))
        return path

    def round_trip(self, name, size):
        path = self.sample(name, size)
        out = self.run_client(f'upload "{path}"', "list", f"download {name}", "quit")
        self.assertIn("SHA-256 matches", out)
        self.assertIn("Goodbye", out)
        self.assertEqual(path.read_bytes(), (self.files / name).read_bytes())
        self.assertEqual(path.read_bytes(), (self.dir / "downloads" / name).read_bytes())
        return out

    def test_01_small_file_1MB(self):
        self.assertIn("100%", self.round_trip("scan 1MB.bin", 1024 * 1024))
        self.assertEqual(3, len((self.dir / "transfers.csv").read_text().splitlines()))

    def test_02_large_file_50MB(self):
        print(" ", [l for l in self.round_trip("scan_50MB.bin", 50 * 1024 * 1024).splitlines() if l.startswith("Time")], end=" ")

    def test_03_empty_file(self):
        self.round_trip("empty.txt", 0)

    def test_04_three_clients_at_the_same_time(self):
        paths = [self.sample(f"report{i}.bin", 20 * 1024 * 1024) for i in range(3)]
        socks = [self.raw() for _ in range(3)]
        for s, p in zip(socks, paths):                           # all three uploads are open together
            send_line(s, f"UPLOAD {p.stat().st_size} {sha(p.read_bytes())} {p.name}")
            self.assertEqual("READY", recv_line(s))
        for part in (slice(0, 10 << 20), slice(10 << 20, None)):
            for s, p in zip(socks, paths):
                s.sendall(p.read_bytes()[part])
        for s, p in zip(socks, paths):
            self.assertTrue(recv_line(s).startswith("OK"))
            self.assertEqual(p.read_bytes(), (self.files / p.name).read_bytes())
        procs = [self.client(f"download report{i}.bin", "quit", name=f"Client{i}") for i in range(3)]
        for p in procs:
            self.assertIn("SHA-256 matches", p.communicate(timeout=60)[0])

    def test_05_client_disconnects_during_upload(self):
        s = self.raw()
        send_line(s, f"UPLOAD 1000000 {'a' * 64} broken.bin")
        self.assertEqual("READY", recv_line(s))
        s.sendall(b"x" * 1000)
        s.close()
        self.wait_log("disconnected")
        self.assertEqual([], list(self.files.iterdir()))         # no half file is left
        self.assertIn("no files yet", self.run_client("list", "quit"))

    def test_06_client_killed_while_connected(self):
        p = self.client()
        self.wait_log("said hello")
        p.kill()
        p.communicate()
        self.wait_log("disconnected")
        self.assertIn("Goodbye", self.run_client("quit"))

    def test_07_server_is_off(self):
        out = self.run_client("n", port=TEST_PORT + 1)
        self.assertTrue("no server is running" in out or "No answer" in out, out)

    def test_08_server_stops_then_client_reconnects(self):
        p = self.client()
        self.wait_log("said hello")
        self.stop_server()
        self.start_server()
        out = p.communicate("list\ny\nlist\nquit\n", timeout=60)[0]
        self.assertIn("Connection lost", out)
        self.assertIn("no files yet", out)
        self.assertNotIn("Traceback", out)

    def test_09_wrong_input(self):
        out = self.run_client("", "dance", "upload", "upload nothing.txt", "download", "download missing.txt", "download ../server.py", f"upload {self.dir}", "quit")
        for text in ("Unknown command", "Write the file after", "File not found on this device", "file not found", "not allowed", "Goodbye"):
            self.assertIn(text, out)

    def test_10_wrong_address(self):
        self.assertIn("not a valid address", self.run_client("n", host="no.such.host.invalid"))

    def test_11_same_name_is_not_overwritten(self):
        path = self.sample("report.txt", 100)
        out = self.run_client(f"upload {path}", f"upload {path}", "download report.txt", "download report.txt", "quit")
        self.assertIn("already exists", out)
        self.assertTrue((self.dir / "downloads" / "report (1).txt").exists())

    def test_12_damaged_upload_is_rejected(self):
        s = self.raw()
        send_line(s, f"UPLOAD 5 {sha(b'hello')} note.txt")
        self.assertEqual("READY", recv_line(s))
        s.sendall(b"hellO")
        self.assertIn("SHA-256 does not match", recv_line(s))
        self.assertEqual([], list(self.files.iterdir()))
        send_line(s, "LIST")                                     # the connection still works
        self.assertEqual("FILES 0", recv_line(s))

    def test_13_damaged_download_is_rejected(self):
        with socket.create_server((HOST, TEST_PORT + 2)) as fake:    # a fake server that sends a wrong byte
            p = self.client("download note.txt", "quit", port=TEST_PORT + 2)
            s, _ = fake.accept()
            with s:
                recv_line(s); send_line(s, "OK welcome"); recv_line(s)
                send_line(s, f"FILE 5 {sha(b'hello')} note.txt")
                s.sendall(b"hellO")
                recv_line(s); send_line(s, "OK goodbye")
                self.assertIn("does NOT match", p.communicate(timeout=30)[0])
        self.assertEqual([], list((self.dir / "downloads").iterdir()))

    def test_14_bad_messages_do_not_crash_the_server(self):
        h = "a" * 64
        s = self.raw()
        for bad in ("", "JUMP", "UPLOAD", "UPLOAD x y z", f"UPLOAD -5 {h} a.txt", f"UPLOAD 5 zz a.txt", f"UPLOAD {10**12} {h} a.txt",
                    f"UPLOAD 5 {h} ../a.txt", f"UPLOAD 5 {h} C:\\a.txt", f"UPLOAD 5 {h} a.txt:b", f"UPLOAD 5 {h} CON.txt", f"UPLOAD 5 {h} .a.part", "DOWNLOAD ..", "DOWNLOAD"):
            send_line(s, bad)
            self.assertTrue(recv_line(s).startswith("ERROR"), bad)
        for junk in (b"x" * 5000, b"\xff\xfe\n"):
            r = self.raw()
            r.sendall(junk)
            self.wait_log("removed")
        self.assertEqual([], list(self.files.iterdir()))
        self.assertIn("Goodbye", self.run_client("quit"))

    def test_15_second_server_on_the_same_port(self):
        r = subprocess.run(PY + [str(APP / "server.py"), "--host", HOST, "--port", str(TEST_PORT), "--folder", str(self.files)], capture_output=True, text=True, timeout=20)
        self.assertIn("already running", r.stderr)
        self.assertNotIn("Traceback", r.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
