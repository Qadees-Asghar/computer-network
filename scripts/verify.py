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
        self.add(f"{src} traces the path to {label}", f"tracert {dst}", " > ".join(hops), got == hops, o)
    def web(self, src, name, marker):
        run(f"var h=NET.getDevice({J(src)}).getProcess('HttpClient'); h.go({J('http://' + name)}); 1"); o = ""
        for _ in range(40):
            time.sleep(0.5); o = str(run(f"String(NET.getDevice({J(src)}).getProcess('HttpClient').getLastPageContent())"))
            if marker in o: break
        self.add(f"{src} opens {name}", f"Web browser: http://{name}", f"Page containing '{marker}'", marker in o, o)

def main(d):
    t = T(d); H, L = d.hosts, d.lans; app = H["APP-SERVER"]["ip"]; hc, cb = d.links["hq_core"], d.links["core_branch"]
    br = str(run("String(NET.getDevice('BRANCH-PC1').getPort('FastEthernet0').getIpAddress())"))
    for n in ("BRANCH-PC1", "BRANCH-PC2"):
        o = t.cmd(n, "ipconfig /all", r"DNS Servers[\s\S]*>\s*$", 15); ips = re.findall(r"IPv4 Address[ .]*: (\S+)", o)
        import ipaddress as ip
        t.add(f"{n} gets its address by DHCP", "ipconfig /all", f"Address in {L['branch']['net']} from {H['DHCP-SERVER']['ip']}", any(ip.ip_address(i) in L["branch"]["net"] for i in ips) and H["DHCP-SERVER"]["ip"] in o, o)
    for a, b in (("LAB-PC1", "RECORDS-PC1"), ("RECORDS-PC1", "ADMIN-PC1"), ("ADMIN-PC1", "IT-PC1"), ("IT-PC1", "LAB-PC2"), ("PHARMACY-PC1", "RECORDS-PC1")): t.ping(a, H[b]["ip"], b)
    t.ping("LAB-PC1", br, "BRANCH-PC1"); t.ping("BRANCH-PC1", H["RECORDS-PC2"]["ip"], "RECORDS-PC2")
    for p in ("LAB-PC1", "RECORDS-PC1", "ADMIN-PC1", "PHARMACY-PC1", "IT-PC1", "BRANCH-PC1"): t.ping(p, app, "APP-SERVER")
    t.ping("ADMIN-PC2", "198.51.100.10", "ISP-WEB"); t.ping("BRANCH-PC2", "198.51.100.10", "ISP-WEB")
    for p in ("LAB-PC1", "RECORDS-PC1", "ADMIN-PC1", "PHARMACY-PC1", "IT-PC1", "BRANCH-PC1"): t.web(p, d.web_name, d.s["organisation"]); t.web(p, d.isp_name, "ISP Internet Test Site")
    path = [str(L["branch"]["gw"]), str(cb[1]), str(hc[1])]
    t.tracert("BRANCH-PC1", app, path + [app], "APP-SERVER"); t.tracert("BRANCH-PC1", "198.51.100.10", path + ["203.0.113.1", "198.51.100.10"], "ISP-WEB")
    for n in d.net_devices: t.login(n)
    rt = {n: t.show(n, "show ip route") for n in ("R-HQ", "R-CORE", "R-BRANCH", "R-ISP")}
    bn = str(L["branch"]["net"]); need = {"R-HQ": [f"O IA.*{bn}", r"B\s+198\.51\.100\.0"], "R-CORE": [r"O\s+" + str(L["records"]["net"]), r"O\s+" + bn, r"S\*\s+0\.0\.0\.0/0.*" + str(hc[1])],
            "R-BRANCH": ["O IA.*" + str(L["servers"]["net"]), r"S\*\s+0\.0\.0\.0/0.*" + str(cb[1])], "R-ISP": [r"B\s+" + str(l["net"]) for l in L.values()]}
    for n, rx in need.items(): t.add(f"{n} routing table", "show ip route", {"R-HQ": "O IA to the Branch, B to the ISP", "R-CORE": "O routes and S* default to R-HQ", "R-BRANCH": "O IA routes and S* default to R-CORE", "R-ISP": "B route for each of the 7 LANs"}[n], all(re.search(r, rt[n]) for r in rx), rt[n])
    o = t.show("R-CORE", "show ip ospf neighbor"); t.add("R-CORE has both OSPF neighbours", "show ip ospf neighbor", "1.1.1.1 and 3.3.3.3 in FULL", all(re.search(re.escape(r) + r".*FULL", o) for r in ("1.1.1.1", "3.3.3.3")), o)
    o = t.show("R-CORE", "show ip ospf"); t.add("R-CORE is the area border router", "show ip ospf", "area border router", "area border router" in o, o)
    o = t.show("R-HQ", "show ip bgp summary"); t.add("R-HQ has an established BGP session", "show ip bgp summary", "ISP AS 100 with a prefix count", re.search(r"203\.0\.113\.1\s+4\s+100\s.*\s[1-9]\d*\s*$", o, re.M), o)
    hqv = [l for l in L.values() if l["site"] == "HQ"]
    for sw in ("SW-HQ-1", "SW-HQ-2"):
        o = t.show(sw, "show vlan brief"); t.add(f"{sw} has all HQ VLANs", "show vlan brief", "6 named VLANs", all(re.search(rf"{l['vlan']}\s+{l['name']}\s+active", o) for l in hqv), o)
        o = t.show(sw, "show interfaces trunk"); want = ["Gig0/1", "Gig0/2"] if sw == "SW-HQ-1" else ["Gig0/2"]
        t.add(f"{sw} trunks are up", "show interfaces trunk", ", ".join(want) + " trunking", all(re.search(w + r"\s+on\s+802\.1q\s+trunking", o) for w in want), o)
    o = t.show("SW-HQ-1", "show port-security"); t.add("Port security on SW-HQ-1", "show port-security", "4 ports, maximum 1, Shutdown, no violations", len(re.findall(r"Fa0/[1-4]\s+1\s+1\s+0\s+Shutdown", o)) == 4, o)
    gw = str(L["it"]["gw"]); p = d.s["login"]
    o = t.cmd("IT-PC1", f"ssh -l {p['user']} {gw}", r"assword", 20); t.send("IT-PC1", p["ssh"]); time.sleep(2); t.send("IT-PC1", "show ip ssh"); time.sleep(2); o = t.out("IT-PC1")
    t.add("IT-PC1 logs in to R-HQ with SSH", f"ssh -l {p['user']} {gw}", "R-HQ prompt", re.search(r"R-HQ[>#]", o), o); t.send("IT-PC1", "exit"); time.sleep(1)
    o = t.cmd("IT-PC1", f"telnet {gw}", r"closed|refused|timed out|assword|sername", 30); t.add("Telnet to R-HQ is refused", f"telnet {gw}", "Connection closed", re.search(r"closed|refused", o) and not re.search(r"assword:|sername:", o), o)
    for rtr, a in (("R-CORE", str(hc[2])), ("R-BRANCH", str(cb[2]))):
        c = f"ssh -l {p['user']} {a}"; o = t.cmd("IT-PC1", c, r"assword", 20); t.send("IT-PC1", p["ssh"]); time.sleep(3); o = t.out("IT-PC1")
        t.add(f"IT-PC1 logs in to {rtr} with SSH", c, f"{rtr} prompt", re.search(rtr + r"[>#]", o), o); t.send("IT-PC1", "exit"); time.sleep(1)
    for pc in ("LAB-PC1", "RECORDS-PC1", "ADMIN-PC1", "PHARMACY-PC1", "BRANCH-PC1"):
        for rtr, a in (("R-HQ", gw), ("R-CORE", str(hc[2])), ("R-BRANCH", str(cb[2]))):
            c = f"ssh -l {p['user']} {a}"; o = t.cmd(pc, c, r"assword|refused|closed|timed out|not responding", 40)
            t.add(f"{pc} is blocked from SSH to {rtr}", c, "Connection refused or closed, no password prompt", re.search(r"refused|closed|timed out|not responding", o) and "assword" not in o, o)
    o = t.show("R-HQ", "show access-lists"); t.add("Access list on R-HQ", "show access-lists", "Permit IT Management, deny any, with matches", re.search(r"permit " + re.escape(str(L["it"]["net"].network_address)), o) and "deny any" in o, o)
    o = t.show("R-CORE", "show ip ospf neighbor"); t.add("Both R-CORE to R-BRANCH links have an OSPF neighbour", "show ip ospf neighbor", "3.3.3.3 FULL on Gi0/1 and Gi0/2", all(re.search(r"3\.3\.3\.3 .*FULL.*GigabitEthernet0/" + i, o) for i in "12"), o)
    bk = d.links["backup"]; srv = app; bn = str(L["branch"]["net"])
    def setif(cmd):
        for c in ("configure terminal", "interface GigabitEthernet0/1", cmd, "end"): t.send("R-CORE", c)
    run("TERM['BRANCH-PC1']='';1"); c = f"ping -n 40 {srv}"; t.send("BRANCH-PC1", c); time.sleep(4); setif("shutdown")
    for _ in range(240):
        o = t.out("BRANCH-PC1")
        if "Received =" in o: break
        time.sleep(0.5)
    m = re.search(r"Sent = (\d+), Received = (\d+), Lost = (\d+)", o); tail = re.findall(r"(Reply from|Request timed out|unreachable)", o)[-5:]
    t.add("Main link shut down during a ping: traffic recovers", c + " while R-CORE Gi0/1 is shut down", "Replies return; last 5 all answered", m and tail == ["Reply from"] * 5, o); print("   ", m and m.group(0), flush=True)
    o = t.show("R-BRANCH", "show ip route"); t.add("R-BRANCH uses the backup default route", "show ip route (main link down)", f"S* [200/0] via {bk[1]}", re.search(r"S\*\s+0\.0\.0\.0/0 \[200/0\] via " + re.escape(str(bk[1])), o), o)
    o = t.show("R-HQ", "show ip route"); t.add("R-HQ still has the Branch route", "show ip route (main link down)", "O IA to the Branch", re.search(r"O IA\s+" + re.escape(bn), o), o)
    t.tracert("BRANCH-PC1", srv, [path[0], str(bk[1]), path[2], srv], "APP-SERVER over the backup link")
    t.ping("BRANCH-PC2", "198.51.100.10", "ISP-WEB over the backup link"); t.ping("LAB-PC1", br, "BRANCH-PC1 over the backup link")
    setif("no shutdown"); time.sleep(60)
    o = t.show("R-BRANCH", "show ip route"); t.add("R-BRANCH returns to the main link", "show ip route (main link restored)", f"S* [1/0] via {cb[1]}", re.search(r"S\*\s+0\.0\.0\.0/0 \[1/0\] via " + re.escape(str(cb[1])), o), o)
    t.tracert("BRANCH-PC1", srv, path + [srv], "APP-SERVER after the main link returns")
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
