"""Render docs/topology.svg to docs/topology.png with Microsoft Edge."""
import subprocess, tempfile
from design import ROOT
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
subprocess.run([EDGE, "--headless=new", "--disable-gpu", f"--user-data-dir={tempfile.gettempdir()}\\edge-hc", "--window-size=1730,720",
                f"--screenshot={ROOT / 'docs' / 'topology.png'}", (ROOT / "docs" / "topology.svg").as_uri()], check=True, timeout=60, capture_output=True)
