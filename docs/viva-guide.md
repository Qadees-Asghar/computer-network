# Viva guide: Healthcare Information Exchange System

This guide follows section 10 of the guidelines: a 12-minute demo and viva, with every member present and 20 individual marks each. Device logins are under `login` in `project.json`. They are not written here.

## 1. Before the viva (do this the day before and again on the day)

1. Open `Project_GroupNN_Healthcare.pkt` and wait one minute for spanning tree, OSPF, HSRP and BGP to settle.
2. Warm up the network so the first pings do not lose packets while ARP runs: from LAB-PC1, BRANCH-PC1 and CLINIC-PC1 ping `10.39.1.52` (APP-SERVER) and `198.51.100.10` (ISP-WEB).
3. Open both websites once in a PC's browser. The first load in Packet Tracer can stay blank; press Go again.
4. Part 2: copy `file-transfer/` to the server device and to two client devices, all on the same Wi-Fi (a phone hotspot is safest; the university Wi-Fi can block devices from reaching each other). Allow TCP 5039 in the server's firewall. Start the server once to check.
5. Have the backup video `Project_GroupNN_Demo.mp4` ready in case something fails on the day.
6. Each member should be able to explain every section below, not only their own part.

## 2. Demo plan (12 minutes)

| Time | Who | What to show |
|---|---|---|
| 0:00 to 1:00 | Leader | The organisation, the three sites and the topology: 46 devices, every device has two paths |
| 1:00 to 4:00 | Member 2 | Part 1 checks: routing tables, OSPF, BGP, HSRP, STP, a ping and a tracert from the Branch |
| 4:00 to 7:00 | Member 3 | Part 2 live: server plus two clients on real devices; list, upload, download; SHA-256 matches |
| 7:00 to 9:00 | Member 4 | The live change the instructor asks for (section 5) |
| 9:00 to 12:00 | Everyone | Individual questions (sections 6 and 7) |

Swap the names to match who knows each part best.

## 3. Explaining the network

### The shape in one sentence
"Three sites: the central hospital with eight VLANs, a regional branch and an emergency clinic. Every device has at least two paths, so one failed router, link or switch does not cut anyone off."

### Where each requirement lives

| Requirement | Where | Command to show it |
|---|---|---|
| VLSM, 20% growth, 3+ masks | 10 LANs in 10.39.0.0/16: /25, /26, /27, /28; every router link is a /30 | `docs/address-plan.md`, `show ip interface brief` |
| Router-on-a-stick | R-HQ Gi0/0.10 to Gi0/0.100, one sub-interface per VLAN | `show ip interface brief` on R-HQ |
| Trunks | SW-HQ-1, SW-HQ-2, SW-HQ-3 (a ring) and up to R-HQ and R-HQ-2 | `show interfaces trunk` |
| OSPF areas | Area 0: R-HQ, R-CORE, R-CORE-2, R-HQ-2. Area 1: R-CORE, R-CORE-2, R-BRANCH, R-CLINIC | `show ip ospf neighbor`, `show ip ospf` |
| ABR | R-CORE and R-CORE-2 | `show ip ospf` says "area border router" |
| Static defaults | R-CORE, R-CORE-2, R-HQ-2, R-BRANCH, R-CLINIC point towards R-HQ | `show ip route` (S*) |
| eBGP | R-HQ AS 65039 with R-ISP AS 100 | `show ip bgp summary`, `show ip bgp` |
| O, O IA, S, B routes | R-HQ has O, O IA and B; R-BRANCH has O IA and S* | `show ip route` |
| Web and DNS | WEB-SERVER .51, DNS-SERVER .50 in VLAN 100 | Browser: `www.healthexchange.com`, `www.isp-test.com` |
| DHCP inside its own LAN | DHCP-SERVER 10.39.0.226 in the Branch LAN | BRANCH-PC1: `ipconfig /all` |
| Security | Hostname, secrets, banner, SSH v2 only, ACL 10, port security | `show port-security`, `show access-lists` |
| Application server | APP-SERVER 10.39.1.52, VLAN 100, TCP 5039 | ping and `tracert 10.39.1.52` from BRANCH-PC1 |

### The redundancy (what the instructor asked for)

**HSRP (two gateways).** "Every HQ VLAN has a virtual gateway address, for example 10.39.1.49 for the servers. R-HQ owns it now (priority 110, active). R-HQ-2 waits as standby. If R-HQ fails, R-HQ-2 takes over the same address within about 10 seconds, so the PCs do not change anything. Preempt makes R-HQ take it back when it returns."
- Show: `show standby brief` on R-HQ (Active) and R-HQ-2 (Standby).
- Real addresses: R-HQ uses the last usable address of each HQ subnet, R-HQ-2 the one before it. SSH to R-HQ uses 10.39.1.46, its own address, not the virtual one.

**Spanning Tree (switch ring).** "The three HQ switches are cabled in a triangle, which is a loop. Without STP, broadcasts would circle forever (a broadcast storm). STP picks a root bridge, SW-HQ-1 (priority 4096), and blocks one port. If a ring link fails, the blocked port starts forwarding after about 30 to 50 seconds."
- Show: `show spanning-tree vlan 10` on SW-HQ-1 ("This bridge is the root") and on SW-HQ-3 (one port in BLK state). The amber link in the topology is that port.

**OSPF rings (router paths).** "Area 0 is a ring of four routers and Area 1 is a loop through the branch and the clinic. OSPF knows every path and uses the lowest cost. If a link fails, it recalculates and uses the other path."
- Show: the branch path normally goes R-BRANCH, R-CORE, R-HQ. With the R-CORE to R-BRANCH link down, it goes R-BRANCH, R-CLINIC, R-CORE-2, R-HQ-2.

**Floating static route.** "R-BRANCH has two default routes: one to R-CORE with distance 1 and one to R-CLINIC with distance 200. The second one only appears in the routing table if the first disappears."

### Failover demos (pick one if asked)

Run a long ping first, then break the link, then repair it.

| Demo | Ping from | Break | Repair |
|---|---|---|---|
| OSPF and floating route | BRANCH-PC1: `ping -n 40 10.39.1.52` | R-CORE: `interface GigabitEthernet0/1`, `shutdown` | `no shutdown` |
| HSRP | LAB-PC1: `ping -n 40 10.39.1.52` | R-HQ: `interface GigabitEthernet0/0`, `shutdown` | `no shutdown` |
| STP | ADMIN-PC1: `ping -n 80 10.39.1.52` | SW-HQ-1: `interface GigabitEthernet0/2`, `shutdown` | `no shutdown` |

In our tests a few pings are lost during the switch, then the replies come back. Always repair the link afterwards and wait a minute before the next check.

**Do not run the STP demo live.** With 46 devices, Packet Tracer froze or crashed during the switch-ring failover in two of our three runs. Use the HSRP or OSPF demo. If asked about STP, show `show spanning-tree vlan 10` and explain what would happen.

## 4. BGP commands (from the instructor's message)

| Command | In our network |
|---|---|
| `router bgp 65039` | Enter BGP on R-HQ. 65039 = 65000 + X. |
| `neighbor 203.0.113.1 remote-as 100` | R-ISP is the peer, in AS 100. Different AS numbers make it eBGP. |
| `network 10.39.1.48 mask 255.255.255.240` | Announce the server LAN. R-HQ has one `network` line for each of the 10 LANs. The prefix must already be in R-HQ's routing table with exactly that mask, or BGP will not announce it. |
| `show ip bgp summary` | The neighbour 203.0.113.1, AS 100, is up; the last column counts the prefixes received. |
| `show ip bgp` | The BGP table: 198.51.100.0/24 learned from the ISP, and our 10 LANs with next hop 0.0.0.0 (local). |

On R-ISP, `show ip route` shows a B route for each of our 10 LANs.

## 5. Live change requests

### "Add a new VLAN with a PC and ping it from the Branch"
VLAN 50 already exists (Radiology), so use VLAN 110, CARDIOLOGY, 10.39.1.144/28 (free space after the router links; gateway .145).

1. **SW-HQ-1, SW-HQ-2 and SW-HQ-3:** `vlan 110`, `name CARDIOLOGY`. Then on every trunk port: `switchport trunk allowed vlan add 110` (SW-HQ-1: Gi0/1, Gi0/2, Fa0/24; SW-HQ-2: Gi0/1, Gi0/2, Fa0/24; SW-HQ-3: Gi0/1, Gi0/2). Forgetting this is the most common mistake: our trunks only carry the listed VLANs.
2. **SW-HQ-3:** `interface FastEthernet0/7`, `switchport mode access`, `switchport access vlan 110`.
3. **R-HQ:**
   ```
   interface GigabitEthernet0/0.110
    encapsulation dot1Q 110
    ip address 10.39.1.145 255.255.255.240
   router ospf 1
    network 10.39.1.144 0.0.0.15 area 0
    passive-interface GigabitEthernet0/0.110
   router bgp 65039
    network 10.39.1.144 mask 255.255.255.240
   ```
4. **New PC** on SW-HQ-3 Fa0/7: address 10.39.1.146, mask 255.255.255.240, gateway 10.39.1.145, DNS 10.39.1.50.
5. **Test:** from BRANCH-PC1 `ping 10.39.1.146`. If it fails, check in this order: `show vlan brief`, `show interfaces trunk` (is 110 allowed?), `show ip route` on R-BRANCH (O IA 10.39.1.144/28?).

Say that in a real network you would also add HSRP for the new VLAN on R-HQ and R-HQ-2 (`standby 110 ip 10.39.1.145`), with new real addresses for both routers.

### "Change the application port and run it again"
- No code change is needed: `python server.py --port 6039` and `python client.py <server address> --port 6039`.
- To change the default, edit `PORT = 5000 + X` in `protocol.py`.
- Allow the new port in the server's firewall, or the client will see "No answer".

### "Disconnect a client" or "start a client with the server off"
- Client disconnected mid-upload: the server logs it, deletes the hidden `.part` file and keeps serving the other client.
- Server off: the client prints "no server is running" and asks "Try again?". Start the server and answer `y`.

## 6. Explaining the code (Part 2)

### protocol.py (shared by both sides)

| Function | What to say |
|---|---|
| `send_line(sock, text)` | Sends one text message ending in a newline, using `sendall` so every byte leaves. |
| `recv_line(sock)` | Reads one byte at a time until the newline, so it never swallows file bytes that follow the header. An empty `recv` means the other side closed. Lines longer than 1024 bytes are refused. |
| `send_file(sock, path, size, progress)` | Reads the file in 64 KB chunks and sends exactly `size` bytes. |
| `recv_file(sock, path, size, progress)` | Receives exactly `size` bytes, writes them and computes SHA-256 as they arrive. TCP is a byte stream, so the size in the header tells us where the file ends. |
| `file_hash(path)` | SHA-256 of a local file. |
| `parse_header(text)` | Splits `size sha256 name` and checks each field. |
| `check_name(name)` | Refuses unsafe names such as `../server.py` or reserved Windows names, so a client cannot write outside the folder. |

### server.py

| Part | What to say |
|---|---|
| `socket.socket(AF_INET, SOCK_STREAM)` | IPv4 and TCP. |
| `bind(("0.0.0.0", 5039))`, `listen()` | Listen on every interface of the device on port 5039. |
| `accept()` in a loop, then `threading.Thread(target=handle_client)` | One thread per client, so a slow client does not block the others. |
| `handle_client` | Reads a command (HELLO, LIST, UPLOAD, DOWNLOAD, QUIT) and answers. A wrong request gets `ERROR reason` and the connection stays open. |
| `receive_upload` | Saves to a hidden `.part` file, compares SHA-256, then renames it. `save_lock` stops two clients saving the same name at once. |
| Timeouts | 600 s idle, 30 s with no data during a transfer, so a dead client is removed. |
| `server.settimeout(1)` | Lets Ctrl+C stop the server on Windows. |

### client.py

| Part | What to say |
|---|---|
| `socket.create_connection((server, port), timeout=5)` | Connects with a 5-second limit. |
| `session` | Shows the menu (list, upload, download, help, quit) and sends the matching message. |
| `upload` / `download` | Send the header, wait for READY or FILE, move the bytes with a progress bar, check SHA-256. |
| `record` | Saves each transfer time to `transfers.csv` for the measurements. |
| `except ConnectionRefusedError` and the others | Every network failure gives a clear message and the option to try again, never a crash. |

**Why TCP and not UDP?** A medical file must arrive complete and in order. TCP numbers bytes, resends lost segments and keeps the order. With UDP we would have to build all of that ourselves.

## 7. Likely questions with short answers

**Subnetting**
- *Why /25 for Medical Records?* 100 hosts plus 20% is 120. 2^7 - 2 = 126 is enough, 2^6 - 2 = 62 is not, so 7 host bits: /25.
- *Why /30 for router links?* Two usable addresses, exactly one per router, so no address is wasted.
- *Why biggest subnet first?* Big blocks must start on their own boundary; placing them first avoids gaps and overlaps.

**VLANs and switching**
- *What is a trunk?* A link that carries many VLANs, with an 802.1Q tag on each frame saying which VLAN it belongs to.
- *Why router-on-a-stick?* One physical router port routes between all VLANs through sub-interfaces, one per VLAN.
- *What does STP do and what is the root bridge?* It prevents loops by blocking redundant ports. The root is the switch with the lowest bridge ID (priority, then MAC); we set SW-HQ-1 to 4096.
- *What does port security do?* Each PC port learns one MAC address (sticky). A different device makes the port shut down.

**Routing**
- *What is an ABR?* A router with interfaces in two OSPF areas. It turns routes from one area into O IA routes in the other.
- *O vs O IA?* O: a route inside the same area. O IA: a route from another area, through an ABR.
- *Administrative distance?* How much a route source is trusted: connected 0, static 1, eBGP 20, OSPF 110. Lower wins. Our floating route uses 200, so it only wins when the normal route is gone.
- *Why static default routes if OSPF exists?* The guidelines ask for them, and only R-HQ knows the Internet; a default route sends unknown destinations towards R-HQ.
- *Why passive interfaces?* OSPF hellos are not sent to the PCs, which saves bandwidth and stops anyone in a LAN pretending to be a router.

**HSRP**
- *What is the virtual address?* An extra address (and virtual MAC) shared by the two routers. Only the active router answers for it.
- *What happens when R-HQ fails?* R-HQ-2 stops hearing hellos (every 3 seconds, hold time 10) and becomes active.
- *What is preempt?* It lets the router with the higher priority take back the active role when it returns.

**Services and security**
- *How does a PC open www.healthexchange.com?* It asks DNS-SERVER (10.39.1.50), gets 10.39.1.51, then opens HTTP to that address.
- *Why is DHCP inside the Branch LAN?* DHCP uses broadcasts, which routers do not forward. A server elsewhere would need `ip helper-address`.
- *Why SSH and not Telnet?* Telnet sends passwords in plain text; SSH encrypts the session.
- *What does ACL 10 do?* On the VTY lines it permits only 10.39.1.32/28 (IT Management), so other departments cannot even get a login prompt.

**The path of a message from BRANCH-PC1 to APP-SERVER**
ARP for the gateway's MAC, then R-BRANCH (10.39.0.225), R-CORE (10.39.1.125), R-HQ (10.39.1.113), APP-SERVER (10.39.1.52). Each router changes the Ethernet header; the IP addresses stay the same. TCP port 5039 must be allowed along the way; nothing in our network blocks it.

**If clients were on the Internet side?** 10.0.0.0/8 is private and not routed on the Internet. We would need a public address, static NAT or port forwarding for TCP 5039 on R-HQ, a firewall rule and encryption.

## 8. If something goes wrong in the demo

| Problem | Fix |
|---|---|
| A ping times out the first time | ARP is resolving. Ping again. |
| A web page stays blank | Press Go again in the PC's browser. |
| A route is missing just after opening the file | Wait a minute for OSPF and BGP. |
| A PC port is shut (port security) | On the switch: `shutdown`, then `no shutdown` on that interface. |
| The client says "No answer" | Same Wi-Fi? Right address (`ipconfig`)? Firewall allows the port? |
| Anything else | Play the backup video and explain what it shows. |
