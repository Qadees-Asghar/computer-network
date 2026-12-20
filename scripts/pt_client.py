"""Send JavaScript jobs to the bridge running inside Packet Tracer."""
import json, os, sys, time, uuid
from pathlib import Path
BUILD = Path(__file__).resolve().parent.parent / "build"

def run(js: str, timeout: float = 60):
    BUILD.mkdir(exist_ok=True)
    jid = uuid.uuid4().hex[:10]
    tmp = BUILD / "job.tmp"
    tmp.write_text(f"//JOB {jid}\n{js}\n//END\n", encoding="utf-8")
    for _ in range(50):
        try: os.replace(tmp, BUILD / "job.js"); break
        except PermissionError: time.sleep(0.05)
    end = time.time() + timeout
    while time.time() < end:
        try:
            r = json.loads((BUILD / "result.json").read_text(encoding="utf-8"))
            if r["id"] == jid:
                if not r["ok"]: raise RuntimeError("Packet Tracer: " + r["error"])
                return r.get("value")
        except (FileNotFoundError, json.JSONDecodeError, PermissionError): pass
        time.sleep(0.1)
    raise TimeoutError("no answer from the Packet Tracer bridge - is the script module started?")

if __name__ == "__main__":
    src = sys.stdin.read() if len(sys.argv) < 2 else Path(sys.argv[1]).read_text(encoding="utf-8")
    print(json.dumps(run(src), indent=1, ensure_ascii=False))
