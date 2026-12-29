# Healthcare Information Exchange System

Computer Networks Lab (CSC-203L) project: a hospital network in Cisco Packet Tracer 9.0.1 (Part 1) and a Python file transfer application over TCP (Part 2).

## Run it

**Part 1:** open `Project_GroupNN_Healthcare.pkt` in Packet Tracer 9.0.1 and wait about a minute for the links to come up.

**Part 2:** needs Python 3.10 or later, nothing else to install. On the server device:

```powershell
python file-transfer/server.py
```

On every other device on the same Wi-Fi or hotspot, with the address the server printed:

```powershell
python file-transfer/client.py <server address>
```

Create the test files with `python file-transfer/make_samples.py`. Commands, firewall help and measurements are in `file-transfer/README.md`.

## What is here

| Path | Contents |
|---|---|
| `Project_GroupNN_Healthcare.pkt` | The finished network. It is created once X is set. Replace `NN` with the group number. |
| `project.json` | All settings: X, host counts, VLAN numbers, device logins |
| `configs/` | Full IOS configuration of every router and switch |
| `docs/address-plan.md` | VLSM, interface, VLAN, port and cabling tables |
| `docs/deployment-note.md` | Where the application server sits (guideline 5.7) |
| `docs/viva-guide.md` | Demo plan, live change steps and likely viva questions |
| `docs/two-pc-test-guide.md` | Updating Python and testing the app on two PCs after downloading the ZIP (Word copy: `Two_PC_Test_Guide.docx`) |
| `docs/topology.svg`, `.png` | Network diagram |
| `tests/results-*.md` | Every test with the output copied from the devices |
| `scripts/` | Python design, generator, builder and tester |
| `file-transfer/` | Part 2: the Python file transfer application |

## Design

46 devices: 7 routers, 5 switches, 5 servers, 2 printers and 27 PCs, at three sites (central hospital, regional branch, emergency clinic). Every device has at least two paths.

- R-ISP (AS 100) connects to R-HQ, the edge router. R-HQ announces each of the ten LANs to the ISP with an exact `network` command.
- OSPF Area 0 is a ring: R-HQ, R-CORE, R-CORE-2, R-HQ-2, plus the HQ VLANs. Area 1 is a loop: R-CORE to R-BRANCH, R-BRANCH to R-CLINIC, R-CLINIC to R-CORE-2. R-CORE and R-CORE-2 are both ABRs.
- R-CORE, R-CORE-2, R-HQ-2, R-BRANCH and R-CLINIC have static default routes towards R-HQ. R-BRANCH and R-CLINIC also have a floating default route (distance 200) through each other.
- R-HQ routes between the eight HQ VLANs with one sub-interface per VLAN (router-on-a-stick). R-HQ-2 has the same sub-interfaces, and HSRP shares each VLAN's gateway between them: R-HQ is active (priority 110), R-HQ-2 is standby.
- SW-HQ-1, SW-HQ-2 and SW-HQ-3 form a ring of trunks. Spanning Tree blocks one port; SW-HQ-1 is the root bridge.
- DHCP-SERVER gives addresses to the Branch LAN, from inside that LAN.
- DNS-SERVER resolves the organisation's site, `www.isp-test.com` and `files.healthexchange.com`.
- Every router and switch has a hostname, enable secret, console and VTY passwords, a banner and SSH version 2. Telnet is off.
- Access list 10 on all six of our routers lets only IT Management open an SSH login (bonus, section 7).
- Every PC port has port security: maximum 1, sticky, violation shutdown.

## Rebuild it

1. Set `"x"` in `project.json` to the last two digits of the leader's roll number.
2. In Packet Tracer, open Extensions > Scripting > Configure PT Script Modules, choose Healthcare Build Bridge and press Start. If it is not listed, press Add and choose `scripts/healthcare_bridge.pts`.
3. Run these from this folder. `--discard` closes whatever is open in Packet Tracer, so save first.

```powershell
python scripts/generate.py
python scripts/render.py
python scripts/build.py --discard
python scripts/verify.py --open Project_GroupNN_Healthcare.pkt
```

4. Stop the bridge module afterwards. It is not stored in the `.pkt`.

The bridge reads `D:/claude workspace/healthcare-network/build/`. If the folder moves, change `BUILD` in `scripts/pt_bridge.js` and import it again.

`--trial-x N` on the generator, builder and tester does a practice run without changing `project.json`.

## Test by hand

After opening the file, wait about a minute for the links, OSPF and BGP. The first ping to a new address can lose a packet or two while ARP resolves.

| Check | Where | Command |
|---|---|---|
| DHCP | BRANCH-PC1 | `ipconfig /all` |
| Routes | Each router | `show ip route` |
| OSPF | R-CORE, R-CORE-2 | `show ip ospf neighbor` |
| BGP | R-HQ | `show ip bgp summary`, `show ip bgp` |
| HSRP | R-HQ, R-HQ-2 | `show standby brief` |
| Spanning Tree | SW-HQ-1, SW-HQ-2, SW-HQ-3 | `show spanning-tree vlan 10` |
| VLANs and trunks | Each HQ switch | `show vlan brief`, `show interfaces trunk` |
| Port security | SW-HQ-1 | `show port-security` |
| Failover 1 | R-CORE, with `ping -n 40 <APP-SERVER>` on BRANCH-PC1 | `interface GigabitEthernet0/1`, `shutdown`, later `no shutdown` |
| Failover 2 (HSRP) | R-HQ, with `ping -n 40 <APP-SERVER>` on LAB-PC1 | `interface GigabitEthernet0/0`, `shutdown`, later `no shutdown` |
| Failover 3 (STP) | SW-HQ-1, with `ping -n 80 <APP-SERVER>` on ADMIN-PC1 | `interface GigabitEthernet0/2`, `shutdown`, later `no shutdown` |
| SSH | IT-PC1 | `ssh -l <user> 10.39.1.46` (R-HQ's own IT address, not the virtual gateway) |

Device logins are under `login` in `project.json`.

## Good to know

- Packet Tracer cannot run the Python file transfer program. This network proves the path to its server.
- Port security shuts a port if a different PC is plugged in. To recover, enter `shutdown` then `no shutdown` on that interface, after clearing the old sticky address.
- Host counts follow guideline 5.2 (10 to 200, with one LAN of 100 or more), so three of them differ from the original proposal: Medical Records, IT Management and Servers. Pharmacy (VLAN 70, 40 hosts) is also an addition to the proposal.
- The configurations and scripts were produced with AI assistance. Say so in the report's AI use statement.
