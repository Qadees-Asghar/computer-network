"""Network design: VLSM plan, device model, IOS configurations and design checks."""
import ipaddress as ip, json, math
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BANNER = "Authorized access only. Healthcare Information Exchange network."

class Design:
    def __init__(self, x=None):
        self.s = s = json.loads((ROOT / "project.json").read_text(encoding="utf-8"))
        self.x = s["x"] if x is None else x
        if not isinstance(self.x, int) or not 1 <= self.x <= 100:
            raise SystemExit('Set "x" in project.json to the last two digits of the group leader\'s roll number (00 means 100).')
        self.asn, self.port = 65000 + self.x, 5000 + self.x
        self.block = ip.ip_network(f"10.{self.x}.0.0/16")
        cur = int(self.block.network_address); self.lans = {}
        def take(prefix):
            nonlocal cur
            size = 2 ** (32 - prefix); cur = -(-cur // size) * size
            n = ip.ip_network((cur, prefix)); cur += size; return n
        g = s["growth_percent"]
        for l in sorted(s["lans"], key=lambda l: -l["hosts"]):      # biggest first; sort is stable
            need = math.ceil(l["hosts"] * (100 + g) / 100)
            prefix = 32 - math.ceil(math.log2(need + 2))
            self.lans[l["key"]] = dict(l, need=need, net=take(prefix))
        for l in self.lans.values(): l["gw"] = l["net"][1]
        self.links = {"hq_core": take(30), "core_branch": take(30), "backup": take(30)}
        self.isp_link, self.isp_lan = ip.ip_network("203.0.113.0/30"), ip.ip_network("198.51.100.0/24")
        self.web_name, self.isp_name = "www." + s["domain"], "www.isp-test.com"
        self.hosts = self._hosts(); self.check()

    def at(self, lan, n): return str(self.lans[lan]["net"][n])

    def _hosts(self):
        """name -> type, lan, address (None = DHCP), switch, switch port, x, y"""
        h = {}
        def add(name, typ, lan, n, sw, port, x, y):
            h[name] = dict(type=typ, lan=lan, ip=self.at(lan, n) if n else None, sw=sw, port=port, x=x, y=y)
        x = 60
        for prefix, lan, sw, first in (("LAB", "lab", "SW-HQ-1", 1), ("RECORDS", "records", "SW-HQ-1", 3), ("ADMIN", "admin", "SW-HQ-2", 1), ("IT", "it", "SW-HQ-2", 3), ("PHARMACY", "pharmacy", "SW-HQ-2", 5)):
            for i in (0, 1): add(f"{prefix}-PC{i + 1}", "pc", lan, 11 + i, sw, f"FastEthernet0/{first + i}", x + 135 * i, 560)
            x += 270
        for i, (name, n) in enumerate((("WEB-SERVER", 3), ("DNS-SERVER", 2), ("APP-SERVER", 4))): add(name, "server", "servers", n, "SW-HQ-1", f"FastEthernet0/{21 + i}", 90, 240 + 100 * i)
        for i in (0, 1): add(f"BRANCH-PC{i + 1}", "pc", "branch", None, "SW-BRANCH", f"FastEthernet0/{i + 1}", 1410 + 135 * i, 560)
        add("DHCP-SERVER", "server", "branch", 2, "SW-BRANCH", "FastEthernet0/24", 1650, 420)
        return h

    # device -> model, x, y
    net_devices = {"R-HQ": ("2911", 360, 220), "R-CORE": ("2911", 720, 220), "R-BRANCH": ("2911", 1470, 220), "R-ISP": ("2911", 360, 80),
                   "SW-HQ-1": ("2960-24TT", 260, 400), "SW-HQ-2": ("2960-24TT", 720, 400), "SW-BRANCH": ("2960-24TT", 1470, 400)}
    cables = [("R-ISP", "GigabitEthernet0/0", "R-HQ", "GigabitEthernet0/1", "cross"), ("R-HQ", "GigabitEthernet0/2", "R-CORE", "GigabitEthernet0/0", "cross"),
              ("R-CORE", "GigabitEthernet0/1", "R-BRANCH", "GigabitEthernet0/0", "cross"), ("R-CORE", "GigabitEthernet0/2", "R-BRANCH", "GigabitEthernet0/2", "cross"), ("R-HQ", "GigabitEthernet0/0", "SW-HQ-1", "GigabitEthernet0/1", "straight"),
              ("SW-HQ-1", "GigabitEthernet0/2", "SW-HQ-2", "GigabitEthernet0/2", "cross"), ("R-BRANCH", "GigabitEthernet0/1", "SW-BRANCH", "GigabitEthernet0/1", "straight"),
              ("R-ISP", "GigabitEthernet0/1", "ISP-WEB", "FastEthernet0", "cross")]

    def check(self):
        nets = [l["net"] for l in self.lans.values()] + list(self.links.values())
        for i, a in enumerate(nets):
            assert a.subnet_of(self.block), f"{a} is outside {self.block}"
            for b in nets[i + 1:]: assert not a.overlaps(b), f"{a} overlaps {b}"
        L = self.lans.values(); hosts = [l["hosts"] for l in L]
        assert all(10 <= h <= 200 for h in hosts), "guideline 5.2: host counts must be 10 to 200"
        assert max(hosts) >= 100 and min(hosts) <= 20, "guideline 5.2: need a LAN of 100+ and one of 20 or fewer"
        assert len({l["net"].prefixlen for l in L}) >= 3, "guideline 5.2: need at least 3 masks"
        for l in L: assert l["net"].num_addresses - 2 >= l["need"]
        assert len({l["vlan"] for l in L}) == len(hosts), "duplicate VLAN id"
        used = [h["ip"] for h in self.hosts.values() if h["ip"]] + [str(l["gw"]) for l in L]
        assert len(used) == len(set(used)), "duplicate host address"
        ports = [(h["sw"], h["port"]) for h in self.hosts.values()] + [p for c in self.cables for p in (c[:2], c[2:4])]
        assert len(ports) == len(set(ports)), "switch or router port used twice"
        for h in self.hosts.values():
            if h["ip"]: assert ip.ip_address(h["ip"]) in self.lans[h["lan"]]["net"]

    # ---------- IOS configuration ----------
    def _base(self, name):
        p = self.s["login"]
        return [f"hostname {name}", "no ip domain-lookup", "service password-encryption", f"enable secret {p['enable']}",
                f"username {p['user']} secret {p['ssh']}", f"banner motd #{BANNER}#", f"ip domain-name {self.s['domain']}",
                "crypto key generate rsa general-keys modulus 1024", "ip ssh version 2",
                "line console 0", f"password {p['console']}", "login", "logging synchronous", "exit"]
    def _vty(self, last):
        p = self.s["login"]
        return [c for r in last for c in (f"line vty {r}", f"password {p['vty']}", "login local", "transport input ssh", "exit")]
    @staticmethod
    def _if(name, net=None, host=None, desc=None, extra=(), up=True):
        c = [f"interface {name}"] + ([f"description {desc}"] if desc else []) + list(extra)
        if net: c.append(f"ip address {net[host]} {net.netmask}")
        return c + (["no shutdown"] if up else []) + ["exit"]
    @staticmethod
    def _wild(n, area): return f"network {n.network_address} {n.hostmask} area {area}"

    def config(self, name):
        I, L, K = self._if, self.lans, self.links
        hq = sorted((l for l in L.values() if l["site"] == "HQ"), key=lambda l: l["vlan"]); br = L["branch"]
        c = self._base(name)
        if name == "R-HQ":
            c += I("GigabitEthernet0/0", desc="Trunk to SW-HQ-1")
            for l in hq: c += I(f"GigabitEthernet0/0.{l['vlan']}", l["net"], 1, l["name"] + " gateway", [f"encapsulation dot1Q {l['vlan']}"], up=False)
            c += I("GigabitEthernet0/1", self.isp_link, 2, "eBGP link to ISP") + I("GigabitEthernet0/2", K["hq_core"], 1, "To R-CORE area 0")
            c += ["router ospf 1", "router-id 1.1.1.1"] + [self._wild(l["net"], 0) for l in hq] + [self._wild(K["hq_core"], 0)]
            c += [f"passive-interface GigabitEthernet0/0.{l['vlan']}" for l in hq] + ["exit"]
            c += [f"router bgp {self.asn}", "bgp router-id 1.1.1.1", f"neighbor {self.isp_link[1]} remote-as 100"]
            c += [f"network {l['net'].network_address} mask {l['net'].netmask}" for l in L.values()] + ["exit"]
        elif name == "R-CORE":
            c += I("GigabitEthernet0/0", K["hq_core"], 2, "To R-HQ area 0") + I("GigabitEthernet0/1", K["core_branch"], 1, "To R-BRANCH area 1")
            c += I("GigabitEthernet0/2", K["backup"], 1, "Backup to R-BRANCH", ["ip ospf cost 100"])
            c += ["router ospf 1", "router-id 2.2.2.2", self._wild(K["hq_core"], 0), self._wild(K["core_branch"], 1), self._wild(K["backup"], 1), "exit", f"ip route 0.0.0.0 0.0.0.0 {K['hq_core'][1]}"]
        elif name == "R-BRANCH":
            c += I("GigabitEthernet0/0", K["core_branch"], 2, "To R-CORE area 1") + I("GigabitEthernet0/1", br["net"], 1, "Branch LAN gateway")
            c += I("GigabitEthernet0/2", K["backup"], 2, "Backup to R-CORE", ["ip ospf cost 100"])
            c += ["router ospf 1", "router-id 3.3.3.3", self._wild(K["core_branch"], 1), self._wild(K["backup"], 1), self._wild(br["net"], 1), "passive-interface GigabitEthernet0/1", "exit", f"ip route 0.0.0.0 0.0.0.0 {K['core_branch'][1]}", f"ip route 0.0.0.0 0.0.0.0 {K['backup'][1]} 200"]
        elif name == "R-ISP":
            c += I("GigabitEthernet0/0", self.isp_link, 1, "eBGP link to R-HQ") + I("GigabitEthernet0/1", self.isp_lan, 1, "Internet web server LAN")
            c += ["router bgp 100", "bgp router-id 9.9.9.9", f"neighbor {self.isp_link[2]} remote-as {self.asn}", f"network {self.isp_lan.network_address} mask {self.isp_lan.netmask}", "exit"]
        else:
            vl = [br] if name == "SW-BRANCH" else hq
            for l in vl: c += [f"vlan {l['vlan']}", f"name {l['name']}", "exit"]
            for hn, h in self.hosts.items():
                if h["sw"] != name: continue
                x = [f"description {hn}", "switchport mode access", f"switchport access vlan {L[h['lan']]['vlan']}", "spanning-tree portfast"]
                if h["type"] == "pc": x += ["switchport port-security", "switchport port-security maximum 1", "switchport port-security mac-address sticky", "switchport port-security violation shutdown"]
                c += [f"interface {h['port']}"] + x + ["no shutdown", "exit"]
            allowed = ",".join(str(l["vlan"]) for l in hq)
            for port, to in {"SW-HQ-1": [("GigabitEthernet0/1", "R-HQ"), ("GigabitEthernet0/2", "SW-HQ-2")], "SW-HQ-2": [("GigabitEthernet0/2", "SW-HQ-1")]}.get(name, []):
                c += [f"interface {port}", f"description Trunk to {to}", "switchport mode trunk", f"switchport trunk allowed vlan {allowed}", "no shutdown", "exit"]
            if name == "SW-BRANCH": c += ["interface GigabitEthernet0/1", "description To R-BRANCH", "switchport mode access", f"switchport access vlan {br['vlan']}", "no shutdown", "exit"]
            m, n = (br, 3) if name == "SW-BRANCH" else (L["it"], 2 if name == "SW-HQ-1" else 3)
            c += [f"interface Vlan{m['vlan']}", "description Management", f"ip address {m['net'][n]} {m['net'].netmask}", "no shutdown", "exit", f"ip default-gateway {m['gw']}"]
        if name in ("R-HQ", "R-CORE", "R-BRANCH"):       # only IT Management may open a remote login
            n = L["it"]["net"]; c += [f"access-list 10 permit {n.network_address} {n.hostmask}", "access-list 10 deny any"]
            return c + self._vty(["0 4"])[:-1] + ["access-class 10 in", "exit", "end"]
        return c + self._vty(["0 4", "5 15"] if name.startswith("SW") else ["0 4"]) + ["end"]
