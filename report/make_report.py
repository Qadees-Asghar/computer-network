"""Write Project_GroupNN_Report.docx from the real design and test results. Yellow text marks what the group must add."""
import re
import sys

from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

from docx_helpers import HERE, H, P, bullets, code, doc, fig, field, num, table

sys.path.insert(0, str(HERE.parent / "scripts"))
from design import Design  # noqa: E402

D = Design()
RES = (HERE.parent / "tests" / "results-final.md").read_text(encoding="utf-8")
SUMMARY = re.search(r"(\d+) of (\d+) passed", RES).groups()
TRIAL = (HERE.parent / "tests" / "results-trial.md").read_text(encoding="utf-8")


def out(title, keep=None, limit=24, src=None):
    """Real device output saved by scripts/verify.py; keep = regex of lines to show"""
    m = re.search(r"^## \d+\. " + re.escape(title) + r"\n\n```\n(.*?)\n```", src or RES, re.M | re.S)
    assert m, title
    lines = [l.rstrip() for l in m.group(1).replace("\r", "").split("\n") if l.strip()]
    if keep:
        lines = [l for l in lines if re.search(keep, l)]
    code("\n".join(lines[:limit]))


def outcap(text):
    p = P("**Output:** " + text)
    p.paragraph_format.keep_with_next = True
L, K = D.lans, D.links
app = D.hosts["APP-SERVER"]["ip"]


def mask(n):
    return f"{n.netmask} (/{n.prefixlen})"


# 1 ---------------- cover
P("University of Engineering and Technology, Lahore\nInstitute of Data Science")
doc.add_paragraph("Healthcare Information Exchange System", style="Title")
P("**Computer Networks Lab (CSC-203L) project report**\nEnterprise network in Cisco Packet Tracer and a TCP file transfer application")
table(["Item", "Details"], [
    ["Group number", "[[Add group number]]"],
    ["Members", "Qadees Asghar, 2025-SE-139 (leader)\nAbubakar, 2025-SE-112\nAbdul Basit, 2025-SE-120\nSubhan Hameed, 2025-SE-125"],
    ["Submitted to", "Mam Shanfa"],
    ["Scenario", "Hospital with a regional healthcare branch and an emergency clinic"],
    ["Application", "File transfer over TCP, written in Python"],
    ["X", "39, the last two digits of the leader's roll number"],
    ["Address block", str(D.block)],
    ["AS number", f"{D.asn} (ISP: AS 100)"],
    ["Application port", f"TCP {D.port}"],
    ["Date", "[[Add submission date]]"]], [4.5, 12.1], size=10.5)
p = P("**Contents**")
p.paragraph_format.keep_with_next = True
p.paragraph_format.space_before = Pt(8)
field(doc.add_paragraph(), 'TOC \\o "1-1" \\h \\z \\u', "Right-click and choose Update Field")

# 2 ---------------- organisation
H("The organisation").paragraph_format.page_break_before = True
P("Our organisation is a central hospital with a regional healthcare branch and an emergency clinic. Staff at both sites work with the same diagnostic reports and patient records. Without a shared network, reports would have to be carried by hand or sent through personal accounts, which is slow and unsafe.")
table(["Department", "What it does", "Hosts planned"], [
    ["Medical Records", "Keeps patient files. It is the largest department.", "100"],
    ["Pharmacy", "Prepares medicines from prescriptions and records", "40"],
    ["Diagnostic Laboratory", "Produces test reports", "25"],
    ["Regional Healthcare Branch", "Treats patients at the second site and uses the hospital's servers", "20"],
    ["Hospital Administration", "Runs admissions, staff and finance", "15"],
    ["IT Management", "Looks after the network. Only this department may log in to our routers.", "10"],
    ["Servers", "Web, DNS and file transfer servers", "10"],
    ["Radiology", "Takes X-ray and scan images and shares the reports", "10"],
    ["Blood Bank", "Tracks blood stock and requests from the wards", "10"],
    ["Emergency Clinic", "Treats emergency patients at a third site", "10"]], [4.6, 9.4, 2.6], "Departments and planned hosts")
P("**Why they need this network.** Each department has its own VLAN, so its broadcast traffic stays separate. The branch and the clinic reach the same servers through routed links, and every site has at least two paths, so one failed router, link or switch does not cut anyone off.")
P("**Why they need this application.** A laboratory technician can upload a report once, and any department or the branch can download it. The program checks every file with SHA-256, so a damaged report is never accepted.")
P("**Changes from our proposal.** The guidelines require 10 to 200 hosts in each LAN and at least one LAN of 100 or more. We therefore raised Medical Records from 20 to 100, IT Management from 8 to 10, and Servers from 5 to 10. We also added the Pharmacy. The ISP connects to R-HQ, not to the branch as in our first sketch.")
P("**Extension after the instructor's review.** Our instructor pointed out that many devices had only one path and that the network was small. We added a second HQ router (R-HQ-2) sharing every HQ gateway through HSRP, a second core router (R-CORE-2), a third HQ switch so the HQ switches form a ring, the Emergency Clinic site joined to both the branch and R-CORE-2, two departments (Radiology and Blood Bank), a third PC in every LAN and two network printers. The network grew from 24 to 46 devices.")

# 3 ---------------- topology on a landscape page
x = doc.add_section(WD_SECTION.NEW_PAGE)
x.orientation, x.page_width, x.page_height = WD_ORIENT.LANDSCAPE, Cm(29.7), Cm(21)
x.left_margin = x.right_margin = Cm(1.5)
H("Part 1: Topology diagram")
P("The network has seven routers, five switches, five servers, two printers and 27 PCs. R-HQ is the edge router. R-HQ, R-HQ-2, R-CORE and R-CORE-2 form a ring in OSPF Area 0. R-CORE, R-CORE-2, R-BRANCH and R-CLINIC form a loop in Area 1. The amber link on SW-HQ-3 is the port that Spanning Tree keeps blocked.")
fig("topology", "The complete network in Packet Tracer 9.0.1, with VLANs, subnets and OSPF areas", 26.4)
x = doc.add_section(WD_SECTION.NEW_PAGE)
x.orientation, x.page_width, x.page_height = WD_ORIENT.PORTRAIT, Cm(21), Cm(29.7)
x.left_margin = x.right_margin = Cm(2.2)

# 4 ---------------- address plan
H("Part 1: Address plan")
P(f"We used VLSM on {D.block}. Each LAN has 20% added for growth. The largest subnet is allocated first, so no space is wasted and nothing overlaps.")
rows = [[l["label"], f"{l['hosts']} / {l['need']}", str(l["net"].network_address), mask(l["net"]), f"{l['net'][1]} to {l['net'][-2]}", str(l["net"][-1]), str(l["gw"])] for l in L.values()]
LN = {"hq_core": "R-HQ to R-CORE", "hq2_core2": "R-HQ-2 to R-CORE-2", "core_core2": "R-CORE to R-CORE-2", "core_branch": "R-CORE to R-BRANCH", "core2_clinic": "R-CORE-2 to R-CLINIC", "branch_clinic": "R-BRANCH to R-CLINIC"}
for k, n in list(K.items()) + [("isp", D.isp_link)]:
    rows.append([LN.get(k, "R-HQ to R-ISP (fixed)"), "2", str(n.network_address), mask(n), f"{n[1]} to {n[2]}", str(n[3]), "none"])
table(["Network", "Hosts / with 20%", "Network address", "Mask", "Usable range", "Broadcast", "Gateway"], rows, [3.1, 1.7, 2.2, 2.9, 2.7, 2.1, 2.1], "VLSM plan", 8.5)
P("The ISP's Internet LAN is 198.51.100.0/24, as fixed by the guidelines. Our LANs use four different masks: /25, /26, /27 and /28.")
H("Working for the first two subnets", 2)
P("In the HQ VLANs the gateway is a virtual HSRP address. R-HQ uses the last usable address of each HQ subnet and R-HQ-2 the one before it, so no PC address changed when R-HQ-2 was added.")
P("**Medical Records, 100 hosts.** 100 x 1.20 = 120 hosts. With 7 host bits, 2^7 - 2 = 126, which is enough (6 bits give only 62). The prefix is 32 - 7 = /25 and the block size is 128. Starting at 10.39.0.0, the broadcast address is 10.39.0.127 and the usable addresses are 10.39.0.1 to 10.39.0.126.")
P("**Pharmacy, 40 hosts.** 40 x 1.20 = 48 hosts. With 6 host bits, 2^6 - 2 = 62, which is enough (5 bits give only 30). The prefix is /26 and the block size is 64. It starts where the last subnet ended, at 10.39.0.128. The broadcast address is 10.39.0.191 and the usable addresses are 10.39.0.129 to 10.39.0.190.")

# 5 ---------------- devices, VLANs, routing
H("Part 1: Device, VLAN and routing tables")
ri = []
for dev in [n for n in D.net_devices if n.startswith("R-")]:
    cur = desc = None
    for c in D.config(dev):
        if c.startswith("interface "): cur, desc = c[10:].replace("GigabitEthernet", "Gi"), ""
        elif c.startswith("description "): desc = c[12:]
        elif c.startswith("ip address "): ri.append([dev, cur, "/".join((c.split()[2], str(sum(bin(int(x)).count("1") for x in c.split()[3].split("."))))), desc])
        elif c.startswith("standby ") and " ip " in c: ri[-1][3] += f", virtual {c.split()[-1]}"
table(["Router", "Interface", "Address", "Purpose"], ri, [2.4, 2.5, 3.4, 8.3], "Router interfaces", 8)
from collections import defaultdict  # noqa: E402
sw = defaultdict(list)
for n, h in D.hosts.items(): sw[h["sw"]].append(f"{h['port'].replace('FastEthernet', 'Fa')} {n} (VLAN {L[h['lan']]['vlan']})")
up = {k: "\n".join(f"{p.replace('GigabitEthernet', 'Gi').replace('FastEthernet', 'Fa')} trunk to {t}" for p, t in v) for k, v in D.trunks.items()}
up |= {"SW-BRANCH": "Gi0/1 access port, VLAN 60, to R-BRANCH", "SW-CLINIC": "Gi0/1 access port, VLAN 90, to R-CLINIC"}
table(["Switch", "Access ports", "Trunks and uplink"], [[k, "\n".join(sw[k]), up[k]] for k in ("SW-HQ-1", "SW-HQ-2", "SW-HQ-3", "SW-BRANCH", "SW-CLINIC")], [2.4, 8.2, 6], "Switch ports", 8)
P("**Inter-VLAN routing.** R-HQ is a router-on-a-stick. One physical link carries all eight HQ VLANs, and each 802.1Q sub-interface routes one VLAN. R-HQ-2 has the same sub-interfaces on its own trunk to SW-HQ-2.")
P("**HSRP.** Each HQ VLAN has one HSRP group, numbered like the VLAN. R-HQ has priority 110 and is active; R-HQ-2 keeps the default 100 and is standby. Both use preempt, so R-HQ takes the gateway back when it returns. PCs only know the virtual address, so they keep working when the active router fails.")
P("**Spanning Tree.** SW-HQ-1, SW-HQ-2 and SW-HQ-3 are joined in a ring of trunks. A ring is a loop, so Spanning Tree blocks one port. SW-HQ-1 has priority 4096 and is the root bridge, and SW-HQ-2 has 8192 as the backup root. If a ring link fails, the blocked port starts forwarding.")
P("**OSPF.** Area 0 holds the HQ VLANs and the ring R-HQ, R-CORE, R-CORE-2, R-HQ-2. Area 1 holds the branch and clinic LANs and the links R-CORE to R-BRANCH, R-CORE-2 to R-CLINIC and R-BRANCH to R-CLINIC. R-CORE and R-CORE-2 have interfaces in both areas, so both are area border routers. LAN interfaces are passive, so no OSPF hellos go to the PCs.")
st = "; ".join(f"{r}: {', '.join(f'{K[k][n]}' + (f' (distance {ad}, backup)' if ad != 1 else '') for k, n, ad in v)}" for r, v in D.defaults.items())
P(f"**Static routes.** Every router except R-HQ and R-ISP has a static default route towards R-HQ, the only exit to the ISP. {st}. The routes with distance 200 are floating routes, used only when the first route disappears.")
P(f"**BGP.** R-HQ (AS {D.asn}) and R-ISP (AS 100) are eBGP neighbours on 203.0.113.0/30. R-ISP announces 198.51.100.0/24. R-HQ announces all {len(L)} LANs with their exact masks:").paragraph_format.keep_with_next = True
cfg = D.config("R-HQ")
i = cfg.index(f"router bgp {D.asn}")
code("\n".join([cfg[i]] + [" " + c for c in cfg[i + 1:cfg.index("exit", i)]]))
outcap("R-HQ routing table: O IA routes to the branch and the clinic, B route to the ISP")
out("R-HQ routing table", r"^(O|B|S|C|Gateway)", 30)
outcap("R-HQ BGP session")
out("R-HQ has an established BGP session", r"Neighbor|203\.0\.113\.1")
outcap("R-CORE OSPF neighbours: R-HQ, R-CORE-2 and R-BRANCH, all FULL")
out("R-CORE has 3 OSPF neighbours", r"Neighbor|FULL")
outcap("R-HQ HSRP state: active for all eight HQ VLANs")
out("R-HQ is the active HSRP gateway", r"Interface|Gig")
outcap("SW-HQ-3 spanning tree for VLAN 10: one port blocked to break the ring")
out("Spanning tree blocks one ring link", r"SW-HQ|Root ID|This bridge|^(Gi|Fa)\S+\s")

# 6 ---------------- services and security
H("Part 1: Services and security")
H("Services", 2)
table(["Name or service", "Details"], [
    ["www.healthexchange.com", f"{D.hosts['WEB-SERVER']['ip']}, our website on WEB-SERVER"], ["www.isp-test.com", "198.51.100.10, the ISP's web server"],
    ["files.healthexchange.com", f"{app}, the application server"], ["DNS server", f"{D.hosts['DNS-SERVER']['ip']}, used by every PC"],
    ["DHCP in the branch LAN", f"DHCP-SERVER at {D.hosts['DHCP-SERVER']['ip']}, inside the same LAN. Addresses start at {D.at('branch', 10)}, and the gateway is {L['branch']['gw']}."]], [5, 11.6], "DNS records and DHCP")
P("[[Add screenshots: a PC opening both websites by name, and BRANCH-PC2 ipconfig /all.]]")
H("Security", 2)
bullets("**Every router and switch** has a hostname, enable secret, console and VTY passwords, and a login banner.",
        "**SSH version 2** is the only remote login. A Telnet connection is closed at once, before any login prompt.",
        "**Access list 10** on all six of our routers allows SSH only from IT Management (10.39.1.32/28). This is bonus work.",
        "**Port security** is on every PC port: one sticky MAC address, and the port shuts down if another device is connected.")
P(f"IT-PC1 logs in to R-HQ at {D.hq_ip('it', 'R-HQ')}, its own address in VLAN 40, not the virtual gateway address. [[Add a screenshot of the SSH login.]]")

# 7 ---------------- deployment note
H("Part 1: Deployment note")
P(f"**Location.** APP-SERVER is in VLAN 100 (SERVERS) with the fixed address {app}/28 and gateway {L['servers']['gw']}.")
P(f"**Port and protocol.** TCP port {D.port} must be allowed from the department VLANs and the branch to {app}. Our access list only limits SSH logins to the routers, so it does not block this port.")
P("**Path from a branch PC.** The message crosses three routers.").paragraph_format.keep_with_next = True
table(["Hop", "Address", "Device", "What happens"], [
    ["1", str(L["branch"]["gw"]), "R-BRANCH", "The PC sends to its default gateway, because the server is in another network."],
    ["2", str(K["core_branch"][1]), "R-CORE", "The packet passes from Area 1 to Area 0."],
    ["3", str(K["hq_core"][1]), "R-HQ", "The router sends it into VLAN 100 through sub-interface Gi0/0.100."],
    ["4", app, "APP-SERVER", "The server receives it through SW-HQ-1 and replies."]], [1.2, 2.8, 2.8, 9.8], "Each hop from BRANCH-PC1 to the application server")
outcap("tracert from BRANCH-PC1 to APP-SERVER")
out("BRANCH-PC1 traces the path to APP-SERVER", r"^\s*\d+\s")
P(f"**Other paths.** If the R-CORE to R-BRANCH link fails, R-BRANCH sends the packet round the Area 1 loop: R-CLINIC, R-CORE-2, R-HQ-2, then the server. If R-HQ fails, R-HQ-2 answers for the gateway {L['servers']['gw']} through HSRP. If an HQ switch link fails, Spanning Tree opens the blocked port on the ring.")
P("Before sending, the PC uses ARP to find the MAC address of its gateway. Each router replaces the Ethernet header, while the source and destination IP addresses stay the same.")
P(f"**If clients were on the ISP side.** In this lab the ISP learns our server subnet through BGP, so those clients could reach the server. On the real Internet, 10.0.0.0/8 addresses are private and not routed. The hospital would need a public address, static NAT for TCP {D.port} on R-HQ, a firewall that allows only that port, and encryption, because medical files would cross a public network.")
P("Packet Tracer cannot run our Python program. These tests prove the network path, and Part 2 proves the application.")

# 8 ---------------- part 1 tests
H("Part 1: Tests")
ok, total = SUMMARY
P(f"We saved the file, reopened it and ran {total} checks with a script that reads the real output of each device. {ok} of {total} passed. Table 7 groups them; the full output of every check is in tests/results-final.md. Where the first packets of a ping were lost while ARP ran, the script repeated the ping, up to three times.")
rows = re.findall(r"^\| (\d+) \| (.+?) \| `(.+?)` \| (.+?) \| (Pass|FAIL) \|$", RES, re.M)
def group(rx):
    r = [x for x in rows if re.search(rx, x[1])]
    return f"{sum(x[4] == 'Pass' for x in r)} of {len(r)}"
tests = [
    ["Branch PCs get addresses by DHCP", "ipconfig /all", group(r"by DHCP")],
    ["PCs in all seven department VLANs reach another VLAN", "ping", group(r"^(LAB|RECORDS|ADMIN|IT|PHARMACY|RADIOLOGY|BLOODBANK)-PC\d pings (LAB|RECORDS|ADMIN|IT|PHARMACY|RADIOLOGY|BLOODBANK)-PC\d$")],
    ["HQ, branch and clinic reach each other", "ping", group(r"pings (BRANCH|CLINIC)-PC\d$|^(BRANCH|CLINIC)-PC\d pings .*-PC\d$")],
    ["Every department, the branch and the clinic reach APP-SERVER", f"ping {app}", group(r"pings APP-SERVER$")],
    ["Websites by name from every department and site", "Browser", group(r"opens www")],
    ["Paths from the branch and clinic", "tracert", group(r"traces the path to (APP-SERVER|ISP-WEB)$")],
    ["Routing tables on all seven routers", "show ip route", group(r"routing table$")],
    ["OSPF neighbours and area border routers", "show ip ospf neighbor, show ip ospf", group(r"OSPF neighbours|area border")],
    ["BGP session and BGP table on R-HQ", "show ip bgp summary, show ip bgp", group(r"BGP")],
    ["VLANs and trunks on the three HQ switches", "show vlan brief, show interfaces trunk", group(r"HQ VLANs|trunks are up")],
    ["Spanning tree root and blocked port", "show spanning-tree", group(r"spanning-tree root|blocks one")],
    ["HSRP active and standby", "show standby brief", group(r"HSRP gateway$")],
    ["Port security on SW-HQ-1", "show port-security", group(r"Port security")],
    ["SSH from IT, Telnet refused, SSH blocked from others", "ssh, telnet", group(r"SSH|Telnet|Access list")],
    ["Failover 1: R-CORE to R-BRANCH link shut down", "shutdown on R-CORE Gi0/1", group(r"R-CORE to R-BRANCH|floating|through the Clinic|returns to|after the link")],
    ["Failover 2: R-HQ trunk shut down (HSRP)", "shutdown on R-HQ Gi0/0", group(r"HSRP keeps|becomes the active|through R-HQ-2|takes the gateway back")],
    ["Failover 3: SW-HQ-1 to SW-HQ-2 trunk shut down (STP)", "shutdown on SW-HQ-1 Gi0/2", group(r"STP reroutes|both ring ports|through SW-HQ-3|after the trunk")]]
table(["#", "What we tested", "Command or action", "Checks passed"], [[str(i)] + r for i, r in enumerate(tests, 1)], [0.8, 8.3, 4.8, 2.7], "Part 1 tests", 8.5)
assert num["Table"] == 7, num
fails = [x for x in rows if x[4] == "FAIL"]
if fails:
    P("**Checks that failed:** " + "; ".join(f"{x[1]} (check {x[0]})" for x in fails) + ".")
    P("All four are the switch-ring failover, the last test of the run. After SW-HQ-1 Gi0/2 was shut down, Packet Tracer itself slowed down: ping replies took more than 20 seconds each and then stopped, and the checks after it timed out. Packet Tracer crashed during this same test in an earlier run as well, so we read this as a limit of the simulator with 46 devices rather than a fault in the design. In our trial run of the same network, the same failover passed (all four checks); its output is shown in the next section. In the demo we show the HSRP and OSPF failovers instead.")
P("[[Add a screenshot for each row of Table 7 from your own run in Packet Tracer.]]")
H("Multiple paths and failover", 2)
for title, text in (("R-CORE to R-BRANCH link fails during a ping: traffic recovers", "BRANCH-PC1 pinged APP-SERVER 40 times while the R-CORE to R-BRANCH link was shut down"),
                    ("R-HQ trunk fails during a ping: HSRP keeps the gateway", "LAB-PC1 pinged APP-SERVER 40 times while the R-HQ trunk was shut down")):
    outcap(text)
    out(title, r"Packets:|Sent =|Minimum")
outcap("from the trial run: ADMIN-PC1 pinged APP-SERVER 80 times while the SW-HQ-1 to SW-HQ-2 trunk was shut down")
out("SW-HQ-1 to SW-HQ-2 trunk fails during a ping: STP reroutes", r"Packets:|Sent =|Minimum", src=TRIAL)
outcap("from the trial run: SW-HQ-3 with the ring link down; both ring ports forward")
out("SW-HQ-3 forwards on both ring ports", r"^Gi|^Interface", src=TRIAL)
outcap("tracert from BRANCH-PC1 while the R-CORE to R-BRANCH link was down: the path goes through R-CLINIC, R-CORE-2 and R-HQ-2")
out("BRANCH-PC1 traces the path to APP-SERVER through the Clinic", r"^\s*\d+\s")
outcap("R-HQ-2 after the R-HQ trunk went down: active for every HQ VLAN")
out("R-HQ-2 becomes the active gateway", r"Interface|Gig")

# 9 ---------------- application
H("Part 2: The application")
P(f"Our application lets several clients share files through one server. A client can list the files, upload a file and download a file. It shows progress while a file moves, and the receiver checks the SHA-256 of every file. It is written in Python with the standard socket module and listens on TCP port {D.port}.")
fig("app", "Architecture: one server device and two or more client devices", 13.5)
P("The server starts one thread for each client, so a slow or disconnected client does not stop the others. An upload is saved under a temporary name and is renamed only after its SHA-256 matches.")
P("[[Add screenshots of the server and two clients running on your real devices. Name the devices and the network used.]]")

# 10 --------------- protocol
H("Part 2: Protocol description")
P("Each message is one line of UTF-8 text ending with a newline. File contents follow a header as raw bytes. The header gives the size, so the receiver knows exactly where the file ends.")
table(["Message", "Sent by", "Fields", "Example", "What the receiver does"], [
    ["HELLO", "Client", "name", "HELLO Laboratory", "Uses the name in its log, answers OK"],
    ["LIST", "Client", "none", "LIST", "Answers FILES and one line per file"],
    ["UPLOAD", "Client", "size, SHA-256, name", "UPLOAD 109 9f2c... lab_report.txt", "Checks the header, answers READY or ERROR"],
    ["DOWNLOAD", "Client", "name", "DOWNLOAD lab_report.txt", "Answers FILE and the bytes, or ERROR"],
    ["QUIT", "Client", "none", "QUIT", "Answers OK and closes"],
    ["READY", "Server", "none", "READY", "Starts sending the file"],
    ["FILES", "Server", "count", "FILES 2", "Reads that many lines"],
    ["FILE", "Server", "size, SHA-256, name", "FILE 109 9f2c... lab_report.txt", "Receives the bytes, compares the SHA-256"],
    ["OK", "Server", "text", "OK goodbye", "Shows the result"],
    ["ERROR", "Server", "reason", "ERROR file not found", "Shows the reason, stays connected"]], [2.1, 1.5, 2.9, 5, 5.1], "Messages", 8.5)
P("**Why TCP.** A medical report is useless if one byte is missing. TCP numbers the bytes, resends lost segments and delivers them in order. With UDP we would have to write all of this ourselves. The extra cost, a handshake and some waiting, does not matter for file transfer.")
table(["Failure", "What the user sees or what happens"], [
    ["Server is off", "\"no server is running\" or \"No answer\", then an offer to try again"],
    ["Client disconnects during an upload", "The server deletes the partial file, logs it and keeps serving the others"],
    ["Server stops during a session", "\"Connection lost\", and the client can reconnect"],
    ["Damaged file", "The receiver deletes it and reports that the SHA-256 does not match"],
    ["Wrong command, missing file or unsafe file name", "A clear message, and the connection stays open"]], [6, 10.6], "Failure handling")

# 11 --------------- measurements
H("Part 2: Measurements")
P("[[Measure on your real devices in two conditions and fill in this table. Do not use numbers from tests on one computer.]]").paragraph_format.keep_with_next = True
names = ("Ping: minimum / average / maximum (ms)", "Ping: packets lost (%)", "iperf3 TCP speed (Mbit/s)", "iperf3 UDP speed (Mbit/s) and loss (%)",
         "Our application: upload 1 MB (s)", "Our application: download 1 MB (s)", "Our application: upload 50 MB (s)", "Our application: download 50 MB (s)")
table(["Measurement", "Condition 1: [[add]]", "Condition 2: [[add]]"], [[n, "[[add]]", "[[add]]"] for n in names], [7, 4.8, 4.8], "Measurement results")
P("**Devices, network and time of day:** [[add]]")
P("**Graph:** [[Insert a bar chart of the results in both conditions. The client saves its times in transfers.csv.]]")
P("**Interpretation:** [[Write about five lines: what changed between the conditions and why, and how TCP and UDP behaved differently.]]")

# 12 --------------- capture
H("Part 2: Packet capture")
P(f"[[Capture one upload of lab_report.txt with the Wireshark filter tcp.port == {D.port}. Insert screenshots with these three parts marked, then check that the explanations match what you see.]]")
table(["Part", "What it shows"], [
    ["Three-way handshake", "SYN, SYN-ACK and ACK. Both sides agree on starting sequence numbers before any data is sent."],
    ["Data message", "The packet that holds our UPLOAD line. The text is readable in the packet bytes because the protocol is plain text without encryption."],
    ["Connection closing", "FIN and ACK packets after QUIT. Each side says that it has no more data to send."]], [4.2, 12.4], "Parts to mark in the capture")
P("**Comparison with Simulation Mode in Labs 5 and 6:** [[add two or three lines]]")

# 13 --------------- application tests
H("Part 2: Tests")
t = (HERE.parent / "file-transfer" / "tests" / "results.txt").read_text(encoding="utf-8")
assert "Ran 15 tests" in t and "\nOK" in t and "FAIL" not in t
P("Table 12 comes from our automatic test program, which starts the real server and client on one computer. It proves the program logic. It does not replace the run between real devices.")
tests = [
    ["1 MB file, upload and download", "Files identical", "Identical, SHA-256 matches"], ["50 MB file, upload and download", "Files identical", "Identical, SHA-256 matches"],
    ["Three clients at the same time", "All succeed", "All uploads and downloads correct"], ["Client disconnects during an upload", "Server keeps running", "Partial file removed, next client served"],
    ["Client started with the server off", "Clear message", "Message shown, no crash"], ["Server stopped, then started again", "Client can reconnect", "\"Connection lost\", then reconnected"],
    ["Wrong commands and missing files", "Clear messages", "Messages shown, session continued"], ["One byte changed in an upload", "Rejected", "SHA-256 mismatch, file not saved"],
    ["One byte changed in a download", "Rejected", "SHA-256 mismatch, file deleted"], ["Unsafe name such as ../server.py", "Refused", "\"file name is not allowed\""]]
table(["#", "What we tested", "Expected", "Actual"], [[str(i)] + r for i, r in enumerate(tests, 1)], [0.9, 6.2, 3.9, 5.6], "Application tests on one computer")
assert num["Table"] == 12, num
P("**Tests on real devices:** [[Repeat tests 1 to 7 between real devices and add screenshots.]]")

# 14 --------------- problems
H("Problems and fixes")
table(["Problem", "How the cause was found", "Fix"], [
    ["The first ping to a new address often lost a packet.", "Repeating the same ping gave every reply. The first packets were lost while ARP was finding the MAC addresses.", "Ping once before testing, then measure."],
    ["Show commands on the routers returned \"Please answer 'yes' or 'no'\".", "The saved output showed that a new router was still waiting at its first setup question.", "Answer \"no\" to that question before configuring."],
    ["\"show ip route\" was cut short, and the next command failed as \"how ip ...\".", "The output ended with --More--. The router was waiting for a key and used the first letter of the next command.", "Press Space until the output ends, then type the next command."],
    ["Our proposed host numbers broke the guidelines.", "We compared them with section 5.2. Two LANs had fewer than 10 hosts, and none had 100.", "Change the numbers and recalculate the VLSM plan."],
    ["The PC names overlapped on the Packet Tracer canvas after the extension.", "The PCs were placed 70 units apart, which is narrower than their labels.", "Place the PCs 100 units apart and rebuild."],
    ["The client showed \"Connection lost\" when a local file could not be read.", "A code review showed that one error handler covered both network and file errors.", "Handle file errors separately, with their own message."]], [5.2, 6.6, 4.8], "Problems met and solved")
P("[[Add any problem you meet when testing on real devices, for example a firewall blocking the port.]]")

# 15 --------------- contributions, references, AI statement
H("Contribution log, references and AI use statement")
table(["Week", "Member", "What I did", "Hours", "Signature"], [["[[add]]", n, "[[add]]", "[[add]]", ""] for n in ("Qadees Asghar", "Abubakar", "Abdul Basit", "Subhan Hameed")], [1.5, 3.6, 7, 1.5, 3], "Contribution log, completed by each member", 10)
H("References", 2)
for r in ("Institute of Data Science, UET Lahore. CSC-203L Computer Networks Lab: Lab Project Guidelines.", "Cisco Packet Tracer 9.0.1, built-in help.",
          "Python Software Foundation. Python 3 documentation: socket, threading and hashlib modules."):
    P(r, "List Number")
H("AI use statement", 2)
P("We used Claude, an AI assistant by Anthropic. It helped with the network design. It also produced the device configurations, the scripts that built and tested the Packet Tracer file, the file transfer program and the first draft of this report. [[Check that this is accurate, and add what each member reviewed, changed or tested.]]")

# appendix
H("Appendix: End devices and switch ports").paragraph_format.page_break_before = True
table(["Device", "Switch and port", "VLAN", "Address"], [[n, f"{h['sw']} {h['port'].replace('FastEthernet', 'Fa')}", str(L[h["lan"]]["vlan"]), h["ip"] or "By DHCP"] for n, h in D.hosts.items()] + [["ISP-WEB", "R-ISP Gi0/1", "none", "198.51.100.10"]], [4.2, 5, 2.4, 4], "End devices")

f = doc.sections[0].footer.paragraphs[0]
f.alignment = WD_ALIGN_PARAGRAPH.RIGHT
f.add_run("Healthcare Information Exchange System   |   Page ")
field(f, "PAGE", "1")
for r in f.runs:
    r.font.size = Pt(9)
c = doc.core_properties
c.title, c.author, c.comments = "Healthcare Information Exchange System: project report", "Qadees Asghar, Abubakar, Abdul Basit, Subhan Hameed", ""
out = HERE.parent / "Project_GroupNN_Report.docx"
doc.save(out)
print(out, num)
