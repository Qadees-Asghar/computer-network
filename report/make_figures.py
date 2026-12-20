"""Crop the Packet Tracer screenshots and draw the application diagram."""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

F = Path(__file__).parent / "figures"
src, p = Path(sys.argv[1]), "mcp-computer-use-blob-"
for out, name, box in (
        ("tracert", "1797793862471-6gpu7e", (24, 553, 889, 975)), ("tracert_backup", "1797793862471-6gpu7e", (24, 135, 889, 480)),
        ("pings", "1797793885115-ukbrn2", (24, 400, 889, 1010)), ("web_isp", "1797793979736-qlmz8n", None), ("web_own", "1797793979736-2dpntq", (0, 0, 932, 342)),
        ("ssh", "1797793979736-zwc1oz", (24, 762, 889, 1010)), ("dhcp", "1797793979736-8uqmds", (24, 553, 889, 880)),
        ("rhq", "1797794014765-i6623d", (26, 232, 888, 952)), ("rcore", "1797794014766-7g5v4a", (26, 745, 888, 952)),
        ("swhq1", "1797794014766-5n6hat", (26, 138, 888, 766))):
    im = Image.open(src / f"{p}{name}.jpg")
    (im.crop(box) if box else im).save(F / f"{out}.png")
Image.open(F / "workspace.png").crop((0, 10, 1725, 705)).save(F / "topology.png")


def box(x, y, w, title, sub, colour):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="64" rx="6" fill="{colour}"/><text x="{x + w / 2}" y="{y + 28}" text-anchor="middle" fill="#fff" font-weight="bold" font-size="17">{title}</text>'
            f'<text x="{x + w / 2}" y="{y + 49}" text-anchor="middle" fill="#fff" font-size="14">{sub}</text>')


svg = '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="330" font-family="Arial"><rect width="1000" height="330" fill="#fff"/>'
for i, (t, s) in enumerate((("Client 1", "client.py on device 2"), ("Client 2", "client.py on device 3"), ("More clients", "client.py on other devices"))):
    y = 30 + 100 * i
    svg += f'<line x1="260" y1="{y + 32}" x2="640" y2="162" stroke="#334155" stroke-width="2"/>' + box(20, y, 240, t, s, "#475569")
svg += '<rect x="366" y="136" width="168" height="52" fill="#fff"/><text x="450" y="158" text-anchor="middle" font-size="15">TCP port 5039</text><text x="450" y="178" text-anchor="middle" font-size="13">one connection per client</text>'
svg += box(640, 130, 330, "Server", "server.py on device 1, one thread per client", "#1d4ed8")
svg += '<line x1="805" y1="194" x2="805" y2="240" stroke="#334155" stroke-width="2"/><rect x="695" y="240" width="220" height="50" rx="6" fill="#fff" stroke="#334155"/><text x="805" y="270" text-anchor="middle" font-size="15">server_files folder</text></svg>'
t = Path(tempfile.gettempdir()) / "app.svg"
t.write_text(svg, encoding="utf-8")
subprocess.run([r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", "--headless=new", "--disable-gpu", f"--user-data-dir={tempfile.gettempdir()}\\edge-hc",
                "--window-size=1000,330", "--force-device-scale-factor=2", f"--screenshot={F / 'app.png'}", t.as_uri()], check=True, capture_output=True, timeout=60)
