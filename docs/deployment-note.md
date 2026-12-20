# Deployment note: file transfer application

**Where the server sits.** APP-SERVER is in VLAN 100 (SERVERS), with the fixed address 10.39.1.52/28 and gateway 10.39.1.49. The DNS name is files.healthexchange.com.

**What must be allowed.** TCP port 5039 (5000 + X) from the department VLANs and the Branch LAN to 10.39.1.52. TCP is used because a file must arrive complete and in order. The only access list (number 10) limits SSH logins to the routers, so nothing in this network blocks the port. Packet Tracer cannot run the Python program, so ping and tracert prove the path, not the application.

**Path from a Branch PC to the server.**

| Hop | Device | Address shown by tracert | Why |
|---|---|---|---|
| 1 | R-BRANCH | 10.39.0.225 | Default gateway of the Branch LAN |
| 2 | R-CORE | 10.39.1.69 | Area border router between Area 1 and Area 0 |
| 3 | R-HQ | 10.39.1.65 | Routes into VLAN 100 on sub-interface GigabitEthernet0/0.100 |
| 4 | APP-SERVER | 10.39.1.52 | Destination, through SW-HQ-1 |

If the main R-CORE to R-BRANCH link fails, hop 2 becomes 10.39.1.73 on the backup link.

Before the first packet, the PC uses ARP to find its gateway's MAC address. Each router replaces the Ethernet header, and the IP addresses stay the same from end to end.

**If clients were on the ISP side.** The ISP learns the server subnet through eBGP in this lab, so the path would work here. On the real Internet, 10.0.0.0/8 addresses are private and not routed. The organisation would need a public address, static NAT or port forwarding for TCP 5039 on R-HQ, a firewall rule allowing only that port, and encryption for medical files.
