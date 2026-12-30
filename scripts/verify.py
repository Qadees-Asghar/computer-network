"""Test the network that is open in Packet Tracer and write tests/results.md. Every result is checked against real device output."""
import argparse, json, re, time
from datetime import datetime
from build import LIB
from design import Design, ROOT
from pt_client import run
J = json.dumps
TERMLIB = r"""
line = function (n) { var d = NET.getDevice(n); return d.getType() < 2 ? d.getCommandLine() : d.getCommandPrompt(); };
sendT = function (n, c) { var l = line(n); if (!TERMREG[n]) { TERMREG[n] = 1; TERM[n] = ""; l.registerEvent("outputWritten", null, function (s, a) { TERM[n] += String(a.newOutput); }); } l.enterCommand(c); return 1; };
"""
class T:
    def __init__(self, d): self.d, self.rows = d, []; run(LIB + TERMLIB + "1")
    def send(self, dev, cmd): run(f"sendT({J(dev)},{J(cmd)})")
    def out(self, dev): return run(f"TERM[{J(dev)}]||''")
    def cmd(self, dev, cmd, done, limit=60):
        run(f"TERM[{J(dev)}]='';1"); self.send(dev, cmd); end = time.time() + limit
        while time.time() < end:
            o = self.out(dev)
            if re.search(done, o): break
            time.sleep(0.5)
        return o
    def login(self, dev):
        p = self.d.s["login"]; self.send(dev, "")
        for _ in range(6):
            pr = str(run(f"String(line({J(dev)}).getPrompt())"))
            if "assword" in pr: self.send(dev, p["enable"] if getattr(self, "_en", False) else p["console"]); self._en = False
            elif pr.rstrip().endswith(">"): self._en = True; self.send(dev, "enable")
            elif pr.rstrip().endswith("#") and "(" not in pr: break
            else: self.send(dev, "end" if "(" in pr else "")
            time.sleep(0.3)
        self._en = False
    def show(self, dev, c):
        done = re.escape(dev) + r"#\s*$|--More--\s*$"; o = self.cmd(dev, c, done, 15)
        for _ in range(20):                      # page through long output
            if not re.search(r"--More--\s*$", o): break
            run(f"line({J(dev)}).enterChar(32,0);1"); time.sleep(0.6); o = self.out(dev)
        return re.sub(r"[ \x08]*--More--[ \x08\r]*", "", o)
    def add(self, what, how, expect, ok, out):
        self.rows.append((what, how, expect, bool(ok), out.strip())); print("PASS" if ok else "FAIL", what, flush=True)
    def ping(self, src, dst, label):
        c = f"ping {dst}"; o = ""
        for n in (1, 2, 3):                      # early tries can lose packets while ARP resolves
            o = self.cmd(src, c, r"Received = \d+[\s\S]*>\s*$")
            if "Received = 4" in o: break
        self.add(f"{src} pings {label}", c + (f" (attempt {n})" if n > 1 else ""), "4 of 4 replies", "Received = 4" in o, o)
    def tracert(self, src, dst, hops, label):
        o = self.cmd(src, f"tracert {dst}", r"Trace complete|\n\s*30 ", 90)
        got = re.findall(r"^\s*\d+\s.*?(\d+\.\d+\.\d+\.\d+)\s*$", o, re.M)
        ok = len(got) == len(hops) and all(g in h.split("|") for g, h in zip(got, hops))
        self.add(f"{src} traces the path to {label}", f"tracert {dst}", " > ".join(h.replace("|", " or ") for h in hops), ok, o)
        return ok
    def web(self, src, name, marker):
        run(f"var h=NET.getDevice({J(src)}).getProcess('HttpClient'); h.go({J('http://' + name)}); 1"); o = ""
        for _ in range(40):
            time.sleep(0.5); o = str(run(f"String(NET.getDevice({J(src)}).getProcess('HttpClient').getLastPageContent())"))
            if marker in o: break
        self.add(f"{src} opens {name}", f"Web browser: http://{name}", f"Page containing '{marker}'", marker in o, o)

def main(d):
    import ipaddress as ip
    t = T(d); H, L, K = d.hosts, d.lans, d.links; app = H["APP-SERVER"]["ip"]; web = "198.51.100.10"; p = d.s["login"]
    dhcp = [n for n, h in H.items() if not h["ip"]]
    addr = {n: H[n]["ip"] or str(run(f"String(NET.getDevice({J(n)}).getPort('FastEthernet0').getIpAddress())")) for n in H}
    for n in dhcp:
        o = t.cmd(n, "ipconfig /all", r"DNS Servers[\s\S]*>\s*$", 15); ips = re.findall(r"IPv4 Address[ .]*: (\S+)", o)
        t.add(f"{n} gets its address by DHCP", "ipconfig /all", f"Address in {L['branch']['net']} from {H['DHCP-SERVER']['ip']}", any(ip.ip_address(i) in L["branch"]["net"] for i in ips) and H["DHCP-SERVER"]["ip"] in o, o)
    # every department VLAN reaches another VLAN
    for a, b in (("LAB-PC1", "RECORDS-PC1"), ("RECORDS-PC2", "ADMIN-PC1"), ("ADMIN-PC2", "IT-PC1"), ("IT-PC2", "LAB-PC3"), ("PHARMACY-PC1", "RADIOLOGY-PC1"), ("RADIOLOGY-PC2", "BLOODBANK-PC1"), ("BLOODBANK-PC2", "PHARMACY-PC3")):
        t.ping(a, addr[b], b)
    for a, b in (("LAB-PC1", "BRANCH-PC1"), ("BRANCH-PC1", "RECORDS-PC2"), ("ADMIN-PC1", "CLINIC-PC1"), ("CLINIC-PC1", "IT-PC1"), ("BRANCH-PC2", "CLINIC-PC2")): t.ping(a, addr[b], b)
    depts = ["LAB-PC1", "RECORDS-PC1", "ADMIN-PC1", "IT-PC1", "RADIOLOGY-PC1", "PHARMACY-PC1", "BLOODBANK-PC1", "BRANCH-PC1", "CLINIC-PC1"]
    for n in depts: t.ping(n, app, "APP-SERVER")
    for n in ("ADMIN-PC2", "BRANCH-PC2", "CLINIC-PC2"): t.ping(n, web, "ISP-WEB")
    t.ping("RECORDS-PC1", H["RECORDS-PRINTER"]["ip"], "RECORDS-PRINTER"); t.ping("CLINIC-PC3", H["BRANCH-PRINTER"]["ip"], "BRANCH-PRINTER")
    for n in depts: t.web(n, d.web_name, d.s["organisation"]); t.web(n, d.isp_name, "ISP Internet Test Site")
    bpath = [str(L["branch"]["gw"]), str(K["core_branch"][1]), str(K["hq_core"][1])]
    t.tracert("BRANCH-PC1", app, bpath + [app], "APP-SERVER"); t.tracert("BRANCH-PC1", web, bpath + ["203.0.113.1", web], "ISP-WEB")
    t.tracert("CLINIC-PC1", app, [str(L["clinic"]["gw"]), str(K["core2_clinic"][1]), str(K["hq2_core2"][1]), app], "APP-SERVER")
    t.tracert("CLINIC-PC1", web, [str(L["clinic"]["gw"]), str(K["core2_clinic"][1]), f'{K["core_core2"][1]}|{K["core_branch"][1]}', str(K["hq_core"][1]), "203.0.113.1", web], "ISP-WEB")
    for n in d.net_devices: t.login(n)
    rt = {n: t.show(n, "show ip route") for n in d.net_devices if n.startswith("R-")}
    bn, cn, rn, sn = (str(L[k]["net"]) for k in ("branch", "clinic", "records", "servers"))
    need = {"R-HQ": ([f"O IA.*{bn}", f"O IA.*{cn}", r"B\s+198\.51\.100\.0"], "O IA to the Branch and the Clinic, B to the ISP"),
            "R-HQ-2": ([f"O IA.*{bn}", f"O IA.*{cn}", r"S\*\s+0\.0\.0\.0/0.*" + str(K["hq2_core2"][2])], "O IA routes and S* default to R-CORE-2"),
            "R-CORE": ([r"O\s+" + rn, r"O\s+" + bn, r"S\*\s+0\.0\.0\.0/0.*" + str(K["hq_core"][1])], "O routes and S* default to R-HQ"),
            "R-CORE-2": ([r"O\s+" + rn, r"O\s+" + cn, r"S\*\s+0\.0\.0\.0/0.*" + str(K["core_core2"][1])], "O routes and S* default to R-CORE"),
            "R-BRANCH": (["O IA.*" + sn, r"S\*\s+0\.0\.0\.0/0.*" + str(K["core_branch"][1])], "O IA routes and S* default to R-CORE"),
            "R-CLINIC": (["O IA.*" + sn, r"S\*\s+0\.0\.0\.0/0.*" + str(K["core2_clinic"][1])], "O IA routes and S* default to R-CORE-2"),
            "R-ISP": ([r"B\s+" + str(l["net"]) for l in L.values()], f"B route for each of the {len(L)} LANs")}
    for n, (rx, exp) in need.items(): t.add(f"{n} routing table", "show ip route", exp, all(re.search(r, rt[n]) for r in rx), rt[n])
    for r, peers in (("R-CORE", ("1.1.1.1", "5.5.5.5", "3.3.3.3")), ("R-CORE-2", ("4.4.4.4", "2.2.2.2", "6.6.6.6")), ("R-BRANCH", ("2.2.2.2", "6.6.6.6")), ("R-CLINIC", ("5.5.5.5", "3.3.3.3"))):
        o = t.show(r, "show ip ospf neighbor"); t.add(f"{r} has {len(peers)} OSPF neighbours", "show ip ospf neighbor", " and ".join(peers) + " in FULL", all(re.search(re.escape(x) + r".*FULL", o) for x in peers), o)
    for r in ("R-CORE", "R-CORE-2"): o = t.show(r, "show ip ospf"); t.add(f"{r} is an area border router", "show ip ospf", "area border router", "area border router" in o, o)
    o = t.show("R-HQ", "show ip bgp summary"); t.add("R-HQ has an established BGP session", "show ip bgp summary", "ISP AS 100 with a prefix count", re.search(r"203\.0\.113\.1\s+4\s+100\s.*\s[1-9]\d*\s*$", o, re.M), o)
    o = t.show("R-HQ", "show ip bgp"); t.add("R-HQ BGP table", "show ip bgp", f"198.51.100.0 from the ISP and all {len(L)} LANs", "198.51.100.0" in o and all(str(l["net"].network_address) in o for l in L.values()), o)
    hqv = [l for l in L.values() if l["site"] == "HQ"]
    for sw, want in (("SW-HQ-1", ["Gig0/1", "Gig0/2", "Fa0/24"]), ("SW-HQ-2", ["Gig0/1", "Gig0/2", "Fa0/24"]), ("SW-HQ-3", ["Gig0/1", "Gig0/2"])):
        o = t.show(sw, "show vlan brief"); t.add(f"{sw} has all HQ VLANs", "show vlan brief", f"{len(hqv)} named VLANs", all(re.search(rf"{l['vlan']}\s+{l['name']}\s+active", o) for l in hqv), o)
        o = t.show(sw, "show interfaces trunk"); t.add(f"{sw} trunks are up", "show interfaces trunk", ", ".join(want) + " trunking", all(re.search(w + r"\s+on\s+802\.1q\s+trunking", o) for w in want), o)
    st = {sw: t.show(sw, "show spanning-tree vlan 10") for sw in ("SW-HQ-1", "SW-HQ-2", "SW-HQ-3")}
    t.add("SW-HQ-1 is the spanning-tree root", "show spanning-tree vlan 10", "This bridge is the root", "This bridge is the root" in st["SW-HQ-1"], st["SW-HQ-1"])
    blk = [sw for sw, o in st.items() if re.search(r"\sBLK\s", o)]
    t.add("Spanning tree blocks one ring link", "show spanning-tree vlan 10 (all HQ switches)", "One blocked port, so the ring has no loop", len(blk) == 1, "\n\n".join(f"{k}:\n{v}" for k, v in st.items()))
    n = len(hqv); o = t.show("R-HQ", "show standby brief"); t.add("R-HQ is the active HSRP gateway", "show standby brief", f"Active on all {n} VLANs", len(re.findall(r"\sActive\s+local", o)) == n, o)
    o = t.show("R-HQ-2", "show standby brief"); t.add("R-HQ-2 is the standby HSRP gateway", "show standby brief", f"Standby on all {n} VLANs", len(re.findall(r"P Standby\s", o)) == n, o)
    o = t.show("SW-HQ-1", "show port-security"); t.add("Port security on SW-HQ-1", "show port-security", "6 PC ports, maximum 1, Shutdown, no violations", len(re.findall(r"Fa0/[1-6]\s+1\s+[01]\s+0\s+Shutdown", o)) == 6, o)
    real = {"R-HQ": str(d.hq_ip("it", "R-HQ")), "R-HQ-2": str(d.hq_ip("it", "R-HQ-2")), "R-CORE": str(K["hq_core"][2]), "R-CORE-2": str(K["hq2_core2"][2]), "R-BRANCH": str(K["core_branch"][2]), "R-CLINIC": str(K["core2_clinic"][2])}
    for rtr, a in real.items():
        c = f"ssh -l {p['user']} {a}"; o = t.cmd("IT-PC1", c, r"assword", 20); t.send("IT-PC1", p["ssh"]); time.sleep(3); o = t.out("IT-PC1")
        t.add(f"IT-PC1 logs in to {rtr} with SSH", c, f"{rtr} prompt", re.search(re.escape(rtr) + r"[>#]", o), o); t.send("IT-PC1", "exit"); time.sleep(1)
    o = t.cmd("IT-PC1", f"telnet {real['R-HQ']}", r"closed|refused|timed out|assword|sername", 30); t.add("Telnet to R-HQ is refused", f"telnet {real['R-HQ']}", "Connection closed", re.search(r"closed|refused", o) and not re.search(r"assword:|sername:", o), o)
    for pc in ("LAB-PC1", "ADMIN-PC1", "RADIOLOGY-PC1", "BRANCH-PC1", "CLINIC-PC1"):
        for rtr in ("R-HQ", "R-CORE", "R-CLINIC"):
            c = f"ssh -l {p['user']} {real[rtr]}"; o = t.cmd(pc, c, r"assword|refused|closed|timed out|not responding", 40)
            t.add(f"{pc} is blocked from SSH to {rtr}", c, "Connection refused or closed, no password prompt", re.search(r"refused|closed|timed out|not responding", o) and "assword" not in o, o)
    o = t.show("R-HQ", "show access-lists"); t.add("Access list on R-HQ", "show access-lists", "Permit IT Management, deny any, with matches", re.search(r"permit " + re.escape(str(L["it"]["net"].network_address)), o) and "deny any" in o, o)

    def setif(dev, intf, cmd):
        for c in ("configure terminal", f"interface {intf}", cmd, "end"): t.send(dev, c)
    def during(src, dst, n, dev, intf, label):
        run(f"TERM[{J(src)}]='';1"); c = f"ping -n {n} {dst}"; t.send(src, c); time.sleep(4); setif(dev, intf, "shutdown")
        for _ in range(n * 8):
            o = t.out(src)
            if "Received =" in o: break
            time.sleep(0.5)
        m = re.search(r"Sent = (\d+), Received = (\d+), Lost = (\d+)", o); tail = re.findall(r"(Reply from|Request timed out|unreachable)", o)[-5:]
        t.add(label, c + f" while {dev} {intf} is shut down", "Replies return; last 5 all answered", m and tail == ["Reply from"] * 5, o); print("   ", m and m.group(0), flush=True)
    # 1. Area 1 link R-CORE to R-BRANCH fails: the Branch goes round the triangle through the Clinic
    during("BRANCH-PC1", app, 40, "R-CORE", "GigabitEthernet0/1", "R-CORE to R-BRANCH link fails during a ping: traffic recovers")
    bc = K["branch_clinic"]
    o = t.show("R-BRANCH", "show ip route"); t.add("R-BRANCH uses the floating default route", "show ip route (link down)", f"S* [200/0] via {bc[2]}", re.search(r"S\*\s+0\.0\.0\.0/0 \[200/0\] via " + re.escape(str(bc[2])), o), o)
    t.tracert("BRANCH-PC1", app, [bpath[0], str(bc[2]), str(K["core2_clinic"][1]), str(K["hq2_core2"][1]), app], "APP-SERVER through the Clinic")
    t.ping("BRANCH-PC2", web, "ISP-WEB through the Clinic"); t.ping("LAB-PC1", addr["BRANCH-PC1"], "BRANCH-PC1 through the Clinic")
    setif("R-CORE", "GigabitEthernet0/1", "no shutdown"); time.sleep(60)
    o = t.show("R-BRANCH", "show ip route"); t.add("R-BRANCH returns to the R-CORE link", "show ip route (link restored)", f"S* [1/0] via {K['core_branch'][1]}", re.search(r"S\*\s+0\.0\.0\.0/0 \[1/0\] via " + re.escape(str(K["core_branch"][1])), o), o)
    for i in range(3):                 # OSPF needs time to rebuild the adjacency on the restored link
        if t.tracert("BRANCH-PC1", app, bpath + [app], "APP-SERVER after the link returns") or i == 2: break
        t.rows.pop(); time.sleep(30)
    # 2. R-HQ loses its HQ trunk: R-HQ-2 takes over every gateway address through HSRP
    during("LAB-PC1", app, 40, "R-HQ", "GigabitEthernet0/0", "R-HQ trunk fails during a ping: HSRP keeps the gateway")
    o = t.show("R-HQ-2", "show standby brief"); t.add("R-HQ-2 becomes the active gateway", "show standby brief (R-HQ trunk down)", f"Active on all {n} VLANs", len(re.findall(r"\sActive\s+local", o)) == n, o)
    t.ping("LAB-PC2", addr["RECORDS-PC1"], "RECORDS-PC1 through R-HQ-2"); t.ping("ADMIN-PC1", addr["CLINIC-PC1"], "CLINIC-PC1 through R-HQ-2")
    t.tracert("LAB-PC1", web, [str(d.hq_ip("lab", "R-HQ-2")), str(K["hq2_core2"][2]), str(K["core_core2"][1]), str(K["hq_core"][1]), "203.0.113.1", web], "ISP-WEB through R-HQ-2")
    setif("R-HQ", "GigabitEthernet0/0", "no shutdown"); time.sleep(60)   # the switch port needs about 30 s of spanning tree first
    for _ in range(4):
        o = t.show("R-HQ", "show standby brief")
        if len(re.findall(r"\sActive\s+local", o)) == n: break
        time.sleep(20)
    t.add("R-HQ takes the gateway back (preempt)", "show standby brief (trunk restored)", f"Active on all {n} VLANs", len(re.findall(r"\sActive\s+local", o)) == n, o)
    # 3. The SW-HQ-1 to SW-HQ-2 trunk fails: spanning tree opens the blocked port through SW-HQ-3
    during("ADMIN-PC1", app, 80, "SW-HQ-1", "GigabitEthernet0/2", "SW-HQ-1 to SW-HQ-2 trunk fails during a ping: STP reroutes")
    o = t.show("SW-HQ-3", "show spanning-tree vlan 30"); t.add("SW-HQ-3 forwards on both ring ports", "show spanning-tree vlan 30 (trunk down)", "No blocked port", not re.search(r"\sBLK\s", o) and len(re.findall(r"\sFWD\s", o)) >= 2, o)
    t.ping("IT-PC1", addr["LAB-PC1"], "LAB-PC1 through SW-HQ-3")
    setif("SW-HQ-1", "GigabitEthernet0/2", "no shutdown"); time.sleep(60)
    t.ping("ADMIN-PC2", app, "APP-SERVER after the trunk returns")
    ok = sum(r[3] for r in t.rows); print(f"{ok} of {len(t.rows)} passed"); return t.rows

def write(rows, d, label):
    ok = sum(r[3] for r in rows); o = [f"# Packet Tracer test results: {label}", "", f"{datetime.now():%Y-%m-%d %H:%M}, X = {d.x}, {ok} of {len(rows)} passed. Output below is copied from the devices.", "", "| # | Test | Command | Expected | Result |", "|---|---|---|---|---|"]
    o += [f"| {i} | {a} | `{b}` | {c} | {'Pass' if k else 'FAIL'} |" for i, (a, b, c, k, _) in enumerate(rows, 1)] + [""]
    for i, (a, b, c, k, out) in enumerate(rows, 1): o += [f"## {i}. {a}", "", "```", out, "```", ""]
    (ROOT / "tests" / f"results-{label}.md").write_text("\n".join(o), encoding="utf-8")

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--trial-x", type=int); a.add_argument("--label", default="final"); a.add_argument("--open", help="reopen this .pkt first"); a = a.parse_args()
    d = Design(a.trial_x)
    if a.open:
        p = (ROOT / a.open).as_posix(); run("ipc.appWindow().fileNew(false);1"); time.sleep(1)
        if run(f"ipc.appWindow().fileOpen({J(p)})", 120) != 0: raise SystemExit("Packet Tracer could not open " + p)
        print("reopened", p, "- waiting 75 s for the network to converge", flush=True); time.sleep(75)
    rows = main(d); write(rows, d, a.label)
    raise SystemExit(0 if all(r[3] for r in rows) else 1)
