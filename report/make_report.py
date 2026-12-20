"""Write Project_GroupNN_Report.docx from the real design and test results. Yellow text marks what the group must add."""
import sys

from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

from docx_helpers import HERE, H, P, bullets, code, doc, fig, field, num, table

sys.path.insert(0, str(HERE.parent / "scripts"))
from design import Design  # noqa: E402

D = Design()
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
    ["Scenario", "Hospital with one regional healthcare branch"],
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
P("Our organisation is a central hospital with one regional healthcare branch. Staff at both sites work with the same diagnostic reports and patient records. Without a shared network, reports would have to be carried by hand or sent through personal accounts, which is slow and unsafe.")
table(["Department", "What it does", "Hosts planned"], [
    ["Medical Records", "Keeps patient files. It is the largest department.", "100"],
    ["Pharmacy", "Prepares medicines from prescriptions and records", "40"],
    ["Diagnostic Laboratory", "Produces test reports", "25"],
    ["Regional Healthcare Branch", "Treats patients at the second site and uses the hospital's servers", "20"],
    ["Hospital Administration", "Runs admissions, staff and finance", "15"],
    ["IT Management", "Looks after the network. Only this department may log in to our routers.", "10"],
    ["Servers", "Web, DNS and file transfer servers", "10"]], [4.6, 9.4, 2.6], "Departments and planned hosts")
P("**Why they need this network.** Each department has its own VLAN, so its broadcast traffic stays separate. The branch reaches the same servers through routed links, with a backup link if the main one fails.")
P("**Why they need this application.** A laboratory technician can upload a report once, and any department or the branch can download it. The program checks every file with SHA-256, so a damaged report is never accepted.")
P("**Changes from our proposal.** The guidelines require 10 to 200 hosts in each LAN and at least one LAN of 100 or more. We therefore raised Medical Records from 20 to 100, IT Management from 8 to 10, and Servers from 5 to 10. We also added the Pharmacy. The ISP connects to R-HQ, not to the branch as in our first sketch.")

# 3 ---------------- topology on a landscape page
x = doc.add_section(WD_SECTION.NEW_PAGE)
x.orientation, x.page_width, x.page_height = WD_ORIENT.LANDSCAPE, Cm(29.7), Cm(21)
x.left_margin = x.right_margin = Cm(1.5)
H("Part 1: Topology diagram")
P("The network has four routers, three switches, five servers and twelve PCs. R-HQ is the edge router, and R-CORE joins OSPF Area 0 and Area 1. All links are up, shown in green.")
fig("topology", "The complete network in Packet Tracer 9.0.1, with VLANs, subnets and OSPF areas", 26.4)
x = doc.add_section(WD_SECTION.NEW_PAGE)
x.orientation, x.page_width, x.page_height = WD_ORIENT.PORTRAIT, Cm(21), Cm(29.7)
x.left_margin = x.right_margin = Cm(2.2)

# 4 ---------------- address plan
H("Part 1: Address plan")
P(f"We used VLSM on {D.block}. Each LAN has 20% added for growth. The largest subnet is allocated first, so no space is wasted and nothing overlaps.")
rows = [[l["label"], f"{l['hosts']} / {l['need']}", str(l["net"].network_address), mask(l["net"]), f"{l['net'][1]} to {l['net'][-2]}", str(l["net"][-1]), str(l["gw"])] for l in L.values()]
for t, n in (("R-HQ to R-CORE", K["hq_core"]), ("R-CORE to R-BRANCH", K["core_branch"]), ("R-CORE to R-BRANCH, backup", K["backup"]), ("R-HQ to R-ISP (fixed)", D.isp_link)):
    rows.append([t, "2", str(n.network_address), mask(n), f"{n[1]} to {n[2]}", str(n[3]), "none"])
table(["Network", "Hosts / with 20%", "Network address", "Mask", "Usable range", "Broadcast", "Gateway"], rows, [3.1, 1.7, 2.2, 2.9, 2.7, 2.1, 2.1], "VLSM plan", 8.5)
P("The ISP's Internet LAN is 198.51.100.0/24, as fixed by the guidelines. Our LANs use four different masks: /25, /26, /27 and /28.")
H("Working for the first two subnets", 2)
P("**Medical Records, 100 hosts.** 100 x 1.20 = 120 hosts. With 7 host bits, 2^7 - 2 = 126, which is enough (6 bits give only 62). The prefix is 32 - 7 = /25 and the block size is 128. Starting at 10.39.0.0, the broadcast address is 10.39.0.127 and the usable addresses are 10.39.0.1 to 10.39.0.126.")
P("**Pharmacy, 40 hosts.** 40 x 1.20 = 48 hosts. With 6 host bits, 2^6 - 2 = 62, which is enough (5 bits give only 30). The prefix is /26 and the block size is 64. It starts where the last subnet ended, at 10.39.0.128. The broadcast address is 10.39.0.191 and the usable addresses are 10.39.0.129 to 10.39.0.190.")

# 5 ---------------- devices, VLANs, routing
H("Part 1: Device, VLAN and routing tables")
ri = [["R-HQ", f"Gi0/0.{l['vlan']}", f"{l['gw']}/{l['net'].prefixlen}", f"Gateway of VLAN {l['vlan']}, Area 0"] for l in sorted(L.values(), key=lambda l: l["vlan"]) if l["site"] == "HQ"]
ri += [["R-HQ", "Gi0/1", "203.0.113.2/30", "eBGP to R-ISP"], ["R-HQ", "Gi0/2", f"{K['hq_core'][1]}/30", "To R-CORE, Area 0"],
       ["R-CORE", "Gi0/0", f"{K['hq_core'][2]}/30", "To R-HQ, Area 0"], ["R-CORE", "Gi0/1", f"{K['core_branch'][1]}/30", "To R-BRANCH, Area 1"],
       ["R-CORE", "Gi0/2", f"{K['backup'][1]}/30", "Backup to R-BRANCH, Area 1, cost 100"],
       ["R-BRANCH", "Gi0/0", f"{K['core_branch'][2]}/30", "To R-CORE, Area 1"], ["R-BRANCH", "Gi0/1", f"{L['branch']['gw']}/27", "Branch LAN gateway, Area 1"],
       ["R-BRANCH", "Gi0/2", f"{K['backup'][2]}/30", "Backup to R-CORE, Area 1, cost 100"],
       ["R-ISP", "Gi0/0", "203.0.113.1/30", "eBGP to R-HQ"], ["R-ISP", "Gi0/1", "198.51.100.1/24", "Internet LAN"]]
table(["Router", "Interface", "Address", "Purpose"], ri, [2.6, 2.6, 4, 7.4], "Router interfaces")
table(["Switch", "Access ports and VLANs", "Trunks and uplink"], [
    ["SW-HQ-1", "Fa0/1-2: VLAN 10 LABORATORY\nFa0/3-4: VLAN 20 MEDICAL_RECORDS\nFa0/21-23: VLAN 100 SERVERS", "Gi0/1 trunk to R-HQ\nGi0/2 trunk to SW-HQ-2"],
    ["SW-HQ-2", "Fa0/1-2: VLAN 30 ADMINISTRATION\nFa0/3-4: VLAN 40 IT_MANAGEMENT\nFa0/5-6: VLAN 70 PHARMACY", "Gi0/2 trunk to SW-HQ-1"],
    ["SW-BRANCH", f"Fa0/1-2 and Fa0/24: VLAN 60 {L['branch']['name']}", "Gi0/1 access port, VLAN 60, to R-BRANCH"]], [2.6, 8, 6], "Switches, VLANs and ports")
P("**Inter-VLAN routing.** R-HQ is a router-on-a-stick. One physical link carries all HQ VLANs, and each 802.1Q sub-interface is the gateway of one VLAN.")
P("**OSPF.** Area 0 holds the HQ VLANs and the R-HQ to R-CORE link. Area 1 holds both R-CORE to R-BRANCH links and the branch LAN. R-CORE has interfaces in both areas, so it is the area border router (ABR).")
P(f"**Static routes.** R-CORE has a default route to {K['hq_core'][1]}, and R-BRANCH has one to {K['core_branch'][1]}. R-BRANCH also has a second default route to {K['backup'][1]} with administrative distance 200. It is used only when the first one disappears.")
P(f"**BGP.** R-HQ (AS {D.asn}) and R-ISP (AS 100) are eBGP neighbours on 203.0.113.0/30. R-ISP announces 198.51.100.0/24. R-HQ announces all seven LANs with their exact masks:").paragraph_format.keep_with_next = True
cfg = D.config("R-HQ")
i = cfg.index(f"router bgp {D.asn}")
code("\n".join([cfg[i]] + [" " + c for c in cfg[i + 1:cfg.index("exit", i)]]))
fig("rhq", "R-HQ: the BGP neighbour is up, and the table shows O IA routes to the branch and a B route to the ISP", 12.5)
fig("rcore", "R-CORE: three FULL OSPF adjacencies (R-BRANCH appears once for each link) and the static default route", 12.5)
fig("swhq1", "SW-HQ-1: port security (top), VLANs and trunks", 11.5)

# 6 ---------------- services and security
H("Part 1: Services and security")
H("Services", 2)
table(["Name or service", "Details"], [
    ["www.healthexchange.com", f"{D.hosts['WEB-SERVER']['ip']}, our website on WEB-SERVER"], ["www.isp-test.com", "198.51.100.10, the ISP's web server"],
    ["files.healthexchange.com", f"{app}, the application server"], ["DNS server", f"{D.hosts['DNS-SERVER']['ip']}, used by every PC"],
    ["DHCP in the branch LAN", f"DHCP-SERVER at {D.hosts['DHCP-SERVER']['ip']}, inside the same LAN. Addresses start at {D.at('branch', 10)}, and the gateway is {L['branch']['gw']}."]], [5, 11.6], "DNS records and DHCP")
fig("web_own", "LAB-PC1 opens our website by name", 10.5)
fig("web_isp", "LAB-PC1 opens the ISP website by name", 10.5)
fig("dhcp", "BRANCH-PC2 received its address, gateway and DNS server from DHCP-SERVER (10.39.0.226)", 11)
H("Security", 2)
bullets("**Every router and switch** has a hostname, enable secret, console and VTY passwords, and a login banner.",
        "**SSH version 2** is the only remote login. A Telnet connection is closed at once, before any login prompt.",
        "**Access list 10** on R-HQ, R-CORE and R-BRANCH allows SSH only from IT Management (10.39.1.32/28). This is bonus work.",
        "**Port security** is on every PC port: one sticky MAC address, and the port shuts down if another device is connected.")
fig("ssh", "IT-PC1 logs in to R-HQ with SSH", 11.5)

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
fig("tracert", "tracert from BRANCH-PC1 to APP-SERVER and to the ISP web server. A star is one probe with no reply in time. Both traces complete.", 11)
P("Before sending, the PC uses ARP to find the MAC address of its gateway. Each router replaces the Ethernet header, while the source and destination IP addresses stay the same.")
P(f"**If clients were on the ISP side.** In this lab the ISP learns our server subnet through BGP, so those clients could reach the server. On the real Internet, 10.0.0.0/8 addresses are private and not routed. The hospital would need a public address, static NAT for TCP {D.port} on R-HQ, a firewall that allows only that port, and encryption, because medical files would cross a public network.")
P("Packet Tracer cannot run our Python program. These tests prove the network path, and Part 2 proves the application.")

# 8 ---------------- part 1 tests
H("Part 1: Tests")
assert "72 of 72 passed" in (HERE.parent / "tests" / "results-final.md").read_text(encoding="utf-8")
P("We saved the file, reopened it and ran 72 checks with a script that reads the real output of each device. All 72 passed. Table 7 groups the main ones. Where the first packets of a ping were lost while ARP ran, the script repeated the ping, up to three times, and the table shows the last try.")
tests = [
    ["PCs in all five department VLANs reach another VLAN", "ping", "4 replies", "4 of 4", "Fig. 10 (Lab only), [[add others]]"],
    ["HQ to branch", "LAB-PC1: ping 10.39.0.234", "4 replies", "4 of 4", "Fig. 10"],
    ["Branch to HQ", "BRANCH-PC1: ping 10.39.0.12", "4 replies", "4 of 4 on the third try", "[[add]]"],
    ["Every department and the branch reach APP-SERVER", f"ping {app}", "4 replies", "4 of 4 from each", "[[add]]"],
    ["Our website by name", "Browser: www.healthexchange.com", "Our page", "Opened from every department and the branch", "Fig. 5"],
    ["ISP website by name", "Browser: www.isp-test.com", "ISP page", "Opened from every department and the branch", "Fig. 6"],
    ["Branch PC uses DHCP", "BRANCH-PC2: ipconfig /all", "Address from 10.39.0.226", "10.39.0.235", "Fig. 7"],
    ["Path to APP-SERVER", f"BRANCH-PC1: tracert {app}", "4 hops", "4 hops", "Fig. 9"],
    ["Path to the ISP web server", "BRANCH-PC1: tracert 198.51.100.10", "5 hops", "5 hops", "Fig. 9"],
    ["Routing tables on R-HQ, R-CORE and R-BRANCH", "show ip route", "O, O IA, S and B in the right places", "Correct", "Fig. 2, [[add R-CORE, R-BRANCH]]"],
    ["OSPF neighbours of R-CORE", "show ip ospf neighbor", "All FULL", "3 adjacencies, FULL", "Fig. 3"],
    ["BGP session of R-HQ", "show ip bgp summary", "Prefix count shown", "Session up", "Fig. 2"],
    ["VLANs and trunks on SW-HQ-1", "show vlan brief, show interfaces trunk", "6 VLANs, 2 trunks", "Correct", "Fig. 4"],
    ["SSH login to R-HQ", "IT-PC1: ssh -l admin 10.39.1.33", "R-HQ prompt", "Logged in", "Fig. 8"],
    ["SSH from another department", "LAB-PC1: ssh -l admin 10.39.1.33", "Refused", "Connection refused", "Fig. 10"],
    ["Main link fails during a ping", "R-CORE Gi0/1: shutdown", "Backup takes over", "39 of 40 replies", "Fig. 11"]]
table(["#", "What we tested", "Command or action", "Expected", "Actual", "Screenshot"], [[str(i)] + r for i, r in enumerate(tests, 1)], [0.8, 4.2, 4.4, 2.8, 2.7, 1.9], "Part 1 tests", 8.5)
assert num["Table"] == 7, num
fig("pings", "LAB-PC1 reaches Medical Records and the branch. Its SSH attempt to R-HQ is refused.", 10)
H("Backup link (bonus)", 2)
P(f"BRANCH-PC1 sent 40 pings to APP-SERVER while we shut down the main link on R-CORE. Only one was lost. R-BRANCH switched to the default route with distance 200, and the second hop changed from {K['core_branch'][1]} to {K['backup'][1]}. When the main link returned, traffic moved back to it.")
fig("tracert_backup", "The same tracert over the backup link (top, hop 2 is 10.39.1.73) and after the main link returned (bottom, 10.39.1.69)", 10)
assert num["Figure"] == 11, num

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
