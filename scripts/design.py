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
        # every router-to-router link is a /30; Area 0 is a ring of four routers, Area 1 a triangle
        self.links = {k: take(30) for k in ("hq_core", "hq2_core2", "core_core2", "core_branch", "core2_clinic", "branch_clinic")}
        self.isp_link, self.isp_lan = ip.ip_network("203.0.113.0/30"), ip.ip_network("198.51.100.0/24")
        self.web_name, self.isp_name = "www." + s["domain"], "www.isp-test.com"
        self.hosts = self._hosts(); self.check()

    def at(self, lan, n): return str(self.lans[lan]["net"][n])

    PC_HOSTS = (11, 12, 10)        # PC1, PC2, PC3; the top of each HQ subnet is kept for the two HQ routers

    def _hosts(self):
        """name -> type, lan, address (None = DHCP), switch, switch port, x, y"""
        h = {}
        def add(name, typ, lan, n, sw, port, x, y):
            h[name] = dict(type=typ, lan=lan, ip=self.at(lan, n) if n else None, sw=sw, port=port, x=x, y=y)
        def pcs(prefix, lan, sw, first, x, y, dhcp=False):
            for i, n in enumerate(self.PC_HOSTS): add(f"{prefix}-PC{i + 1}", "pc", lan, None if dhcp else n, sw, f"FastEthernet0/{first + i}", x + 100 * i, y)
        pcs("LAB", "lab", "SW-HQ-1", 1, 40, 640); pcs("RECORDS", "records", "SW-HQ-1", 4, 340, 640)
        add("RECORDS-PRINTER", "printer", "records", 20, "SW-HQ-1", "FastEthernet0/7", 640, 640)
        pcs("ADMIN", "admin", "SW-HQ-2", 1, 760, 640); pcs("IT", "it", "SW-HQ-2", 4, 1060, 640); pcs("PHARMACY", "pharmacy", "SW-HQ-2", 7, 1360, 640)
        pcs("RADIOLOGY", "radiology", "SW-HQ-3", 1, 280, 800); pcs("BLOODBANK", "bloodbank", "SW-HQ-3", 4, 600, 800)
        for i, (name, n) in enumerate((("WEB-SERVER", 3), ("DNS-SERVER", 2), ("APP-SERVER", 4))): add(name, "server", "servers", n, "SW-HQ-1", f"FastEthernet0/{21 + i}", 60, 240 + 90 * i)
        pcs("BRANCH", "branch", "SW-BRANCH", 1, 1480, 240, dhcp=True)
        add("BRANCH-PRINTER", "printer", "branch", 5, "SW-BRANCH", "FastEthernet0/4", 1790, 240)
        add("DHCP-SERVER", "server", "branch", 2, "SW-BRANCH", "FastEthernet0/24", 1830, 120)
        pcs("CLINIC", "clinic", "SW-CLINIC", 1, 1480, 500)
        return h

    # device -> model, x, y
    net_devices = {"R-ISP": ("2911", 420, 60), "R-HQ": ("2911", 420, 200), "R-HQ-2": ("2911", 760, 200), "R-CORE": ("2911", 1060, 120), "R-CORE-2": ("2911", 1060, 380),
                   "R-BRANCH": ("2911", 1360, 120), "R-CLINIC": ("2911", 1360, 380),
                   "SW-HQ-1": ("2960-24TT", 300, 400), "SW-HQ-2": ("2960-24TT", 760, 400), "SW-HQ-3": ("2960-24TT", 530, 540),
                   "SW-BRANCH": ("2960-24TT", 1620, 120), "SW-CLINIC": ("2960-24TT", 1620, 380)}
    G = "GigabitEthernet0/"
    cables = [("R-ISP", G + "0", "R-HQ", G + "1", "cross"), ("R-ISP", G + "1", "ISP-WEB", "FastEthernet0", "cross"),
              ("R-HQ", G + "2", "R-CORE", G + "0", "cross"), ("R-HQ-2", G + "1", "R-CORE-2", G + "0", "cross"), ("R-CORE", G + "2", "R-CORE-2", G + "2", "cross"),
              ("R-CORE", G + "1", "R-BRANCH", G + "0", "cross"), ("R-CORE-2", G + "1", "R-CLINIC", G + "0", "cross"), ("R-BRANCH", G + "2", "R-CLINIC", G + "2", "cross"),
              ("R-HQ", G + "0", "SW-HQ-1", G + "1", "straight"), ("R-HQ-2", G + "0", "SW-HQ-2", G + "1", "straight"),
              ("SW-HQ-1", G + "2", "SW-HQ-2", G + "2", "cross"), ("SW-HQ-1", "FastEthernet0/24", "SW-HQ-3", G + "1", "cross"), ("SW-HQ-2", "FastEthernet0/24", "SW-HQ-3", G + "2", "cross"),
              ("R-BRANCH", G + "1", "SW-BRANCH", G + "1", "straight"), ("R-CLINIC", G + "1", "SW-CLINIC", G + "1", "straight")]
    trunks = {"SW-HQ-1": [(G + "1", "R-HQ"), (G + "2", "SW-HQ-2"), ("FastEthernet0/24", "SW-HQ-3")],
              "SW-HQ-2": [(G + "1", "R-HQ-2"), (G + "2", "SW-HQ-1"), ("FastEthernet0/24", "SW-HQ-3")],
              "SW-HQ-3": [(G + "1", "SW-HQ-1"), (G + "2", "SW-HQ-2")]}
    # router -> (router id, [(interface, link, host index, area, description)])
    routers = {"R-HQ": ("1.1.1.1", [("2", "hq_core", 1, 0, "To R-CORE area 0")]),
               "R-HQ-2": ("4.4.4.4", [("1", "hq2_core2", 1, 0, "To R-CORE-2 area 0")]),
               "R-CORE": ("2.2.2.2", [("0", "hq_core", 2, 0, "To R-HQ area 0"), ("2", "core_core2", 1, 0, "To R-CORE-2 area 0"), ("1", "core_branch", 1, 1, "To R-BRANCH area 1")]),
               "R-CORE-2": ("5.5.5.5", [("0", "hq2_core2", 2, 0, "To R-HQ-2 area 0"), ("2", "core_core2", 2, 0, "To R-CORE area 0"), ("1", "core2_clinic", 1, 1, "To R-CLINIC area 1")]),
               "R-BRANCH": ("3.3.3.3", [("0", "core_branch", 2, 1, "To R-CORE area 1"), ("2", "branch_clinic", 1, 1, "To R-CLINIC area 1")]),
               "R-CLINIC": ("6.6.6.6", [("0", "core2_clinic", 2, 1, "To R-CORE-2 area 1"), ("2", "branch_clinic", 2, 1, "To R-BRANCH area 1")])}
    # router -> [(link, host index of the next hop, administrative distance)]; the second route of a site router is a floating backup
    defaults = {"R-CORE": [("hq_core", 1, 1)], "R-CORE-2": [("core_core2", 1, 1)], "R-HQ-2": [("hq2_core2", 2, 1)],
                "R-BRANCH": [("core_branch", 1, 1), ("branch_clinic", 2, 200)], "R-CLINIC": [("core2_clinic", 1, 1), ("branch_clinic", 1, 200)]}
    def hq_ip(self, lan, router): return self.lans[lan]["net"][-2 if router == "R-HQ" else -3]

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
        used += [str(self.hq_ip(k, r)) for k, l in self.lans.items() if l["site"] == "HQ" for r in ("R-HQ", "R-HQ-2")]
        used += [str(self.lans["it"]["net"][n]) for n in (2, 3, 4)] + [str(self.lans[k]["net"][3]) for k in ("branch", "clinic")]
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
        hq = sorted((l for l in L.values() if l["site"] == "HQ"), key=lambda l: l["vlan"])
        site = {"R-BRANCH": L["branch"], "R-CLINIC": L["clinic"]}
        c = self._base(name)
        if name in ("R-HQ", "R-HQ-2"):
            other = "SW-HQ-1" if name == "R-HQ" else "SW-HQ-2"
            c += I("GigabitEthernet0/0", desc=f"Trunk to {other}")
            for l in hq:
                n = l["net"]; hsrp = [f"encapsulation dot1Q {l['vlan']}", f"ip address {self.hq_ip(l['key'], name)} {n.netmask}", f"standby {l['vlan']} ip {l['gw']}"]
                hsrp += ([f"standby {l['vlan']} priority 110"] if name == "R-HQ" else []) + [f"standby {l['vlan']} preempt"]
                c += I(f"GigabitEthernet0/0.{l['vlan']}", desc=l["name"] + " gateway (HSRP)", extra=hsrp, up=False)
            if name == "R-HQ": c += I("GigabitEthernet0/1", self.isp_link, 2, "eBGP link to ISP")
        if name in self.routers:
            rid, links = self.routers[name]
            for i, k, n, area, desc in links: c += I("GigabitEthernet0/" + i, K[k], n, desc)
            if name in site: c += I("GigabitEthernet0/1", site[name]["net"], 1, site[name]["label"] + " gateway")
            c += ["router ospf 1", f"router-id {rid}"] + [self._wild(K[k], area) for _, k, _, area, _ in links]
            if name in ("R-HQ", "R-HQ-2"): c += [self._wild(l["net"], 0) for l in hq] + [f"passive-interface GigabitEthernet0/0.{l['vlan']}" for l in hq]
            if name in site: c += [self._wild(site[name]["net"], 1), "passive-interface GigabitEthernet0/1"]
            c += ["exit"] + [f"ip route 0.0.0.0 0.0.0.0 {K[k][n]}" + (f" {ad}" if ad != 1 else "") for k, n, ad in self.defaults.get(name, [])]
        if name == "R-HQ":
            c += [f"router bgp {self.asn}", "bgp router-id 1.1.1.1", f"neighbor {self.isp_link[1]} remote-as 100"]
            c += [f"network {l['net'].network_address} mask {l['net'].netmask}" for l in L.values()] + ["exit"]
        elif name == "R-ISP":
            c += I("GigabitEthernet0/0", self.isp_link, 1, "eBGP link to R-HQ") + I("GigabitEthernet0/1", self.isp_lan, 1, "Internet web server LAN")
            c += ["router bgp 100", "bgp router-id 9.9.9.9", f"neighbor {self.isp_link[2]} remote-as {self.asn}", f"network {self.isp_lan.network_address} mask {self.isp_lan.netmask}", "exit"]
        elif name.startswith("SW"):
            local = {"SW-BRANCH": L["branch"], "SW-CLINIC": L["clinic"]}.get(name)
            vl = [local] if local else hq
            for l in vl: c += [f"vlan {l['vlan']}", f"name {l['name']}", "exit"]
            if not local:
                vids = ",".join(str(l["vlan"]) for l in hq)
                c += [f"spanning-tree vlan {vids} priority {dict(zip(('SW-HQ-1', 'SW-HQ-2'), (4096, 8192))).get(name, 32768)}"]
            for hn, h in self.hosts.items():
                if h["sw"] != name: continue
                x = [f"description {hn}", "switchport mode access", f"switchport access vlan {L[h['lan']]['vlan']}", "spanning-tree portfast"]
                if h["type"] == "pc": x += ["switchport port-security", "switchport port-security maximum 1", "switchport port-security mac-address sticky", "switchport port-security violation shutdown"]
                c += [f"interface {h['port']}"] + x + ["no shutdown", "exit"]
            for port, to in self.trunks.get(name, []):
                c += [f"interface {port}", f"description Trunk to {to}", "switchport mode trunk", f"switchport trunk allowed vlan {vids}", "no shutdown", "exit"]
            if local: c += ["interface GigabitEthernet0/1", "description To " + name.replace("SW", "R"), "switchport mode access", f"switchport access vlan {local['vlan']}", "no shutdown", "exit"]
            m, n = (local, 3) if local else (L["it"], {"SW-HQ-1": 2, "SW-HQ-2": 3, "SW-HQ-3": 4}[name])
            c += [f"interface Vlan{m['vlan']}", "description Management", f"ip address {m['net'][n]} {m['net'].netmask}", "no shutdown", "exit", f"ip default-gateway {m['gw']}"]
        if name in self.routers:       # only IT Management may open a remote login
            n = L["it"]["net"]; c += [f"access-list 10 permit {n.network_address} {n.hostmask}", "access-list 10 deny any"]
            return c + self._vty(["0 4"])[:-1] + ["access-class 10 in", "exit", "end"]
        return c + self._vty(["0 4", "5 15"] if name.startswith("SW") else ["0 4"]) + ["end"]
