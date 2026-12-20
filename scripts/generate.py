"""Write configs, address tables and the topology diagram. Usage: python scripts/generate.py [--trial-x N]"""
import argparse, html
from design import Design, ROOT

def tables(d):
    o = ["# Addressing, VLAN and port tables", "", f"X = {d.x}, block {d.block}, enterprise AS {d.asn}, application TCP port {d.port}", "", "## VLSM plan", "",
         "| LAN | VLAN | Hosts | With growth | Network | Mask | First usable | Last usable | Broadcast | Gateway |", "|---|---|---|---|---|---|---|---|---|---|"]
    for l in d.lans.values():
        n = l["net"]; o.append(f"| {l['label']} | {l['vlan']} | {l['hosts']} | {l['need']} | {n} | {n.netmask} | {n[1]} | {n[-2]} | {n[-1]} | {l['gw']} |")
    for t, n in [("R-HQ to R-CORE", d.links["hq_core"]), ("R-CORE to R-BRANCH", d.links["core_branch"]), ("R-CORE to R-BRANCH (backup)", d.links["backup"]), ("R-HQ to ISP (fixed by guidelines)", d.isp_link), ("ISP Internet LAN (fixed by guidelines)", d.isp_lan)]:
        o.append(f"| {t} | - | - | - | {n} | {n.netmask} | {n[1]} | {n[-2]} | {n[-1]} | - |")
    o += ["", "## Router interfaces", "", "| Device | Interface | Address |", "|---|---|---|"]
    for dev in ("R-ISP", "R-HQ", "R-CORE", "R-BRANCH"):
        cur = None
        for c in d.config(dev):
            if c.startswith("interface "): cur = c[10:]
            elif c.startswith("ip address "): o.append(f"| {dev} | {cur} | {' / '.join(c.split()[2:])} |")
    o += ["", "## End devices and switch ports", "", "| Device | Switch | Port | VLAN | Address |", "|---|---|---|---|---|"]
    for n, h in d.hosts.items(): o.append(f"| {n} | {h['sw']} | {h['port']} | {d.lans[h['lan']]['vlan']} | {h['ip'] or 'DHCP from DHCP-SERVER'} |")
    o.append("| ISP-WEB | R-ISP router | GigabitEthernet0/1 | - | 198.51.100.10 |")
    o += ["", "## Cabling", "", "| From | Port | To | Port | Role |", "|---|---|---|---|---|"]
    for a, p, b, q, _ in d.cables: o.append(f"| {a} | {p} | {b} | {q} | {role(a, b)} |")
    return "\n".join(o) + "\n"

def deployment(d):
    L, a = d.lans, d.hosts["APP-SERVER"]["ip"]; hc, cb = d.links["hq_core"], d.links["core_branch"]; n = L["servers"]
    return f"""# Deployment note: file transfer application

**Where the server sits.** APP-SERVER is in VLAN {n['vlan']} ({n['name']}), with the fixed address {a}/{n['net'].prefixlen} and gateway {n['gw']}. The DNS name is files.{d.s['domain']}.

**What must be allowed.** TCP port {d.port} (5000 + X) from the department VLANs and the Branch LAN to {a}. TCP is used because a file must arrive complete and in order. The only access list (number 10) limits SSH logins to the routers, so nothing in this network blocks the port. Packet Tracer cannot run the Python program, so ping and tracert prove the path, not the application.

**Path from a Branch PC to the server.**

| Hop | Device | Address shown by tracert | Why |
|---|---|---|---|
| 1 | R-BRANCH | {L['branch']['gw']} | Default gateway of the Branch LAN |
| 2 | R-CORE | {cb[1]} | Area border router between Area 1 and Area 0 |
| 3 | R-HQ | {hc[1]} | Routes into VLAN {n['vlan']} on sub-interface GigabitEthernet0/0.{n['vlan']} |
| 4 | APP-SERVER | {a} | Destination, through SW-HQ-1 |

If the main R-CORE to R-BRANCH link fails, hop 2 becomes {d.links["backup"][1]} on the backup link.

Before the first packet, the PC uses ARP to find its gateway's MAC address. Each router replaces the Ethernet header, and the IP addresses stay the same from end to end.

**If clients were on the ISP side.** The ISP learns the server subnet through eBGP in this lab, so the path would work here. On the real Internet, 10.0.0.0/8 addresses are private and not routed. The organisation would need a public address, static NAT or port forwarding for TCP {d.port} on R-HQ, a firewall rule allowing only that port, and encryption for medical files.
"""

def role(a, b):
    s = {a, b}
    return ("eBGP" if s == {"R-ISP", "R-HQ"} else "OSPF area 0" if s == {"R-HQ", "R-CORE"} else "OSPF area 1" if s == {"R-CORE", "R-BRANCH"}
            else "Access VLAN 60" if "SW-BRANCH" in s else "802.1Q trunk" if "SW-HQ-1" in s else "Internet LAN")

def svg(d):
    pos = {n: (v[1], v[2]) for n, v in d.net_devices.items()} | {n: (h["x"], h["y"]) for n, h in d.hosts.items()} | {"ISP-WEB": (720, 80)}
    sub = {"R-ISP": "AS 100", "R-HQ": f"AS {d.asn}, edge", "R-CORE": "ABR", "R-BRANCH": "Area 1"}
    net = {("R-ISP", "R-HQ"): d.isp_link, ("R-HQ", "R-CORE"): d.links["hq_core"], ("R-CORE", "R-BRANCH"): d.links["core_branch"], ("R-ISP", "ISP-WEB"): d.isp_lan}
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1730 700" font-family="Arial" font-size="12"><rect width="1730" height="700" fill="#fff"/>']
    o.append(f'<line x1="720" y1="234" x2="1470" y2="234" stroke="#64748b" stroke-width="1.6" stroke-dasharray="6 4"/><text x="1095" y="250" text-anchor="middle" fill="#0f172a">Backup, OSPF cost 100, {d.links["backup"]}</text>')
    links = [(a, b) for a, p, b, _, _ in d.cables if (a, p) != ("R-CORE", "GigabitEthernet0/2")] + [(n, h["sw"]) for n, h in d.hosts.items()]
    for a, b in links:
        (x1, y1), (x2, y2) = pos[a], pos[b]; o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#64748b" stroke-width="1.6"/>')
    for a, b in links:
        if a in d.net_devices and (b in d.net_devices or b == "ISP-WEB"):
            (x1, y1), (x2, y2) = pos[a], pos[b]; mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            t = [role(a, b)] + ([str(net[a, b])] if (a, b) in net else [])
            off, anchor = ((0, "middle") if y1 == y2 else (8, "start"))
            for i, s in enumerate(t): o.append(f'<text x="{mx + off}" y="{my - 8 - 14 * (len(t) - 1 - i) if y1 == y2 else my + 14 * i}" text-anchor="{anchor}" fill="#0f172a">{s}</text>')
    for n, (x, y) in pos.items():
        col = "#1d4ed8" if n in sub else "#0f766e" if n.startswith("SW-") else "#7c3aed" if "SERVER" in n or n == "ISP-WEB" else "#475569"
        w = 100 if "-PC" in n else 112; second = sub.get(n) or (d.hosts[n]["ip"] or "DHCP" if n in d.hosts else "198.51.100.10" if n == "ISP-WEB" else "2960")
        o.append(f'<rect x="{x - w / 2}" y="{y - 20}" width="{w}" height="40" rx="5" fill="{col}"/><text x="{x}" y="{y - 4}" text-anchor="middle" fill="#fff" font-size="{10 if len(n) > 14 else 12}" font-weight="bold">{n}</text><text x="{x}" y="{y + 11}" text-anchor="middle" fill="#fff" font-size="11">{html.escape(str(second))}</text>')
    for k, x in (("lab", 127), ("records", 397), ("admin", 667), ("it", 937), ("pharmacy", 1207), ("branch", 1477)):
        l = d.lans[k]; o.append(f'<text x="{x}" y="606" text-anchor="middle" font-weight="bold">{l["label"]}</text><text x="{x}" y="622" text-anchor="middle">VLAN {l["vlan"]}, {l["net"]}</text>')
    l = d.lans["servers"]; o.append(f'<text x="8" y="180" font-weight="bold">Servers</text><text x="8" y="196">VLAN {l["vlan"]}, {l["net"]}</text>')
    o.append(f'<text x="865" y="670" text-anchor="middle" font-size="14">Healthcare Information Exchange System: {d.block}, AS {d.asn}, application TCP port {d.port}</text></svg>')
    return "\n".join(o)

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--trial-x", type=int); d = Design(a.parse_args().trial_x)
    for n in d.net_devices: (ROOT / "configs" / f"{n}.txt").write_text("enable\nconfigure terminal\n" + "\n".join(d.config(n)) + "\nwrite memory\n", encoding="utf-8")
    (ROOT / "docs" / "address-plan.md").write_text(tables(d), encoding="utf-8"); (ROOT / "docs" / "topology.svg").write_text(svg(d), encoding="utf-8")
    (ROOT / "docs" / "deployment-note.md").write_text(deployment(d), encoding="utf-8")
    print(f"X={d.x}: wrote {len(d.net_devices)} configs, and docs/ (address plan, deployment note, topology)")
