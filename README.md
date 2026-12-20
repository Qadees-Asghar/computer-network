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
| `docs/topology.svg`, `.png` | Network diagram |
| `tests/results-*.md` | Every test with the output copied from the devices |
| `scripts/` | Python design, generator, builder and tester |
| `file-transfer/` | Part 2: the Python file transfer application |

## Design

- R-ISP (AS 100) connects to R-HQ, then R-CORE, then R-BRANCH. R-HQ is the edge router.
- OSPF Area 0 covers the HQ VLANs and the R-HQ to R-CORE link. Area 1 covers R-CORE to R-BRANCH and the Branch LAN. R-CORE is the ABR.
- R-CORE and R-BRANCH have static default routes towards R-HQ.
- R-HQ announces each of the seven LANs to the ISP with an exact `network` command.
- R-HQ routes between the HQ VLANs with one sub-interface per VLAN. SW-HQ-1 and SW-HQ-2 are joined by a trunk.
- DHCP-SERVER gives addresses to the Branch LAN, from inside that LAN.
- DNS-SERVER resolves the organisation's site, `www.isp-test.com` and `files.healthexchange.com`.
- Every router and switch has a hostname, enable secret, console and VTY passwords, a banner and SSH version 2. Telnet is off.
- A backup link joins R-CORE and R-BRANCH in Area 1. OSPF cost 100 keeps it idle, and R-BRANCH has a second default route with distance 200 that takes over if the main link fails. This is also bonus work.
- Access list 10 on R-HQ, R-CORE and R-BRANCH lets only IT Management open an SSH login. This is extra work beyond the guidelines (bonus, section 7).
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
| OSPF | R-CORE | `show ip ospf neighbor` |
| BGP | R-HQ | `show ip bgp summary` |
| VLANs and trunks | SW-HQ-1 | `show vlan brief`, `show interfaces trunk` |
| Port security | SW-HQ-1 | `show port-security` |
| Failover | R-CORE, with `ping -n 40 <APP-SERVER>` running on BRANCH-PC1 | `interface GigabitEthernet0/1`, `shutdown`, later `no shutdown` |
| SSH | IT-PC1 | `ssh -l admin <R-HQ IT gateway>` |

Device logins are under `login` in `project.json`.

## Good to know

- Packet Tracer cannot run the Python file transfer program. This network proves the path to its server.
- Port security shuts a port if a different PC is plugged in. To recover, enter `shutdown` then `no shutdown` on that interface, after clearing the old sticky address.
- Host counts follow guideline 5.2 (10 to 200, with one LAN of 100 or more), so three of them differ from the original proposal: Medical Records, IT Management and Servers. Pharmacy (VLAN 70, 40 hosts) is also an addition to the proposal.
- The configurations and scripts were produced with AI assistance. Say so in the report's AI use statement.
