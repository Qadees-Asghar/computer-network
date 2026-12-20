"""Create fictional test files: a short report, a 1 MB file and a 50 MB file."""
import os
from pathlib import Path

folder = Path(__file__).parent / "samples"
folder.mkdir(exist_ok=True)
(folder / "lab_report.txt").write_text("SAMPLE DIAGNOSTIC REPORT (fictional)\nPatient: Test Patient 001\nTest: Complete blood count\nResult: Normal\n", encoding="utf-8")
for name, mb in (("scan_1MB.bin", 1), ("scan_50MB.bin", 50)):
    with open(folder / name, "wb") as f:
        for _ in range(mb):
            f.write(os.urandom(1024 * 1024))        # random bytes, so nothing can compress them
print("Created:", ", ".join(sorted(p.name for p in folder.iterdir())))
