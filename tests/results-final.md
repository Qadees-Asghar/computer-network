# Packet Tracer test results: final

2026-12-28 23:38, X = 39, 113 of 117 passed. Output below is copied from the devices.

| # | Test | Command | Expected | Result |
|---|---|---|---|---|
| 1 | BRANCH-PC1 gets its address by DHCP | `ipconfig /all` | Address in 10.39.0.224/27 from 10.39.0.226 | Pass |
| 2 | BRANCH-PC2 gets its address by DHCP | `ipconfig /all` | Address in 10.39.0.224/27 from 10.39.0.226 | Pass |
| 3 | BRANCH-PC3 gets its address by DHCP | `ipconfig /all` | Address in 10.39.0.224/27 from 10.39.0.226 | Pass |
| 4 | LAB-PC1 pings RECORDS-PC1 | `ping 10.39.0.11 (attempt 2)` | 4 of 4 replies | Pass |
| 5 | RECORDS-PC2 pings ADMIN-PC1 | `ping 10.39.1.11 (attempt 2)` | 4 of 4 replies | Pass |
| 6 | ADMIN-PC2 pings IT-PC1 | `ping 10.39.1.43 (attempt 2)` | 4 of 4 replies | Pass |
| 7 | IT-PC2 pings LAB-PC3 | `ping 10.39.0.202 (attempt 2)` | 4 of 4 replies | Pass |
| 8 | PHARMACY-PC1 pings RADIOLOGY-PC1 | `ping 10.39.1.75 (attempt 2)` | 4 of 4 replies | Pass |
| 9 | RADIOLOGY-PC2 pings BLOODBANK-PC1 | `ping 10.39.1.91 (attempt 2)` | 4 of 4 replies | Pass |
| 10 | BLOODBANK-PC2 pings PHARMACY-PC3 | `ping 10.39.0.138 (attempt 2)` | 4 of 4 replies | Pass |
| 11 | LAB-PC1 pings BRANCH-PC1 | `ping 10.39.0.234 (attempt 2)` | 4 of 4 replies | Pass |
| 12 | BRANCH-PC1 pings RECORDS-PC2 | `ping 10.39.0.12 (attempt 2)` | 4 of 4 replies | Pass |
| 13 | ADMIN-PC1 pings CLINIC-PC1 | `ping 10.39.1.107 (attempt 2)` | 4 of 4 replies | Pass |
| 14 | CLINIC-PC1 pings IT-PC1 | `ping 10.39.1.43 (attempt 2)` | 4 of 4 replies | Pass |
| 15 | BRANCH-PC2 pings CLINIC-PC2 | `ping 10.39.1.108 (attempt 3)` | 4 of 4 replies | Pass |
| 16 | LAB-PC1 pings APP-SERVER | `ping 10.39.1.52 (attempt 2)` | 4 of 4 replies | Pass |
| 17 | RECORDS-PC1 pings APP-SERVER | `ping 10.39.1.52` | 4 of 4 replies | Pass |
| 18 | ADMIN-PC1 pings APP-SERVER | `ping 10.39.1.52` | 4 of 4 replies | Pass |
| 19 | IT-PC1 pings APP-SERVER | `ping 10.39.1.52` | 4 of 4 replies | Pass |
| 20 | RADIOLOGY-PC1 pings APP-SERVER | `ping 10.39.1.52` | 4 of 4 replies | Pass |
| 21 | PHARMACY-PC1 pings APP-SERVER | `ping 10.39.1.52` | 4 of 4 replies | Pass |
| 22 | BLOODBANK-PC1 pings APP-SERVER | `ping 10.39.1.52` | 4 of 4 replies | Pass |
| 23 | BRANCH-PC1 pings APP-SERVER | `ping 10.39.1.52` | 4 of 4 replies | Pass |
| 24 | CLINIC-PC1 pings APP-SERVER | `ping 10.39.1.52 (attempt 2)` | 4 of 4 replies | Pass |
| 25 | ADMIN-PC2 pings ISP-WEB | `ping 198.51.100.10 (attempt 2)` | 4 of 4 replies | Pass |
| 26 | BRANCH-PC2 pings ISP-WEB | `ping 198.51.100.10` | 4 of 4 replies | Pass |
| 27 | CLINIC-PC2 pings ISP-WEB | `ping 198.51.100.10` | 4 of 4 replies | Pass |
| 28 | RECORDS-PC1 pings RECORDS-PRINTER | `ping 10.39.0.20` | 4 of 4 replies | Pass |
| 29 | CLINIC-PC3 pings BRANCH-PRINTER | `ping 10.39.0.229 (attempt 2)` | 4 of 4 replies | Pass |
| 30 | LAB-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 31 | LAB-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 32 | RECORDS-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 33 | RECORDS-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 34 | ADMIN-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 35 | ADMIN-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 36 | IT-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 37 | IT-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 38 | RADIOLOGY-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 39 | RADIOLOGY-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 40 | PHARMACY-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 41 | PHARMACY-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 42 | BLOODBANK-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 43 | BLOODBANK-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 44 | BRANCH-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 45 | BRANCH-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 46 | CLINIC-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 47 | CLINIC-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 48 | BRANCH-PC1 traces the path to APP-SERVER | `tracert 10.39.1.52` | 10.39.0.225 > 10.39.1.125 > 10.39.1.113 > 10.39.1.52 | Pass |
| 49 | BRANCH-PC1 traces the path to ISP-WEB | `tracert 198.51.100.10` | 10.39.0.225 > 10.39.1.125 > 10.39.1.113 > 203.0.113.1 > 198.51.100.10 | Pass |
| 50 | CLINIC-PC1 traces the path to APP-SERVER | `tracert 10.39.1.52` | 10.39.1.97 > 10.39.1.129 > 10.39.1.117 > 10.39.1.52 | Pass |
| 51 | CLINIC-PC1 traces the path to ISP-WEB | `tracert 198.51.100.10` | 10.39.1.97 > 10.39.1.129 > 10.39.1.121 or 10.39.1.125 > 10.39.1.113 > 203.0.113.1 > 198.51.100.10 | Pass |
| 52 | R-HQ routing table | `show ip route` | O IA to the Branch and the Clinic, B to the ISP | Pass |
| 53 | R-HQ-2 routing table | `show ip route` | O IA routes and S* default to R-CORE-2 | Pass |
| 54 | R-CORE routing table | `show ip route` | O routes and S* default to R-HQ | Pass |
| 55 | R-CORE-2 routing table | `show ip route` | O routes and S* default to R-CORE | Pass |
| 56 | R-BRANCH routing table | `show ip route` | O IA routes and S* default to R-CORE | Pass |
| 57 | R-CLINIC routing table | `show ip route` | O IA routes and S* default to R-CORE-2 | Pass |
| 58 | R-ISP routing table | `show ip route` | B route for each of the 10 LANs | Pass |
| 59 | R-CORE has 3 OSPF neighbours | `show ip ospf neighbor` | 1.1.1.1 and 5.5.5.5 and 3.3.3.3 in FULL | Pass |
| 60 | R-CORE-2 has 3 OSPF neighbours | `show ip ospf neighbor` | 4.4.4.4 and 2.2.2.2 and 6.6.6.6 in FULL | Pass |
| 61 | R-BRANCH has 2 OSPF neighbours | `show ip ospf neighbor` | 2.2.2.2 and 6.6.6.6 in FULL | Pass |
| 62 | R-CLINIC has 2 OSPF neighbours | `show ip ospf neighbor` | 5.5.5.5 and 3.3.3.3 in FULL | Pass |
| 63 | R-CORE is an area border router | `show ip ospf` | area border router | Pass |
| 64 | R-CORE-2 is an area border router | `show ip ospf` | area border router | Pass |
| 65 | R-HQ has an established BGP session | `show ip bgp summary` | ISP AS 100 with a prefix count | Pass |
| 66 | R-HQ BGP table | `show ip bgp` | 198.51.100.0 from the ISP and all 10 LANs | Pass |
| 67 | SW-HQ-1 has all HQ VLANs | `show vlan brief` | 8 named VLANs | Pass |
| 68 | SW-HQ-1 trunks are up | `show interfaces trunk` | Gig0/1, Gig0/2, Fa0/24 trunking | Pass |
| 69 | SW-HQ-2 has all HQ VLANs | `show vlan brief` | 8 named VLANs | Pass |
| 70 | SW-HQ-2 trunks are up | `show interfaces trunk` | Gig0/1, Gig0/2, Fa0/24 trunking | Pass |
| 71 | SW-HQ-3 has all HQ VLANs | `show vlan brief` | 8 named VLANs | Pass |
| 72 | SW-HQ-3 trunks are up | `show interfaces trunk` | Gig0/1, Gig0/2 trunking | Pass |
| 73 | SW-HQ-1 is the spanning-tree root | `show spanning-tree vlan 10` | This bridge is the root | Pass |
| 74 | Spanning tree blocks one ring link | `show spanning-tree vlan 10 (all HQ switches)` | One blocked port, so the ring has no loop | Pass |
| 75 | R-HQ is the active HSRP gateway | `show standby brief` | Active on all 8 VLANs | Pass |
| 76 | R-HQ-2 is the standby HSRP gateway | `show standby brief` | Standby on all 8 VLANs | Pass |
| 77 | Port security on SW-HQ-1 | `show port-security` | 6 PC ports, maximum 1, Shutdown, no violations | Pass |
| 78 | IT-PC1 logs in to R-HQ with SSH | `ssh -l admin 10.39.1.46` | R-HQ prompt | Pass |
| 79 | IT-PC1 logs in to R-HQ-2 with SSH | `ssh -l admin 10.39.1.45` | R-HQ-2 prompt | Pass |
| 80 | IT-PC1 logs in to R-CORE with SSH | `ssh -l admin 10.39.1.114` | R-CORE prompt | Pass |
| 81 | IT-PC1 logs in to R-CORE-2 with SSH | `ssh -l admin 10.39.1.118` | R-CORE-2 prompt | Pass |
| 82 | IT-PC1 logs in to R-BRANCH with SSH | `ssh -l admin 10.39.1.126` | R-BRANCH prompt | Pass |
| 83 | IT-PC1 logs in to R-CLINIC with SSH | `ssh -l admin 10.39.1.130` | R-CLINIC prompt | Pass |
| 84 | Telnet to R-HQ is refused | `telnet 10.39.1.46` | Connection closed | Pass |
| 85 | LAB-PC1 is blocked from SSH to R-HQ | `ssh -l admin 10.39.1.46` | Connection refused or closed, no password prompt | Pass |
| 86 | LAB-PC1 is blocked from SSH to R-CORE | `ssh -l admin 10.39.1.114` | Connection refused or closed, no password prompt | Pass |
| 87 | LAB-PC1 is blocked from SSH to R-CLINIC | `ssh -l admin 10.39.1.130` | Connection refused or closed, no password prompt | Pass |
| 88 | ADMIN-PC1 is blocked from SSH to R-HQ | `ssh -l admin 10.39.1.46` | Connection refused or closed, no password prompt | Pass |
| 89 | ADMIN-PC1 is blocked from SSH to R-CORE | `ssh -l admin 10.39.1.114` | Connection refused or closed, no password prompt | Pass |
| 90 | ADMIN-PC1 is blocked from SSH to R-CLINIC | `ssh -l admin 10.39.1.130` | Connection refused or closed, no password prompt | Pass |
| 91 | RADIOLOGY-PC1 is blocked from SSH to R-HQ | `ssh -l admin 10.39.1.46` | Connection refused or closed, no password prompt | Pass |
| 92 | RADIOLOGY-PC1 is blocked from SSH to R-CORE | `ssh -l admin 10.39.1.114` | Connection refused or closed, no password prompt | Pass |
| 93 | RADIOLOGY-PC1 is blocked from SSH to R-CLINIC | `ssh -l admin 10.39.1.130` | Connection refused or closed, no password prompt | Pass |
| 94 | BRANCH-PC1 is blocked from SSH to R-HQ | `ssh -l admin 10.39.1.46` | Connection refused or closed, no password prompt | Pass |
| 95 | BRANCH-PC1 is blocked from SSH to R-CORE | `ssh -l admin 10.39.1.114` | Connection refused or closed, no password prompt | Pass |
| 96 | BRANCH-PC1 is blocked from SSH to R-CLINIC | `ssh -l admin 10.39.1.130` | Connection refused or closed, no password prompt | Pass |
| 97 | CLINIC-PC1 is blocked from SSH to R-HQ | `ssh -l admin 10.39.1.46` | Connection refused or closed, no password prompt | Pass |
| 98 | CLINIC-PC1 is blocked from SSH to R-CORE | `ssh -l admin 10.39.1.114` | Connection refused or closed, no password prompt | Pass |
| 99 | CLINIC-PC1 is blocked from SSH to R-CLINIC | `ssh -l admin 10.39.1.130` | Connection refused or closed, no password prompt | Pass |
| 100 | Access list on R-HQ | `show access-lists` | Permit IT Management, deny any, with matches | Pass |
| 101 | R-CORE to R-BRANCH link fails during a ping: traffic recovers | `ping -n 40 10.39.1.52 while R-CORE GigabitEthernet0/1 is shut down` | Replies return; last 5 all answered | Pass |
| 102 | R-BRANCH uses the floating default route | `show ip route (link down)` | S* [200/0] via 10.39.1.134 | Pass |
| 103 | BRANCH-PC1 traces the path to APP-SERVER through the Clinic | `tracert 10.39.1.52` | 10.39.0.225 > 10.39.1.134 > 10.39.1.129 > 10.39.1.117 > 10.39.1.52 | Pass |
| 104 | BRANCH-PC2 pings ISP-WEB through the Clinic | `ping 198.51.100.10` | 4 of 4 replies | Pass |
| 105 | LAB-PC1 pings BRANCH-PC1 through the Clinic | `ping 10.39.0.234` | 4 of 4 replies | Pass |
| 106 | R-BRANCH returns to the R-CORE link | `show ip route (link restored)` | S* [1/0] via 10.39.1.125 | Pass |
| 107 | BRANCH-PC1 traces the path to APP-SERVER after the link returns | `tracert 10.39.1.52` | 10.39.0.225 > 10.39.1.125 > 10.39.1.113 > 10.39.1.52 | Pass |
| 108 | R-HQ trunk fails during a ping: HSRP keeps the gateway | `ping -n 40 10.39.1.52 while R-HQ GigabitEthernet0/0 is shut down` | Replies return; last 5 all answered | Pass |
| 109 | R-HQ-2 becomes the active gateway | `show standby brief (R-HQ trunk down)` | Active on all 8 VLANs | Pass |
| 110 | LAB-PC2 pings RECORDS-PC1 through R-HQ-2 | `ping 10.39.0.11 (attempt 2)` | 4 of 4 replies | Pass |
| 111 | ADMIN-PC1 pings CLINIC-PC1 through R-HQ-2 | `ping 10.39.1.107` | 4 of 4 replies | Pass |
| 112 | LAB-PC1 traces the path to ISP-WEB through R-HQ-2 | `tracert 198.51.100.10` | 10.39.0.221 > 10.39.1.118 > 10.39.1.121 > 10.39.1.113 > 203.0.113.1 > 198.51.100.10 | Pass |
| 113 | R-HQ takes the gateway back (preempt) | `show standby brief (trunk restored)` | Active on all 8 VLANs | Pass |
| 114 | SW-HQ-1 to SW-HQ-2 trunk fails during a ping: STP reroutes | `ping -n 80 10.39.1.52 while SW-HQ-1 GigabitEthernet0/2 is shut down` | Replies return; last 5 all answered | FAIL |
| 115 | SW-HQ-3 forwards on both ring ports | `show spanning-tree vlan 30 (trunk down)` | No blocked port | FAIL |
| 116 | IT-PC1 pings LAB-PC1 through SW-HQ-3 | `ping 10.39.0.203 (attempt 3)` | 4 of 4 replies | FAIL |
| 117 | ADMIN-PC2 pings APP-SERVER after the trunk returns | `ping 10.39.1.52 (attempt 3)` | 4 of 4 replies | FAIL |

## 1. BRANCH-PC1 gets its address by DHCP

```
ipconfig /all

FastEthernet0 Connection:(default port)

   Connection-specific DNS Suffix..: 
   Physical Address................: 0002.17D1.037A
   Link-local IPv6 Address.........: FE80::202:17FF:FED1:37A
   IPv6 Address....................: ::
   IPv4 Address....................: 10.39.0.234
   Subnet Mask.....................: 255.255.255.224
   Default Gateway.................: ::
                                     10.39.0.225
   DHCP Servers....................: 10.39.0.226
   DHCPv6 IAID.....................: 
   DHCPv6 Client DUID..............: 00-01-00-01-40-EB-CA-C0-00-02-17-D1-03-7A
   DNS Servers.....................: ::
                                     10.39.1.50

Bluetooth Connection:

   Connection-specific DNS Suffix..: 
   Physical Address................: 0009.7C8C.EABD
   Link-local IPv6 Address.........: ::
 --More--
```

## 2. BRANCH-PC2 gets its address by DHCP

```
ipconfig /all

FastEthernet0 Connection:(default port)

   Connection-specific DNS Suffix..: 
   Physical Address................: 0060.2FE7.C480
   Link-local IPv6 Address.........: FE80::260:2FFF:FEE7:C480
   IPv6 Address....................: ::
   IPv4 Address....................: 10.39.0.235
   Subnet Mask.....................: 255.255.255.224
   Default Gateway.................: ::
                                     10.39.0.225
   DHCP Servers....................: 10.39.0.226
   DHCPv6 IAID.....................: 
   DHCPv6 Client DUID..............: 00-01-00-01-62-7C-1B-DD-00-60-2F-E7-C4-80
   DNS Servers.....................: ::
                                     10.39.1.50

Bluetooth Connection:

   Connection-specific DNS Suffix..: 
   Physical Address................: 00D0.5878.4E1C
   Link-local IPv6 Address.........: ::
 --More--
```

## 3. BRANCH-PC3 gets its address by DHCP

```
ipconfig /all

FastEthernet0 Connection:(default port)

   Connection-specific DNS Suffix..: 
   Physical Address................: 0002.1613.DDE4
   Link-local IPv6 Address.........: FE80::202:16FF:FE13:DDE4
   IPv6 Address....................: ::
   IPv4 Address....................: 10.39.0.236
   Subnet Mask.....................: 255.255.255.224
   Default Gateway.................: ::
                                     10.39.0.225
   DHCP Servers....................: 10.39.0.226
   DHCPv6 IAID.....................: 
   DHCPv6 Client DUID..............: 00-01-00-01-17-97-30-94-00-02-16-13-DD-E4
   DNS Servers.....................: ::
                                     10.39.1.50

Bluetooth Connection:

   Connection-specific DNS Suffix..: 
   Physical Address................: 0004.9A6E.0399
   Link-local IPv6 Address.........: ::
 --More--
```

## 4. LAB-PC1 pings RECORDS-PC1

```
ping 10.39.0.11

Pinging 10.39.0.11 with 32 bytes of data:

Reply from 10.39.0.11: bytes=32 time=12ms TTL=127
Reply from 10.39.0.11: bytes=32 time=1ms TTL=127
Reply from 10.39.0.11: bytes=32 time=43ms TTL=127
Reply from 10.39.0.11: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.0.11:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 43ms, Average = 14ms

C:\>
```

## 5. RECORDS-PC2 pings ADMIN-PC1

```
ping 10.39.1.11

Pinging 10.39.1.11 with 32 bytes of data:

Reply from 10.39.1.11: bytes=32 time=1ms TTL=127
Reply from 10.39.1.11: bytes=32 time=1ms TTL=127
Reply from 10.39.1.11: bytes=32 time=53ms TTL=127
Reply from 10.39.1.11: bytes=32 time=20ms TTL=127

Ping statistics for 10.39.1.11:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 1ms, Maximum = 53ms, Average = 18ms

C:\>
```

## 6. ADMIN-PC2 pings IT-PC1

```
ping 10.39.1.43

Pinging 10.39.1.43 with 32 bytes of data:

Reply from 10.39.1.43: bytes=32 time=33ms TTL=127
Reply from 10.39.1.43: bytes=32 time=10ms TTL=127
Reply from 10.39.1.43: bytes=32 time<1ms TTL=127
Reply from 10.39.1.43: bytes=32 time=13ms TTL=127

Ping statistics for 10.39.1.43:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 33ms, Average = 14ms

C:\>
```

## 7. IT-PC2 pings LAB-PC3

```
ping 10.39.0.202

Pinging 10.39.0.202 with 32 bytes of data:

Reply from 10.39.0.202: bytes=32 time=15ms TTL=127
Reply from 10.39.0.202: bytes=32 time<1ms TTL=127
Reply from 10.39.0.202: bytes=32 time<1ms TTL=127
Reply from 10.39.0.202: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.0.202:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 15ms, Average = 3ms

C:\>
```

## 8. PHARMACY-PC1 pings RADIOLOGY-PC1

```
ping 10.39.1.75

Pinging 10.39.1.75 with 32 bytes of data:

Reply from 10.39.1.75: bytes=32 time<1ms TTL=127
Reply from 10.39.1.75: bytes=32 time<1ms TTL=127
Reply from 10.39.1.75: bytes=32 time=39ms TTL=127
Reply from 10.39.1.75: bytes=32 time=1ms TTL=127

Ping statistics for 10.39.1.75:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 39ms, Average = 10ms

C:\>
```

## 9. RADIOLOGY-PC2 pings BLOODBANK-PC1

```
ping 10.39.1.91

Pinging 10.39.1.91 with 32 bytes of data:

Reply from 10.39.1.91: bytes=32 time=30ms TTL=127
Reply from 10.39.1.91: bytes=32 time<1ms TTL=127
Reply from 10.39.1.91: bytes=32 time<1ms TTL=127
Reply from 10.39.1.91: bytes=32 time=17ms TTL=127

Ping statistics for 10.39.1.91:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 30ms, Average = 11ms

C:\>
```

## 10. BLOODBANK-PC2 pings PHARMACY-PC3

```
ping 10.39.0.138

Pinging 10.39.0.138 with 32 bytes of data:

Reply from 10.39.0.138: bytes=32 time=30ms TTL=127
Reply from 10.39.0.138: bytes=32 time=1ms TTL=127
Reply from 10.39.0.138: bytes=32 time<1ms TTL=127
Reply from 10.39.0.138: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.0.138:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 30ms, Average = 7ms

C:\>
```

## 11. LAB-PC1 pings BRANCH-PC1

```
ping 10.39.0.234

Pinging 10.39.0.234 with 32 bytes of data:

Reply from 10.39.0.234: bytes=32 time=12ms TTL=125
Reply from 10.39.0.234: bytes=32 time=11ms TTL=125
Reply from 10.39.0.234: bytes=32 time=11ms TTL=125
Reply from 10.39.0.234: bytes=32 time=10ms TTL=125

Ping statistics for 10.39.0.234:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 10ms, Maximum = 12ms, Average = 11ms

C:\>
```

## 12. BRANCH-PC1 pings RECORDS-PC2

```
ping 10.39.0.12

Pinging 10.39.0.12 with 32 bytes of data:

Reply from 10.39.0.12: bytes=32 time=14ms TTL=125
Reply from 10.39.0.12: bytes=32 time=11ms TTL=125
Reply from 10.39.0.12: bytes=32 time=10ms TTL=125
Reply from 10.39.0.12: bytes=32 time<1ms TTL=125

Ping statistics for 10.39.0.12:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 14ms, Average = 8ms

C:\>
```

## 13. ADMIN-PC1 pings CLINIC-PC1

```
ping 10.39.1.107

Pinging 10.39.1.107 with 32 bytes of data:

Reply from 10.39.1.107: bytes=32 time=24ms TTL=125
Reply from 10.39.1.107: bytes=32 time=24ms TTL=125
Reply from 10.39.1.107: bytes=32 time=47ms TTL=125
Reply from 10.39.1.107: bytes=32 time=56ms TTL=125

Ping statistics for 10.39.1.107:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 24ms, Maximum = 56ms, Average = 37ms

C:\>
```

## 14. CLINIC-PC1 pings IT-PC1

```
ping 10.39.1.43

Pinging 10.39.1.43 with 32 bytes of data:

Reply from 10.39.1.43: bytes=32 time<1ms TTL=124
Reply from 10.39.1.43: bytes=32 time=11ms TTL=124
Reply from 10.39.1.43: bytes=32 time=22ms TTL=124
Reply from 10.39.1.43: bytes=32 time=1ms TTL=124

Ping statistics for 10.39.1.43:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 22ms, Average = 8ms

C:\>
```

## 15. BRANCH-PC2 pings CLINIC-PC2

```
ping 10.39.1.108

Pinging 10.39.1.108 with 32 bytes of data:

Reply from 10.39.1.108: bytes=32 time=22ms TTL=126
Reply from 10.39.1.108: bytes=32 time=34ms TTL=126
Reply from 10.39.1.108: bytes=32 time=11ms TTL=126
Reply from 10.39.1.108: bytes=32 time=14ms TTL=126

Ping statistics for 10.39.1.108:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 11ms, Maximum = 34ms, Average = 20ms

C:\>
```

## 16. LAB-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time=44ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4ms TTL=127
Reply from 10.39.1.52: bytes=32 time=37ms TTL=127

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 44ms, Average = 21ms

C:\>
```

## 17. RECORDS-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time=1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12ms TTL=127

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 21ms, Average = 8ms

C:\>
```

## 18. ADMIN-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14ms TTL=127
Reply from 10.39.1.52: bytes=32 time=23ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 23ms, Average = 9ms

C:\>
```

## 19. IT-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time=11ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=42ms TTL=127

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 42ms, Average = 13ms

C:\>
```

## 20. RADIOLOGY-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time=12ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 12ms, Average = 3ms

C:\>
```

## 21. PHARMACY-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=23ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 23ms, Average = 11ms

C:\>
```

## 22. BLOODBANK-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time=16ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22ms TTL=127

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 1ms, Maximum = 22ms, Average = 12ms

C:\>
```

## 23. BRANCH-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time=11ms TTL=125

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 11ms, Average = 2ms

C:\>
```

## 24. CLINIC-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time=24ms TTL=124
Reply from 10.39.1.52: bytes=32 time=41ms TTL=124
Reply from 10.39.1.52: bytes=32 time=10ms TTL=124
Reply from 10.39.1.52: bytes=32 time=34ms TTL=124

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 10ms, Maximum = 41ms, Average = 27ms

C:\>
```

## 25. ADMIN-PC2 pings ISP-WEB

```
ping 198.51.100.10

Pinging 198.51.100.10 with 32 bytes of data:

Reply from 198.51.100.10: bytes=32 time=12ms TTL=126
Reply from 198.51.100.10: bytes=32 time<1ms TTL=126
Reply from 198.51.100.10: bytes=32 time<1ms TTL=126
Reply from 198.51.100.10: bytes=32 time<1ms TTL=126

Ping statistics for 198.51.100.10:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 12ms, Average = 3ms

C:\>
```

## 26. BRANCH-PC2 pings ISP-WEB

```
ping 198.51.100.10

Pinging 198.51.100.10 with 32 bytes of data:

Reply from 198.51.100.10: bytes=32 time=11ms TTL=124
Reply from 198.51.100.10: bytes=32 time=19ms TTL=124
Reply from 198.51.100.10: bytes=32 time<1ms TTL=124
Reply from 198.51.100.10: bytes=32 time=11ms TTL=124

Ping statistics for 198.51.100.10:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 19ms, Average = 10ms

C:\>
```

## 27. CLINIC-PC2 pings ISP-WEB

```
ping 198.51.100.10

Pinging 198.51.100.10 with 32 bytes of data:

Reply from 198.51.100.10: bytes=32 time=23ms TTL=123
Reply from 198.51.100.10: bytes=32 time=23ms TTL=123
Reply from 198.51.100.10: bytes=32 time=10ms TTL=123
Reply from 198.51.100.10: bytes=32 time=22ms TTL=123

Ping statistics for 198.51.100.10:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 10ms, Maximum = 23ms, Average = 19ms

C:\>
```

## 28. RECORDS-PC1 pings RECORDS-PRINTER

```
ping 10.39.0.20

Pinging 10.39.0.20 with 32 bytes of data:

Reply from 10.39.0.20: bytes=32 time=1ms TTL=128
Reply from 10.39.0.20: bytes=32 time<1ms TTL=128
Reply from 10.39.0.20: bytes=32 time=41ms TTL=128
Reply from 10.39.0.20: bytes=32 time<1ms TTL=128

Ping statistics for 10.39.0.20:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 41ms, Average = 10ms

C:\>
```

## 29. CLINIC-PC3 pings BRANCH-PRINTER

```
ping 10.39.0.229

Pinging 10.39.0.229 with 32 bytes of data:

Reply from 10.39.0.229: bytes=32 time=1ms TTL=126
Reply from 10.39.0.229: bytes=32 time=1ms TTL=126
Reply from 10.39.0.229: bytes=32 time<1ms TTL=126
Reply from 10.39.0.229: bytes=32 time<1ms TTL=126

Ping statistics for 10.39.0.229:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 1ms, Average = 0ms

C:\>
```

## 30. LAB-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital, the regional healthcare branch and the emergency clinic.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, IT Management, Radiology, Pharmacy, Blood Bank. Sites: central hospital, regional branch, emergency clinic.</p></center></body></html>
```

## 31. LAB-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 32. RECORDS-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital, the regional healthcare branch and the emergency clinic.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, IT Management, Radiology, Pharmacy, Blood Bank. Sites: central hospital, regional branch, emergency clinic.</p></center></body></html>
```

## 33. RECORDS-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 34. ADMIN-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital, the regional healthcare branch and the emergency clinic.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, IT Management, Radiology, Pharmacy, Blood Bank. Sites: central hospital, regional branch, emergency clinic.</p></center></body></html>
```

## 35. ADMIN-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 36. IT-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital, the regional healthcare branch and the emergency clinic.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, IT Management, Radiology, Pharmacy, Blood Bank. Sites: central hospital, regional branch, emergency clinic.</p></center></body></html>
```

## 37. IT-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 38. RADIOLOGY-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital, the regional healthcare branch and the emergency clinic.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, IT Management, Radiology, Pharmacy, Blood Bank. Sites: central hospital, regional branch, emergency clinic.</p></center></body></html>
```

## 39. RADIOLOGY-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 40. PHARMACY-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital, the regional healthcare branch and the emergency clinic.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, IT Management, Radiology, Pharmacy, Blood Bank. Sites: central hospital, regional branch, emergency clinic.</p></center></body></html>
```

## 41. PHARMACY-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 42. BLOODBANK-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital, the regional healthcare branch and the emergency clinic.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, IT Management, Radiology, Pharmacy, Blood Bank. Sites: central hospital, regional branch, emergency clinic.</p></center></body></html>
```

## 43. BLOODBANK-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 44. BRANCH-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital, the regional healthcare branch and the emergency clinic.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, IT Management, Radiology, Pharmacy, Blood Bank. Sites: central hospital, regional branch, emergency clinic.</p></center></body></html>
```

## 45. BRANCH-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 46. CLINIC-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital, the regional healthcare branch and the emergency clinic.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, IT Management, Radiology, Pharmacy, Blood Bank. Sites: central hospital, regional branch, emergency clinic.</p></center></body></html>
```

## 47. CLINIC-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 48. BRANCH-PC1 traces the path to APP-SERVER

```
tracert 10.39.1.52

Tracing route to 10.39.1.52 over a maximum of 30 hops: 

  1   0 ms      0 ms      11 ms     10.39.0.225
  2   0 ms      0 ms      8 ms      10.39.1.125
  3   22 ms     0 ms      13 ms     10.39.1.113
  4   23 ms     14 ms     46 ms     10.39.1.52

Trace complete.

C:\>
```

## 49. BRANCH-PC1 traces the path to ISP-WEB

```
tracert 198.51.100.10

Tracing route to 198.51.100.10 over a maximum of 30 hops: 

  1   0 ms      1 ms      0 ms      10.39.0.225
  2   0 ms      0 ms      0 ms      10.39.1.125
  3   0 ms      0 ms      0 ms      10.39.1.113
  4   34 ms     10 ms     50 ms     203.0.113.1
  5   35 ms     10 ms     0 ms      198.51.100.10

Trace complete.

C:\>
```

## 50. CLINIC-PC1 traces the path to APP-SERVER

```
tracert 10.39.1.52

Tracing route to 10.39.1.52 over a maximum of 30 hops: 

  1   0 ms      0 ms      0 ms      10.39.1.97
  2   0 ms      0 ms      0 ms      10.39.1.129
  3   21 ms     0 ms      0 ms      10.39.1.117
  4   10 ms     28 ms     11 ms     10.39.1.52

Trace complete.

C:\>
```

## 51. CLINIC-PC1 traces the path to ISP-WEB

```
tracert 198.51.100.10

Tracing route to 198.51.100.10 over a maximum of 30 hops: 

  1   0 ms      0 ms      0 ms      10.39.1.97
  2   12 ms     0 ms      11 ms     10.39.1.129
  3   0 ms      0 ms      1 ms      10.39.1.125
  4   0 ms      104 ms    11 ms     10.39.1.113
  5   11 ms     0 ms      10 ms     203.0.113.1
  6   10 ms     26 ms     0 ms      198.51.100.10

Trace complete.

C:\>
```

## 52. R-HQ routing table

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is not set

     10.0.0.0/8 is variably subnetted, 25 subnets, 6 masks
C       10.39.0.0/25 is directly connected, GigabitEthernet0/0.20
L       10.39.0.126/32 is directly connected, GigabitEthernet0/0.20
C       10.39.0.128/26 is directly connected, GigabitEthernet0/0.70
L       10.39.0.190/32 is directly connected, GigabitEthernet0/0.70
C       10.39.0.192/27 is directly connected, GigabitEthernet0/0.10
L       10.39.0.222/32 is directly connected, GigabitEthernet0/0.10
O IA    10.39.0.224/27 [110/3] via 10.39.1.114, 00:06:52, GigabitEthernet0/2
C       10.39.1.0/27 is directly connected, GigabitEthernet0/0.30
L       10.39.1.30/32 is directly connected, GigabitEthernet0/0.30
C       10.39.1.32/28 is directly connected, GigabitEthernet0/0.40
L       10.39.1.46/32 is directly connected, GigabitEthernet0/0.40
C       10.39.1.48/28 is directly connected, GigabitEthernet0/0.100
L       10.39.1.62/32 is directly connected, GigabitEthernet0/0.100
C       10.39.1.64/28 is directly connected, GigabitEthernet0/0.50
L       10.39.1.78/32 is directly connected, GigabitEthernet0/0.50
C       10.39.1.80/28 is directly connected, GigabitEthernet0/0.80
L       10.39.1.94/32 is directly connected, GigabitEthernet0/0.80
O IA    10.39.1.96/28 [110/4] via 10.39.1.114, 00:07:02, GigabitEthernet0/2
C       10.39.1.112/30 is directly connected, GigabitEthernet0/2
L       10.39.1.113/32 is directly connected, GigabitEthernet0/2
O       10.39.1.116/30 [110/3] via 10.39.1.114, 00:07:02, GigabitEthernet0/2
O       10.39.1.120/30 [110/2] via 10.39.1.114, 00:07:02, GigabitEthernet0/2
O IA    10.39.1.124/30 [110/2] via 10.39.1.114, 00:07:17, GigabitEthernet0/2
O IA    10.39.1.128/30 [110/3] via 10.39.1.114, 00:07:02, GigabitEthernet0/2
O IA    10.39.1.132/30 [110/3] via 10.39.1.114, 00:06:52, GigabitEthernet0/2
B    198.51.100.0/24 [20/0] via 203.0.113.1, 00:00:00
     203.0.113.0/24 is variably subnetted, 2 subnets, 2 masks
C       203.0.113.0/30 is directly connected, GigabitEthernet0/1
L       203.0.113.2/32 is directly connected, GigabitEthernet0/1

R-HQ#
```

## 53. R-HQ-2 routing table

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 10.39.1.118 to network 0.0.0.0

     10.0.0.0/8 is variably subnetted, 25 subnets, 6 masks
C       10.39.0.0/25 is directly connected, GigabitEthernet0/0.20
L       10.39.0.125/32 is directly connected, GigabitEthernet0/0.20
C       10.39.0.128/26 is directly connected, GigabitEthernet0/0.70
L       10.39.0.189/32 is directly connected, GigabitEthernet0/0.70
C       10.39.0.192/27 is directly connected, GigabitEthernet0/0.10
L       10.39.0.221/32 is directly connected, GigabitEthernet0/0.10
O IA    10.39.0.224/27 [110/4] via 10.39.1.118, 00:06:59, GigabitEthernet0/1
C       10.39.1.0/27 is directly connected, GigabitEthernet0/0.30
L       10.39.1.29/32 is directly connected, GigabitEthernet0/0.30
C       10.39.1.32/28 is directly connected, GigabitEthernet0/0.40
L       10.39.1.45/32 is directly connected, GigabitEthernet0/0.40
C       10.39.1.48/28 is directly connected, GigabitEthernet0/0.100
L       10.39.1.61/32 is directly connected, GigabitEthernet0/0.100
C       10.39.1.64/28 is directly connected, GigabitEthernet0/0.50
L       10.39.1.77/32 is directly connected, GigabitEthernet0/0.50
C       10.39.1.80/28 is directly connected, GigabitEthernet0/0.80
L       10.39.1.93/32 is directly connected, GigabitEthernet0/0.80
O IA    10.39.1.96/28 [110/3] via 10.39.1.118, 00:07:09, GigabitEthernet0/1
O       10.39.1.112/30 [110/3] via 10.39.1.118, 00:06:59, GigabitEthernet0/1
C       10.39.1.116/30 is directly connected, GigabitEthernet0/1
L       10.39.1.117/32 is directly connected, GigabitEthernet0/1
O       10.39.1.120/30 [110/2] via 10.39.1.118, 00:07:09, GigabitEthernet0/1
O IA    10.39.1.124/30 [110/3] via 10.39.1.118, 00:06:59, GigabitEthernet0/1
O IA    10.39.1.128/30 [110/2] via 10.39.1.118, 00:07:09, GigabitEthernet0/1
O IA    10.39.1.132/30 [110/3] via 10.39.1.118, 00:07:09, GigabitEthernet0/1
S*   0.0.0.0/0 [1/0] via 10.39.1.118

R-HQ-2#
```

## 54. R-CORE routing table

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 10.39.1.113 to network 0.0.0.0

     10.0.0.0/8 is variably subnetted, 19 subnets, 6 masks
O       10.39.0.0/25 [110/2] via 10.39.1.113, 00:07:11, GigabitEthernet0/0
O       10.39.0.128/26 [110/2] via 10.39.1.113, 00:07:11, GigabitEthernet0/0
O       10.39.0.192/27 [110/2] via 10.39.1.113, 00:07:11, GigabitEthernet0/0
O       10.39.0.224/27 [110/2] via 10.39.1.126, 00:07:06, GigabitEthernet0/1
O       10.39.1.0/27 [110/2] via 10.39.1.113, 00:07:11, GigabitEthernet0/0
O       10.39.1.32/28 [110/2] via 10.39.1.113, 00:07:11, GigabitEthernet0/0
O       10.39.1.48/28 [110/2] via 10.39.1.113, 00:07:11, GigabitEthernet0/0
O       10.39.1.64/28 [110/2] via 10.39.1.113, 00:07:11, GigabitEthernet0/0
O       10.39.1.80/28 [110/2] via 10.39.1.113, 00:07:11, GigabitEthernet0/0
O IA    10.39.1.96/28 [110/3] via 10.39.1.122, 00:07:11, GigabitEthernet0/2
                      [110/3] via 10.39.1.126, 00:07:06, GigabitEthernet0/1
C       10.39.1.112/30 is directly connected, GigabitEthernet0/0
L       10.39.1.114/32 is directly connected, GigabitEthernet0/0
O       10.39.1.116/30 [110/2] via 10.39.1.122, 00:07:11, GigabitEthernet0/2
C       10.39.1.120/30 is directly connected, GigabitEthernet0/2
L       10.39.1.121/32 is directly connected, GigabitEthernet0/2
C       10.39.1.124/30 is directly connected, GigabitEthernet0/1
L       10.39.1.125/32 is directly connected, GigabitEthernet0/1
O IA    10.39.1.128/30 [110/2] via 10.39.1.122, 00:07:11, GigabitEthernet0/2
O       10.39.1.132/30 [110/2] via 10.39.1.126, 00:07:06, GigabitEthernet0/1
S*   0.0.0.0/0 [1/0] via 10.39.1.113

R-CORE#
```

## 55. R-CORE-2 routing table

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 10.39.1.121 to network 0.0.0.0

     10.0.0.0/8 is variably subnetted, 19 subnets, 6 masks
O       10.39.0.0/25 [110/2] via 10.39.1.117, 00:07:14, GigabitEthernet0/0
O       10.39.0.128/26 [110/2] via 10.39.1.117, 00:07:14, GigabitEthernet0/0
O       10.39.0.192/27 [110/2] via 10.39.1.117, 00:07:14, GigabitEthernet0/0
O       10.39.0.224/27 [110/3] via 10.39.1.130, 00:07:09, GigabitEthernet0/1
O       10.39.1.0/27 [110/2] via 10.39.1.117, 00:07:14, GigabitEthernet0/0
O       10.39.1.32/28 [110/2] via 10.39.1.117, 00:07:14, GigabitEthernet0/0
O       10.39.1.48/28 [110/2] via 10.39.1.117, 00:07:14, GigabitEthernet0/0
O       10.39.1.64/28 [110/2] via 10.39.1.117, 00:07:14, GigabitEthernet0/0
O       10.39.1.80/28 [110/2] via 10.39.1.117, 00:07:14, GigabitEthernet0/0
O       10.39.1.96/28 [110/2] via 10.39.1.130, 00:07:19, GigabitEthernet0/1
O       10.39.1.112/30 [110/2] via 10.39.1.121, 00:07:14, GigabitEthernet0/2
C       10.39.1.116/30 is directly connected, GigabitEthernet0/0
L       10.39.1.118/32 is directly connected, GigabitEthernet0/0
C       10.39.1.120/30 is directly connected, GigabitEthernet0/2
L       10.39.1.122/32 is directly connected, GigabitEthernet0/2
O IA    10.39.1.124/30 [110/2] via 10.39.1.121, 00:07:14, GigabitEthernet0/2
C       10.39.1.128/30 is directly connected, GigabitEthernet0/1
L       10.39.1.129/32 is directly connected, GigabitEthernet0/1
O       10.39.1.132/30 [110/2] via 10.39.1.130, 00:07:09, GigabitEthernet0/1
S*   0.0.0.0/0 [1/0] via 10.39.1.121

R-CORE-2#
```

## 56. R-BRANCH routing table

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 10.39.1.125 to network 0.0.0.0

     10.0.0.0/8 is variably subnetted, 19 subnets, 6 masks
O IA    10.39.0.0/25 [110/3] via 10.39.1.125, 00:07:10, GigabitEthernet0/0
O IA    10.39.0.128/26 [110/3] via 10.39.1.125, 00:07:10, GigabitEthernet0/0
O IA    10.39.0.192/27 [110/3] via 10.39.1.125, 00:07:10, GigabitEthernet0/0
C       10.39.0.224/27 is directly connected, GigabitEthernet0/1
L       10.39.0.225/32 is directly connected, GigabitEthernet0/1
O IA    10.39.1.0/27 [110/3] via 10.39.1.125, 00:07:10, GigabitEthernet0/0
O IA    10.39.1.32/28 [110/3] via 10.39.1.125, 00:07:10, GigabitEthernet0/0
O IA    10.39.1.48/28 [110/3] via 10.39.1.125, 00:07:10, GigabitEthernet0/0
O IA    10.39.1.64/28 [110/3] via 10.39.1.125, 00:07:10, GigabitEthernet0/0
O IA    10.39.1.80/28 [110/3] via 10.39.1.125, 00:07:10, GigabitEthernet0/0
O       10.39.1.96/28 [110/2] via 10.39.1.134, 00:07:20, GigabitEthernet0/2
O IA    10.39.1.112/30 [110/2] via 10.39.1.125, 00:07:20, GigabitEthernet0/0
O IA    10.39.1.116/30 [110/3] via 10.39.1.134, 00:07:20, GigabitEthernet0/2
                       [110/3] via 10.39.1.125, 00:07:10, GigabitEthernet0/0
O IA    10.39.1.120/30 [110/2] via 10.39.1.125, 00:07:20, GigabitEthernet0/0
C       10.39.1.124/30 is directly connected, GigabitEthernet0/0
L       10.39.1.126/32 is directly connected, GigabitEthernet0/0
O       10.39.1.128/30 [110/2] via 10.39.1.134, 00:07:20, GigabitEthernet0/2
C       10.39.1.132/30 is directly connected, GigabitEthernet0/2
L       10.39.1.133/32 is directly connected, GigabitEthernet0/2
S*   0.0.0.0/0 [1/0] via 10.39.1.125

R-BRANCH#
```

## 57. R-CLINIC routing table

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 10.39.1.129 to network 0.0.0.0

     10.0.0.0/8 is variably subnetted, 19 subnets, 6 masks
O IA    10.39.0.0/25 [110/3] via 10.39.1.129, 00:07:12, GigabitEthernet0/0
O IA    10.39.0.128/26 [110/3] via 10.39.1.129, 00:07:12, GigabitEthernet0/0
O IA    10.39.0.192/27 [110/3] via 10.39.1.129, 00:07:12, GigabitEthernet0/0
O       10.39.0.224/27 [110/2] via 10.39.1.133, 00:07:22, GigabitEthernet0/2
O IA    10.39.1.0/27 [110/3] via 10.39.1.129, 00:07:12, GigabitEthernet0/0
O IA    10.39.1.32/28 [110/3] via 10.39.1.129, 00:07:12, GigabitEthernet0/0
O IA    10.39.1.48/28 [110/3] via 10.39.1.129, 00:07:12, GigabitEthernet0/0
O IA    10.39.1.64/28 [110/3] via 10.39.1.129, 00:07:12, GigabitEthernet0/0
O IA    10.39.1.80/28 [110/3] via 10.39.1.129, 00:07:12, GigabitEthernet0/0
C       10.39.1.96/28 is directly connected, GigabitEthernet0/1
L       10.39.1.97/32 is directly connected, GigabitEthernet0/1
O IA    10.39.1.112/30 [110/3] via 10.39.1.133, 00:07:22, GigabitEthernet0/2
                       [110/3] via 10.39.1.129, 00:07:12, GigabitEthernet0/0
O IA    10.39.1.116/30 [110/2] via 10.39.1.129, 00:07:22, GigabitEthernet0/0
O IA    10.39.1.120/30 [110/2] via 10.39.1.129, 00:07:22, GigabitEthernet0/0
O       10.39.1.124/30 [110/2] via 10.39.1.133, 00:07:22, GigabitEthernet0/2
C       10.39.1.128/30 is directly connected, GigabitEthernet0/0
L       10.39.1.130/32 is directly connected, GigabitEthernet0/0
C       10.39.1.132/30 is directly connected, GigabitEthernet0/2
L       10.39.1.134/32 is directly connected, GigabitEthernet0/2
S*   0.0.0.0/0 [1/0] via 10.39.1.129

R-CLINIC#
```

## 58. R-ISP routing table

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is not set

     10.0.0.0/8 is variably subnetted, 10 subnets, 4 masks
B       10.39.0.0/25 [20/0] via 203.0.113.2, 00:00:00
B       10.39.0.128/26 [20/0] via 203.0.113.2, 00:00:00
B       10.39.0.192/27 [20/0] via 203.0.113.2, 00:00:00
B       10.39.0.224/27 [20/0] via 203.0.113.2, 00:00:00
B       10.39.1.0/27 [20/0] via 203.0.113.2, 00:00:00
B       10.39.1.32/28 [20/0] via 203.0.113.2, 00:00:00
B       10.39.1.48/28 [20/0] via 203.0.113.2, 00:00:00
B       10.39.1.64/28 [20/0] via 203.0.113.2, 00:00:00
B       10.39.1.80/28 [20/0] via 203.0.113.2, 00:00:00
B       10.39.1.96/28 [20/0] via 203.0.113.2, 00:00:00
     198.51.100.0/24 is variably subnetted, 2 subnets, 2 masks
C       198.51.100.0/24 is directly connected, GigabitEthernet0/1
L       198.51.100.1/32 is directly connected, GigabitEthernet0/1
     203.0.113.0/24 is variably subnetted, 2 subnets, 2 masks
C       203.0.113.0/30 is directly connected, GigabitEthernet0/0
L       203.0.113.1/32 is directly connected, GigabitEthernet0/0

R-ISP#
```

## 59. R-CORE has 3 OSPF neighbours

```
show ip ospf neighbor


Neighbor ID     Pri   State           Dead Time   Address         Interface
1.1.1.1           1   FULL/BDR        00:00:36    10.39.1.113     GigabitEthernet0/0
5.5.5.5           1   FULL/DR         00:00:35    10.39.1.122     GigabitEthernet0/2
3.3.3.3           1   FULL/DR         00:00:35    10.39.1.126     GigabitEthernet0/1
R-CORE#
```

## 60. R-CORE-2 has 3 OSPF neighbours

```
show ip ospf neighbor


Neighbor ID     Pri   State           Dead Time   Address         Interface
2.2.2.2           1   FULL/BDR        00:00:35    10.39.1.121     GigabitEthernet0/2
4.4.4.4           1   FULL/BDR        00:00:34    10.39.1.117     GigabitEthernet0/0
6.6.6.6           1   FULL/DR         00:00:34    10.39.1.130     GigabitEthernet0/1
R-CORE-2#
```

## 61. R-BRANCH has 2 OSPF neighbours

```
show ip ospf neighbor


Neighbor ID     Pri   State           Dead Time   Address         Interface
2.2.2.2           1   FULL/BDR        00:00:33    10.39.1.125     GigabitEthernet0/0
6.6.6.6           1   FULL/DR         00:00:33    10.39.1.134     GigabitEthernet0/2
R-BRANCH#
```

## 62. R-CLINIC has 2 OSPF neighbours

```
show ip ospf neighbor


Neighbor ID     Pri   State           Dead Time   Address         Interface
3.3.3.3           1   FULL/BDR        00:00:32    10.39.1.133     GigabitEthernet0/2
5.5.5.5           1   FULL/BDR        00:00:32    10.39.1.129     GigabitEthernet0/0
R-CLINIC#
```

## 63. R-CORE is an area border router

```
show ip ospf
 Routing Process "ospf 1" with ID 2.2.2.2
 Supports only single TOS(TOS0) routes
 Supports opaque LSA
 It is an area border router
 SPF schedule delay 5 secs, Hold time between two SPFs 10 secs
 Minimum LSA interval 5 secs. Minimum LSA arrival 1 secs
 Number of external LSA 0. Checksum Sum 0x000000
 Number of opaque AS LSA 0. Checksum Sum 0x000000
 Number of DCbitless external and opaque AS LSA 0
 Number of DoNotAge external and opaque AS LSA 0
 Number of areas in this router is 2. 2 normal 0 stub 0 nssa
 External flood list length 0
    Area BACKBONE(0)
        Number of interfaces in this area is 2
        Area has no authentication
        SPF algorithm executed 3 times
        Area ranges are
        Number of LSA 15. Checksum Sum 0x066e93
        Number of opaque link LSA 0. Checksum Sum 0x000000
        Number of DCbitless LSA 0
        Number of indication LSA 0
        Number of DoNotAge LSA 0
Flood list length 0
    Area 1
        Number of interfaces in this area is 1
        Area has no authentication
        SPF algorithm executed 4 times
        Area ranges are
        Number of LSA 33. Checksum Sum 0x119cb7
        Number of opaque link LSA 0. Checksum Sum 0x000000
        Number of DCbitless LSA 0
        Number of indication LSA 0
        Number of DoNotAge LSA 0
        Flood list length 0

R-CORE#
```

## 64. R-CORE-2 is an area border router

```
show ip ospf
 Routing Process "ospf 1" with ID 5.5.5.5
 Supports only single TOS(TOS0) routes
 Supports opaque LSA
 It is an area border router
 SPF schedule delay 5 secs, Hold time between two SPFs 10 secs
 Minimum LSA interval 5 secs. Minimum LSA arrival 1 secs
 Number of external LSA 0. Checksum Sum 0x000000
 Number of opaque AS LSA 0. Checksum Sum 0x000000
 Number of DCbitless external and opaque AS LSA 0
 Number of DoNotAge external and opaque AS LSA 0
 Number of areas in this router is 2. 2 normal 0 stub 0 nssa
 External flood list length 0
    Area BACKBONE(0)
        Number of interfaces in this area is 2
        Area has no authentication
        SPF algorithm executed 3 times
        Area ranges are
        Number of LSA 15. Checksum Sum 0x066e93
        Number of opaque link LSA 0. Checksum Sum 0x000000
        Number of DCbitless LSA 0
        Number of indication LSA 0
        Number of DoNotAge LSA 0
Flood list length 0
    Area 1
        Number of interfaces in this area is 1
        Area has no authentication
        SPF algorithm executed 5 times
        Area ranges are
        Number of LSA 33. Checksum Sum 0x119cb7
        Number of opaque link LSA 0. Checksum Sum 0x000000
        Number of DCbitless LSA 0
        Number of indication LSA 0
        Number of DoNotAge LSA 0
        Flood list length 0

R-CORE-2#
```

## 65. R-HQ has an established BGP session

```
show ip bgp summary
BGP router identifier 1.1.1.1, local AS number 65039
BGP table version is 12, main routing table version 6
11 network entries using 1452 bytes of memory
11 path entries using 572 bytes of memory
1/1 BGP path/bestpath attribute entries using 184 bytes of memory
2 BGP AS-PATH entries using 48 bytes of memory
0 BGP route-map cache entries using 0 bytes of memory
0 BGP filter-list cache entries using 0 bytes of memory
Bitfield cache entries: current 1 (at peak 1) using 32 bytes of memory
BGP using 2288 total bytes of memory
BGP activity 11/0 prefixes, 11/0 paths, scan interval 60 secs

Neighbor        V    AS MsgRcvd MsgSent   TblVer  InQ OutQ Up/Down  State/PfxRcd
203.0.113.1     4   100      11      10        12    0    0 00:08:22        4

R-HQ#
```

## 66. R-HQ BGP table

```
show ip bgp
BGP table version is 12, local router ID is 1.1.1.1
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal,
              r RIB-failure, S Stale
Origin codes: i - IGP, e - EGP, ? - incomplete

   Network          Next Hop            Metric LocPrf Weight Path
*> 10.39.0.0/25      0.0.0.0                  0     0 32768 i
*> 10.39.0.128/26    0.0.0.0                  0     0 32768 i
*> 10.39.0.192/27    0.0.0.0                  0     0 32768 i
*> 10.39.0.224/27    0.0.0.0                  0     0     0 65039 i
*> 10.39.1.0/27      0.0.0.0                  0     0 32768 i
*> 10.39.1.32/28     0.0.0.0                  0     0 32768 i
*> 10.39.1.48/28     0.0.0.0                  0     0 32768 i
*> 10.39.1.64/28     0.0.0.0                  0     0 32768 i
*> 10.39.1.80/28     0.0.0.0                  0     0 32768 i
*> 10.39.1.96/28     0.0.0.0                  0     0     0 65039 i
*> 198.51.100.0/24   203.0.113.1              0     0     0 100 i

R-HQ#
```

## 67. SW-HQ-1 has all HQ VLANs

```
show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Fa0/8, Fa0/9, Fa0/10, Fa0/11
                                                Fa0/12, Fa0/13, Fa0/14, Fa0/15
                                                Fa0/16, Fa0/17, Fa0/18, Fa0/19
                                                Fa0/20
10   LABORATORY                       active    Fa0/1, Fa0/2, Fa0/3
20   MEDICAL_RECORDS                  active    Fa0/4, Fa0/5, Fa0/6, Fa0/7
30   ADMINISTRATION                   active    
40   IT_MANAGEMENT                    active    
50   RADIOLOGY                        active    
70   PHARMACY                         active    
80   BLOOD_BANK                       active    
100  SERVERS                          active    Fa0/21, Fa0/22, Fa0/23
1002 fddi-default                     active    
1003 token-ring-default               active    
1004 fddinet-default                  active    
1005 trnet-default                    active    
SW-HQ-1#
```

## 68. SW-HQ-1 trunks are up

```
show interfaces trunk
Port        Mode         Encapsulation  Status        Native vlan
Fa0/24      on           802.1q         trunking      1
Gig0/1      on           802.1q         trunking      1
Gig0/2      on           802.1q         trunking      1

Port        Vlans allowed on trunk
Fa0/24      10,20,30,40,50,70,80,100
Gig0/1      10,20,30,40,50,70,80,100
Gig0/2      10,20,30,40,50,70,80,100

Port        Vlans allowed and active in management domain
Fa0/24      10,20,30,40,50,70,80,100
Gig0/1      10,20,30,40,50,70,80,100
Gig0/2      10,20,30,40,50,70,80,100

Port        Vlans in spanning tree forwarding state and not pruned
Fa0/24      10,20,30,40,50,70,80,100
Gig0/1      10,20,30,40,50,70,80,100
Gig0/2      10,20,30,40,50,70,80,100

SW-HQ-1#
```

## 69. SW-HQ-2 has all HQ VLANs

```
show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Fa0/10, Fa0/11, Fa0/12, Fa0/13
                                                Fa0/14, Fa0/15, Fa0/16, Fa0/17
                                                Fa0/18, Fa0/19, Fa0/20, Fa0/21
                                                Fa0/22, Fa0/23
10   LABORATORY                       active    
20   MEDICAL_RECORDS                  active    
30   ADMINISTRATION                   active    Fa0/1, Fa0/2, Fa0/3
40   IT_MANAGEMENT                    active    Fa0/4, Fa0/5, Fa0/6
50   RADIOLOGY                        active    
70   PHARMACY                         active    Fa0/7, Fa0/8, Fa0/9
80   BLOOD_BANK                       active    
100  SERVERS                          active    
1002 fddi-default                     active    
1003 token-ring-default               active    
1004 fddinet-default                  active    
1005 trnet-default                    active    
SW-HQ-2#
```

## 70. SW-HQ-2 trunks are up

```
show interfaces trunk
Port        Mode         Encapsulation  Status        Native vlan
Fa0/24      on           802.1q         trunking      1
Gig0/1      on           802.1q         trunking      1
Gig0/2      on           802.1q         trunking      1

Port        Vlans allowed on trunk
Fa0/24      10,20,30,40,50,70,80,100
Gig0/1      10,20,30,40,50,70,80,100
Gig0/2      10,20,30,40,50,70,80,100

Port        Vlans allowed and active in management domain
Fa0/24      10,20,30,40,50,70,80,100
Gig0/1      10,20,30,40,50,70,80,100
Gig0/2      10,20,30,40,50,70,80,100

Port        Vlans in spanning tree forwarding state and not pruned
Fa0/24      10,20,30,40,50,70,80,100
Gig0/1      10,20,30,40,50,70,80,100
Gig0/2      10,20,30,40,50,70,80,100

SW-HQ-2#
```

## 71. SW-HQ-3 has all HQ VLANs

```
show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Fa0/7, Fa0/8, Fa0/9, Fa0/10
                                                Fa0/11, Fa0/12, Fa0/13, Fa0/14
                                                Fa0/15, Fa0/16, Fa0/17, Fa0/18
                                                Fa0/19, Fa0/20, Fa0/21, Fa0/22
                                                Fa0/23, Fa0/24
10   LABORATORY                       active    
20   MEDICAL_RECORDS                  active    
30   ADMINISTRATION                   active    
40   IT_MANAGEMENT                    active    
50   RADIOLOGY                        active    Fa0/1, Fa0/2, Fa0/3
70   PHARMACY                         active    
80   BLOOD_BANK                       active    Fa0/4, Fa0/5, Fa0/6
100  SERVERS                          active    
1002 fddi-default                     active    
1003 token-ring-default               active    
1004 fddinet-default                  active    
1005 trnet-default                    active    
SW-HQ-3#
```

## 72. SW-HQ-3 trunks are up

```
show interfaces trunk
Port        Mode         Encapsulation  Status        Native vlan
Gig0/1      on           802.1q         trunking      1
Gig0/2      on           802.1q         trunking      1

Port        Vlans allowed on trunk
Gig0/1      10,20,30,40,50,70,80,100
Gig0/2      10,20,30,40,50,70,80,100

Port        Vlans allowed and active in management domain
Gig0/1      10,20,30,40,50,70,80,100
Gig0/2      10,20,30,40,50,70,80,100

Port        Vlans in spanning tree forwarding state and not pruned
Gig0/1      10,20,30,40,50,70,80,100
Gig0/2      none

SW-HQ-3#
```

## 73. SW-HQ-1 is the spanning-tree root

```
show spanning-tree vlan 10
VLAN0010
  Spanning tree enabled protocol ieee
  Root ID    Priority    4106
             Address     0040.0B85.3223
             This bridge is the root
             Hello Time  2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    4106  (priority 4096 sys-id-ext 10)
             Address     0040.0B85.3223
             Hello Time  2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  20

Interface        Role Sts Cost      Prio.Nbr Type
---------------- ---- --- --------- -------- --------------------------------
Fa0/3            Desg FWD 19        128.3    P2p
Fa0/1            Desg FWD 19        128.1    P2p
Fa0/2            Desg FWD 19        128.2    P2p
Gi0/1            Desg FWD 4         128.25   P2p
Fa0/24           Desg FWD 19        128.24   P2p
Gi0/2            Desg FWD 4         128.26   P2p

SW-HQ-1#
```

## 74. Spanning tree blocks one ring link

```
SW-HQ-1:
show spanning-tree vlan 10
VLAN0010
  Spanning tree enabled protocol ieee
  Root ID    Priority    4106
             Address     0040.0B85.3223
             This bridge is the root
             Hello Time  2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    4106  (priority 4096 sys-id-ext 10)
             Address     0040.0B85.3223
             Hello Time  2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  20

Interface        Role Sts Cost      Prio.Nbr Type
---------------- ---- --- --------- -------- --------------------------------
Fa0/3            Desg FWD 19        128.3    P2p
Fa0/1            Desg FWD 19        128.1    P2p
Fa0/2            Desg FWD 19        128.2    P2p
Gi0/1            Desg FWD 4         128.25   P2p
Fa0/24           Desg FWD 19        128.24   P2p
Gi0/2            Desg FWD 4         128.26   P2p

SW-HQ-1#

SW-HQ-2:
show spanning-tree vlan 10
VLAN0010
  Spanning tree enabled protocol ieee
  Root ID    Priority    4106
             Address     0040.0B85.3223
             Cost        4
             Port        26(GigabitEthernet0/2)
             Hello Time  2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    8202  (priority 8192 sys-id-ext 10)
             Address     00E0.B0D5.9225
             Hello Time  2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  20

Interface        Role Sts Cost      Prio.Nbr Type
---------------- ---- --- --------- -------- --------------------------------
Gi0/2            Root FWD 4         128.26   P2p
Gi0/1            Desg FWD 4         128.25   P2p
Fa0/24           Desg FWD 19        128.24   P2p

SW-HQ-2#

SW-HQ-3:
show spanning-tree vlan 10
VLAN0010
  Spanning tree enabled protocol ieee
  Root ID    Priority    4106
             Address     0040.0B85.3223
             Cost        19
             Port        25(GigabitEthernet0/1)
             Hello Time  2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32778  (priority 32768 sys-id-ext 10)
             Address     0060.5C37.276E
             Hello Time  2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  20

Interface        Role Sts Cost      Prio.Nbr Type
---------------- ---- --- --------- -------- --------------------------------
Gi0/2            Altn BLK 19        128.26   P2p
Gi0/1            Root FWD 19        128.25   P2p

SW-HQ-3#
```

## 75. R-HQ is the active HSRP gateway

```
show standby brief
                     P indicates configured to preempt.
                     |
Interface   Grp  Pri P State    Active          Standby         Virtual IP
Gig         10   110 P Active   local           10.39.0.221     10.39.0.193    
Gig         20   110 P Active   local           10.39.0.125     10.39.0.1      
Gig         30   110 P Active   local           10.39.1.29      10.39.1.1      
Gig         40   110 P Active   local           10.39.1.45      10.39.1.33     
Gig         50   110 P Active   local           10.39.1.77      10.39.1.65     
Gig         70   110 P Active   local           10.39.0.189     10.39.0.129    
Gig         80   110 P Active   local           10.39.1.93      10.39.1.81     
Gig         100  110 P Active   local           10.39.1.61      10.39.1.49     
R-HQ#
```

## 76. R-HQ-2 is the standby HSRP gateway

```
show standby brief
                     P indicates configured to preempt.
                     |
Interface   Grp  Pri P State    Active          Standby         Virtual IP
Gig         10   100 P Standby  10.39.0.222     local           10.39.0.193    
Gig         20   100 P Standby  10.39.0.126     local           10.39.0.1      
Gig         30   100 P Standby  10.39.1.30      local           10.39.1.1      
Gig         40   100 P Standby  10.39.1.46      local           10.39.1.33     
Gig         50   100 P Standby  10.39.1.78      local           10.39.1.65     
Gig         70   100 P Standby  10.39.0.190     local           10.39.0.129    
Gig         80   100 P Standby  10.39.1.94      local           10.39.1.81     
Gig         100  100 P Standby  10.39.1.62      local           10.39.1.49     
R-HQ-2#
```

## 77. Port security on SW-HQ-1

```
show port-security
Secure Port MaxSecureAddr CurrentAddr SecurityViolation Security Action
               (Count)       (Count)        (Count)
--------------------------------------------------------------------
        Fa0/1        1          1                 0         Shutdown
        Fa0/2        1          1                 0         Shutdown
        Fa0/3        1          1                 0         Shutdown
        Fa0/4        1          1                 0         Shutdown
        Fa0/5        1          1                 0         Shutdown
        Fa0/6        1          1                 0         Shutdown
----------------------------------------------------------------------
SW-HQ-1#
```

## 78. IT-PC1 logs in to R-HQ with SSH

```
ssh -l admin 10.39.1.46

Password: 

Authorized access only. Healthcare Information Exchange network.

R-HQ>
```

## 79. IT-PC1 logs in to R-HQ-2 with SSH

```
ssh -l admin 10.39.1.45

Password: 

Authorized access only. Healthcare Information Exchange network.

R-HQ-2>
```

## 80. IT-PC1 logs in to R-CORE with SSH

```
ssh -l admin 10.39.1.114

Password: 

Authorized access only. Healthcare Information Exchange network.

R-CORE>
```

## 81. IT-PC1 logs in to R-CORE-2 with SSH

```
ssh -l admin 10.39.1.118

Password: 

Authorized access only. Healthcare Information Exchange network.

R-CORE-2>
```

## 82. IT-PC1 logs in to R-BRANCH with SSH

```
ssh -l admin 10.39.1.126

Password: 

Authorized access only. Healthcare Information Exchange network.

R-BRANCH>
```

## 83. IT-PC1 logs in to R-CLINIC with SSH

```
ssh -l admin 10.39.1.130

Password: 

Authorized access only. Healthcare Information Exchange network.

R-CLINIC>
```

## 84. Telnet to R-HQ is refused

```
telnet 10.39.1.46
Trying 10.39.1.46 ...Open

[Connection to 10.39.1.46 closed by foreign host]
C:\>
```

## 85. LAB-PC1 is blocked from SSH to R-HQ

```
ssh -l admin 10.39.1.46

% Connection refused by remote host
C:\>
```

## 86. LAB-PC1 is blocked from SSH to R-CORE

```
ssh -l admin 10.39.1.114

% Connection refused by remote host
C:\>
```

## 87. LAB-PC1 is blocked from SSH to R-CLINIC

```
ssh -l admin 10.39.1.130

% Connection refused by remote host
C:\>
```

## 88. ADMIN-PC1 is blocked from SSH to R-HQ

```
ssh -l admin 10.39.1.46

% Connection refused by remote host
C:\>
```

## 89. ADMIN-PC1 is blocked from SSH to R-CORE

```
ssh -l admin 10.39.1.114

% Connection refused by remote host
C:\>
```

## 90. ADMIN-PC1 is blocked from SSH to R-CLINIC

```
ssh -l admin 10.39.1.130

% Connection refused by remote host
C:\>
```

## 91. RADIOLOGY-PC1 is blocked from SSH to R-HQ

```
ssh -l admin 10.39.1.46

% Connection refused by remote host
C:\>
```

## 92. RADIOLOGY-PC1 is blocked from SSH to R-CORE

```
ssh -l admin 10.39.1.114

% Connection refused by remote host
C:\>
```

## 93. RADIOLOGY-PC1 is blocked from SSH to R-CLINIC

```
ssh -l admin 10.39.1.130

% Connection refused by remote host
C:\>
```

## 94. BRANCH-PC1 is blocked from SSH to R-HQ

```
ssh -l admin 10.39.1.46

% Connection refused by remote host
C:\>
```

## 95. BRANCH-PC1 is blocked from SSH to R-CORE

```
ssh -l admin 10.39.1.114

% Connection refused by remote host
C:\>
```

## 96. BRANCH-PC1 is blocked from SSH to R-CLINIC

```
ssh -l admin 10.39.1.130

% Connection refused by remote host
C:\>
```

## 97. CLINIC-PC1 is blocked from SSH to R-HQ

```
ssh -l admin 10.39.1.46

% Connection refused by remote host
C:\>
```

## 98. CLINIC-PC1 is blocked from SSH to R-CORE

```
ssh -l admin 10.39.1.114

% Connection refused by remote host
C:\>
```

## 99. CLINIC-PC1 is blocked from SSH to R-CLINIC

```
ssh -l admin 10.39.1.130

% Connection refused by remote host
C:\>
```

## 100. Access list on R-HQ

```
show access-lists
Standard IP access list 10
    10 permit 10.39.1.32 0.0.0.15 (3 match(es))
    20 deny any (25 match(es))

R-HQ#
```

## 101. R-CORE to R-BRANCH link fails during a ping: traffic recovers

```
ping -n 40 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time=11ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Request timed out.
Reply from 10.39.1.52: bytes=32 time=10ms TTL=123
Reply from 10.39.1.52: bytes=32 time=10ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time=10ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time=10ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time=11ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time=17ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time=1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time=13ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time=10ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123
Reply from 10.39.1.52: bytes=32 time<1ms TTL=123

Ping statistics for 10.39.1.52:
    Packets: Sent = 40, Received = 39, Lost = 1 (3% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 17ms, Average = 2ms

C:\>
```

## 102. R-BRANCH uses the floating default route

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 10.39.1.134 to network 0.0.0.0

     10.0.0.0/8 is variably subnetted, 17 subnets, 6 masks
O IA    10.39.0.0/25 [110/4] via 10.39.1.134, 00:00:37, GigabitEthernet0/2
O IA    10.39.0.128/26 [110/4] via 10.39.1.134, 00:00:37, GigabitEthernet0/2
O IA    10.39.0.192/27 [110/4] via 10.39.1.134, 00:00:37, GigabitEthernet0/2
C       10.39.0.224/27 is directly connected, GigabitEthernet0/1
L       10.39.0.225/32 is directly connected, GigabitEthernet0/1
O IA    10.39.1.0/27 [110/4] via 10.39.1.134, 00:00:37, GigabitEthernet0/2
O IA    10.39.1.32/28 [110/4] via 10.39.1.134, 00:00:37, GigabitEthernet0/2
O IA    10.39.1.48/28 [110/4] via 10.39.1.134, 00:00:37, GigabitEthernet0/2
O IA    10.39.1.64/28 [110/4] via 10.39.1.134, 00:00:37, GigabitEthernet0/2
O IA    10.39.1.80/28 [110/4] via 10.39.1.134, 00:00:37, GigabitEthernet0/2
O       10.39.1.96/28 [110/2] via 10.39.1.134, 00:09:22, GigabitEthernet0/2
O IA    10.39.1.112/30 [110/4] via 10.39.1.134, 00:00:37, GigabitEthernet0/2
O IA    10.39.1.116/30 [110/3] via 10.39.1.134, 00:09:22, GigabitEthernet0/2
O IA    10.39.1.120/30 [110/3] via 10.39.1.134, 00:00:37, GigabitEthernet0/2
O       10.39.1.128/30 [110/2] via 10.39.1.134, 00:09:22, GigabitEthernet0/2
C       10.39.1.132/30 is directly connected, GigabitEthernet0/2
L       10.39.1.133/32 is directly connected, GigabitEthernet0/2
S*   0.0.0.0/0 [200/0] via 10.39.1.134

R-BRANCH#
```

## 103. BRANCH-PC1 traces the path to APP-SERVER through the Clinic

```
tracert 10.39.1.52

Tracing route to 10.39.1.52 over a maximum of 30 hops: 

  1   0 ms      0 ms      0 ms      10.39.0.225
  2   0 ms      0 ms      0 ms      10.39.1.134
  3   0 ms      0 ms      0 ms      10.39.1.129
  4   0 ms      0 ms      0 ms      10.39.1.117
  5   10 ms     10 ms     0 ms      10.39.1.52

Trace complete.

C:\>
```

## 104. BRANCH-PC2 pings ISP-WEB through the Clinic

```
ping 198.51.100.10

Pinging 198.51.100.10 with 32 bytes of data:

Reply from 198.51.100.10: bytes=32 time<1ms TTL=122
Reply from 198.51.100.10: bytes=32 time<1ms TTL=122
Reply from 198.51.100.10: bytes=32 time<1ms TTL=122
Reply from 198.51.100.10: bytes=32 time=1ms TTL=122

Ping statistics for 198.51.100.10:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 1ms, Average = 0ms

C:\>
```

## 105. LAB-PC1 pings BRANCH-PC1 through the Clinic

```
ping 10.39.0.234

Pinging 10.39.0.234 with 32 bytes of data:

Reply from 10.39.0.234: bytes=32 time=11ms TTL=124
Reply from 10.39.0.234: bytes=32 time<1ms TTL=124
Reply from 10.39.0.234: bytes=32 time=22ms TTL=124
Reply from 10.39.0.234: bytes=32 time=11ms TTL=124

Ping statistics for 10.39.0.234:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 22ms, Average = 11ms

C:\>
```

## 106. R-BRANCH returns to the R-CORE link

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 10.39.1.125 to network 0.0.0.0

     10.0.0.0/8 is variably subnetted, 19 subnets, 6 masks
O IA    10.39.0.0/25 [110/4] via 10.39.1.134, 00:01:38, GigabitEthernet0/2
O IA    10.39.0.128/26 [110/4] via 10.39.1.134, 00:01:38, GigabitEthernet0/2
O IA    10.39.0.192/27 [110/4] via 10.39.1.134, 00:01:38, GigabitEthernet0/2
C       10.39.0.224/27 is directly connected, GigabitEthernet0/1
L       10.39.0.225/32 is directly connected, GigabitEthernet0/1
O IA    10.39.1.0/27 [110/4] via 10.39.1.134, 00:01:38, GigabitEthernet0/2
O IA    10.39.1.32/28 [110/4] via 10.39.1.134, 00:01:38, GigabitEthernet0/2
O IA    10.39.1.48/28 [110/4] via 10.39.1.134, 00:01:38, GigabitEthernet0/2
O IA    10.39.1.64/28 [110/4] via 10.39.1.134, 00:01:38, GigabitEthernet0/2
O IA    10.39.1.80/28 [110/4] via 10.39.1.134, 00:01:38, GigabitEthernet0/2
O       10.39.1.96/28 [110/2] via 10.39.1.134, 00:10:23, GigabitEthernet0/2
O IA    10.39.1.112/30 [110/4] via 10.39.1.134, 00:01:38, GigabitEthernet0/2
O IA    10.39.1.116/30 [110/3] via 10.39.1.134, 00:10:23, GigabitEthernet0/2
O IA    10.39.1.120/30 [110/3] via 10.39.1.134, 00:01:38, GigabitEthernet0/2
C       10.39.1.124/30 is directly connected, GigabitEthernet0/0
L       10.39.1.126/32 is directly connected, GigabitEthernet0/0
O       10.39.1.128/30 [110/2] via 10.39.1.134, 00:10:23, GigabitEthernet0/2
C       10.39.1.132/30 is directly connected, GigabitEthernet0/2
L       10.39.1.133/32 is directly connected, GigabitEthernet0/2
S*   0.0.0.0/0 [1/0] via 10.39.1.125

R-BRANCH#
```

## 107. BRANCH-PC1 traces the path to APP-SERVER after the link returns

```
tracert 10.39.1.52

Tracing route to 10.39.1.52 over a maximum of 30 hops: 

  1   0 ms      0 ms      0 ms      10.39.0.225
  2   0 ms      16 ms     0 ms      10.39.1.125
  3   0 ms      0 ms      0 ms      10.39.1.113
  4   0 ms      0 ms      0 ms      10.39.1.52

Trace complete.

C:\>
```

## 108. R-HQ trunk fails during a ping: HSRP keeps the gateway

```
ping -n 40 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Request timed out.
Request timed out.
Reply from 10.39.1.52: bytes=32 time=11ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.1.52:
    Packets: Sent = 40, Received = 38, Lost = 2 (5% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 11ms, Average = 3ms

C:\>
```

## 109. R-HQ-2 becomes the active gateway

```
show standby brief
                     P indicates configured to preempt.
                     |
Interface   Grp  Pri P State    Active          Standby         Virtual IP
Gig         10   100 P Active   local           unknown         10.39.0.193    
Gig         20   100 P Active   local           unknown         10.39.0.1      
Gig         30   100 P Active   local           unknown         10.39.1.1      
Gig         40   100 P Active   local           unknown         10.39.1.33     
Gig         50   100 P Active   local           unknown         10.39.1.65     
Gig         70   100 P Active   local           unknown         10.39.0.129    
Gig         80   100 P Active   local           unknown         10.39.1.81     
Gig         100  100 P Active   local           unknown         10.39.1.49     
R-HQ-2#
```

## 110. LAB-PC2 pings RECORDS-PC1 through R-HQ-2

```
ping 10.39.0.11

Pinging 10.39.0.11 with 32 bytes of data:

Reply from 10.39.0.11: bytes=32 time<1ms TTL=127
Reply from 10.39.0.11: bytes=32 time<1ms TTL=127
Reply from 10.39.0.11: bytes=32 time<1ms TTL=127
Reply from 10.39.0.11: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.0.11:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\>
```

## 111. ADMIN-PC1 pings CLINIC-PC1 through R-HQ-2

```
ping 10.39.1.107

Pinging 10.39.1.107 with 32 bytes of data:

Reply from 10.39.1.107: bytes=32 time<1ms TTL=125
Reply from 10.39.1.107: bytes=32 time<1ms TTL=125
Reply from 10.39.1.107: bytes=32 time<1ms TTL=125
Reply from 10.39.1.107: bytes=32 time<1ms TTL=125

Ping statistics for 10.39.1.107:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\>
```

## 112. LAB-PC1 traces the path to ISP-WEB through R-HQ-2

```
tracert 198.51.100.10

Tracing route to 198.51.100.10 over a maximum of 30 hops: 

  1   0 ms      0 ms      0 ms      10.39.0.221
  2   0 ms      0 ms      0 ms      10.39.1.118
  3   0 ms      0 ms      0 ms      10.39.1.121
  4   0 ms      0 ms      0 ms      10.39.1.113
  5   0 ms      0 ms      0 ms      203.0.113.1
  6   0 ms      0 ms      0 ms      198.51.100.10

Trace complete.

C:\>
```

## 113. R-HQ takes the gateway back (preempt)

```
show standby brief
                     P indicates configured to preempt.
                     |
Interface   Grp  Pri P State    Active          Standby         Virtual IP
Gig         10   110 P Active   local           10.39.0.221     10.39.0.193    
Gig         20   110 P Active   local           10.39.0.125     10.39.0.1      
Gig         30   110 P Active   local           10.39.1.29      10.39.1.1      
Gig         40   110 P Active   local           10.39.1.45      10.39.1.33     
Gig         50   110 P Active   local           10.39.1.77      10.39.1.65     
Gig         70   110 P Active   local           10.39.0.189     10.39.0.129    
Gig         80   110 P Active   local           10.39.1.93      10.39.1.81     
Gig         100  110 P Active   local           10.39.1.61      10.39.1.49     
R-HQ#
```

## 114. SW-HQ-1 to SW-HQ-2 trunk fails during a ping: STP reroutes

```
ping -n 80 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Request timed out.
Request timed out.
Reply from 10.39.1.52: bytes=32 time=1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11ms TTL=127
Reply from 10.39.1.52: bytes=32 time=258ms TTL=127
Reply from 10.39.1.52: bytes=32 time=258ms TTL=127
Reply from 10.39.1.52: bytes=32 time=258ms TTL=127
Reply from 10.39.1.52: bytes=32 time=267ms TTL=127
Reply from 10.39.1.52: bytes=32 time=328ms TTL=127
Reply from 10.39.1.52: bytes=32 time=328ms TTL=127
Reply from 10.39.1.52: bytes=32 time=343ms TTL=127
Reply from 10.39.1.52: bytes=32 time=328ms TTL=127
Reply from 10.39.1.52: bytes=32 time=328ms TTL=127
Reply from 10.39.1.52: bytes=32 time=446ms TTL=127
Reply from 10.39.1.52: bytes=32 time=446ms TTL=127
Reply from 10.39.1.52: bytes=32 time=543ms TTL=127
Reply from 10.39.1.52: bytes=32 time=510ms TTL=127
Reply from 10.39.1.52: bytes=32 time=510ms TTL=127
Reply from 10.39.1.52: bytes=32 time=510ms TTL=127
Reply from 10.39.1.52: bytes=32 time=578ms TTL=127
Reply from 10.39.1.52: bytes=32 time=579ms TTL=127
Reply from 10.39.1.52: bytes=32 time=642ms TTL=127
Reply from 10.39.1.52: bytes=32 time=642ms TTL=127
Reply from 10.39.1.52: bytes=32 time=665ms TTL=127
Reply from 10.39.1.52: bytes=32 time=686ms TTL=127
Reply from 10.39.1.52: bytes=32 time=719ms TTL=127
Reply from 10.39.1.52: bytes=32 time=686ms TTL=127
Reply from 10.39.1.52: bytes=32 time=686ms TTL=127
Reply from 10.39.1.52: bytes=32 time=766ms TTL=127
Reply from 10.39.1.52: bytes=32 time=811ms TTL=127
Reply from 10.39.1.52: bytes=32 time=811ms TTL=127
Reply from 10.39.1.52: bytes=32 time=892ms TTL=127
Reply from 10.39.1.52: bytes=32 time=867ms TTL=127
Reply from 10.39.1.52: bytes=32 time=867ms TTL=127
Reply from 10.39.1.52: bytes=32 time=867ms TTL=127
Reply from 10.39.1.52: bytes=32 time=974ms TTL=127
Reply from 10.39.1.52: bytes=32 time=913ms TTL=127
Reply from 10.39.1.52: bytes=32 time=913ms TTL=127
Reply from 10.39.1.52: bytes=32 time=913ms TTL=127
Reply from 10.39.1.52: bytes=32 time=913ms TTL=127
Reply from 10.39.1.52: bytes=32 time=913ms TTL=127
Reply from 10.39.1.52: bytes=32 time=913ms TTL=127
Reply from 10.39.1.52: bytes=32 time=913ms TTL=127
Reply from 10.39.1.52: bytes=32 time=913ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1078ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1078ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1078ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1078ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1078ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1088ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1112ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1112ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1112ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1112ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1112ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1218ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1112ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1112ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1112ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1112ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1315ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1315ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1315ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1373ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1373ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1453ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1453ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1453ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1453ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1523ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1523ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1523ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1523ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1523ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1523ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1563ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1578ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1682ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1682ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1682ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1682ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1795ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1795ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1795ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1795ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1921ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1901ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1931ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1931ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1931ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1931ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1931ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1972ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2015ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2015ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2037ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2037ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2037ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2095ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2127ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2127ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2127ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2127ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2127ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2127ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2127ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2127ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2127ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2127ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2194ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2127ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2127ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2253ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2253ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2253ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2388ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2319ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2319ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2319ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2319ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2319ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2350ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2516ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2587ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2587ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2587ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2618ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2587ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2587ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2587ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2587ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2629ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2672ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2629ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2629ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2629ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2651ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2651ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2731ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2782ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2782ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2793ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2856ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2872ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2872ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2912ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2912ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2933ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3151ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3151ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3151ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3455ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3452ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3455ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3452ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3509ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3509ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3642ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3642ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3642ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3642ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3642ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3776ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3837ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3837ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3837ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3837ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3837ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3885ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3837ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3990ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3990ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3990ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3990ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4051ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4034ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4107ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4107ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4107ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4107ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4128ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4255ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4255ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4322ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4322ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4322ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4322ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4354ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4399ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4399ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4555ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4708ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4780ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4780ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4824ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4780ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4780ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5065ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5065ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5132ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5132ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5266ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5266ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5266ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5382ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5383ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5719ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5732ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5690ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5690ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5690ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5690ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5719ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5820ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5820ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5820ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5917ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5916ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5916ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6016ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6040ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6080ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6081ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6081ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6244ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6244ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6337ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6337ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6337ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6437ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6542ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6636ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6618ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6618ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6623ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6810ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6861ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6861ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6861ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6871ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6926ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6926ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7066ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7066ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7066ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7290ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7290ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7375ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7375ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7375ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7375ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7459ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7459ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7459ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7459ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7572ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7537ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7537ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7626ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7706ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7766ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7947ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7947ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7947ms TTL=127
Reply from 10.39.1.52: bytes=32 time=8192ms TTL=127
Reply from 10.39.1.52: bytes=32 time=8192ms TTL=127
Reply from 10.39.1.52: bytes=32 time=8290ms TTL=127
Reply from 10.39.1.52: bytes=32 time=8571ms TTL=127
Reply from 10.39.1.52: bytes=32 time=8776ms TTL=127
Reply from 10.39.1.52: bytes=32 time=8776ms TTL=127
Reply from 10.39.1.52: bytes=32 time=8776ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9003ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9015ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9015ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9299ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9580ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9559ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9559ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9559ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9559ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9559ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9570ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9654ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9738ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9967ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9967ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10019ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10251ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10299ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10299ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10299ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10299ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10517ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10561ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10729ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10685ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10837ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10837ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10837ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10915ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11054ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11064ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11390ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11344ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11460ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11459ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11459ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11459ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11675ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11572ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11572ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11867ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11819ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11890ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11890ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12212ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12288ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12287ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12637ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12737ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12737ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12794ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12794ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12885ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12885ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12985ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13009ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13009ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13121ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13121ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13187ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13171ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13343ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13343ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13467ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13598ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13610ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13805ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13734ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13735ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13970ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13970ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13970ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13970ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14119ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14173ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14243ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14295ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14522ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14522ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14672ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14770ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14912ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14912ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15016ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15192ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15133ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15267ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15226ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15226ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15330ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15417ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15522ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15628ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15628ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15628ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15821ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15821ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15999ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15999ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16310ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16310ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16310ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16310ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16447ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16447ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16511ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16602ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16803ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16803ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16943ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16943ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16997ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17050ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17119ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17161ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17211ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17304ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17304ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17304ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17380ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17380ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17544ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17597ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17718ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17718ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17828ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18039ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18229ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18358ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18358ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18358ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18358ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18492ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18572ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18566ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18684ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18684ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18684ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18684ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18769ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18835ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18835ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18876ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18876ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19030ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19229ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19249ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19249ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19307ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19339ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19451ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19538ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19640ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19640ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19640ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19719ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19848ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19848ms TTL=127
Reply from 10.39.1.52: bytes=32 time=20012ms TTL=127
Reply from 10.39.1.52: bytes=32 time=20012ms TTL=127
Reply from 10.39.1.52: bytes=32 time=20086ms TTL=127
Reply from 10.39.1.52: bytes=32 time=20168ms TTL=127
Reply from 10.39.1.52: bytes=32 time=20347ms TTL=127
Reply from 10.39.1.52: bytes=32 time=20451ms TTL=127
Reply from 10.39.1.52: bytes=32 time=20794ms TTL=127
Reply from 10.39.1.52: bytes=32 time=20794ms TTL=127
Reply from 10.39.1.52: bytes=32 time=20831ms TTL=127
Reply from 10.39.1.52: bytes=32 time=20918ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21019ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21158ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21158ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21291ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21416ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21416ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21422ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21422ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21541ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21557ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21597ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21597ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21713ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21713ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21767ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21777ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21903ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21959ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21959ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22094ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22094ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22094ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22094ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22094ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22189ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22400ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22617ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22732ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22732ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22821ms TTL=127
Reply from 10.39.1.52: bytes=32 time=23110ms TTL=127
Reply from 10.39.1.52: bytes=32 time=23110ms TTL=127
Reply from 10.39.1.52: bytes=32 time=23110ms TTL=127
Reply from 10.39.1.52: bytes=32 time=23371ms TTL=127
Reply from 10.39.1.52: bytes=32 time=23579ms TTL=127
Reply from 10.39.1.52: bytes=32 time=23765ms TTL=127
Reply from 10.39.1.52: bytes=32 time=23960ms TTL=127
Reply from 10.39.1.52: bytes=32 time=24590ms TTL=127
Reply from 10.39.1.52: bytes=32 time=24590ms TTL=127
Reply from 10.39.1.52: bytes=32 time=25085ms TTL=127
Reply from 10.39.1.52: bytes=32 time=25151ms TTL=127
Reply from 10.39.1.52: bytes=32 time=25151ms TTL=127
Reply from 10.39.1.52: bytes=32 time=25252ms TTL=127
Reply from 10.39.1.52: bytes=32 time=25252ms TTL=127
Reply from 10.39.1.52: bytes=32 time=25489ms TTL=127
Reply from 10.39.1.52: bytes=32 time=25631ms TTL=127
Reply from 10.39.1.52: bytes=32 time=25631ms TTL=127
Reply from 10.39.1.52: bytes=32 time=25795ms TTL=127
Reply from 10.39.1.52: bytes=32 time=26175ms TTL=127
Reply from 10.39.1.52: bytes=32 time=26469ms TTL=127
Reply from 10.39.1.52: bytes=32 time=26605ms TTL=127
Reply from 10.39.1.52: bytes=32 time=26704ms TTL=127
Reply from 10.39.1.52: bytes=32 time=26763ms TTL=127
Reply from 10.39.1.52: bytes=32 time=26944ms TTL=127
Reply from 10.39.1.52: bytes=32 time=27261ms TTL=127
Reply from 10.39.1.52: bytes=32 time=27261ms TTL=127
Reply from 10.39.1.52: bytes=32 time=27403ms TTL=127
Reply from 10.39.1.52: bytes=32 time=27403ms TTL=127
Reply from 10.39.1.52: bytes=32 time=28110ms TTL=127
Reply from 10.39.1.52: bytes=32 time=28270ms TTL=127
Reply from 10.39.1.52: bytes=32 time=28611ms TTL=127
Reply from 10.39.1.52: bytes=32 time=28610ms TTL=127
Reply from 10.39.1.52: bytes=32 time=28610ms TTL=127
Reply from 10.39.1.52: bytes=32 time=28840ms TTL=127
Reply from 10.39.1.52: bytes=32 time=28840ms TTL=127
Reply from 10.39.1.52: bytes=32 time=29266ms TTL=127
Reply from 10.39.1.52: bytes=32 time=29266ms TTL=127
Reply from 10.39.1.52: bytes=32 time=29378ms TTL=127
Reply from 10.39.1.52: bytes=32 time=29676ms TTL=127
Reply from 10.39.1.52: bytes=32 time=29928ms TTL=127
Reply from 10.39.1.52: bytes=32 time=30199ms TTL=127
Reply from 10.39.1.52: bytes=32 time=30485ms TTL=127
Reply from 10.39.1.52: bytes=32 time=30725ms TTL=127
Reply from 10.39.1.52: bytes=32 time=31054ms TTL=127
Reply from 10.39.1.52: bytes=32 time=31155ms TTL=127
Reply from 10.39.1.52: bytes=32 time=31212ms TTL=127
Reply from 10.39.1.52: bytes=32 time=31879ms TTL=127
Reply from 10.39.1.52: bytes=32 time=32129ms TTL=127
Reply from 10.39.1.52: bytes=32 time=32619ms TTL=127
Reply from 10.39.1.52: bytes=32 time=32804ms TTL=127
Reply from 10.39.1.52: bytes=32 time=32981ms TTL=127
Reply from 10.39.1.52: bytes=32 time=33247ms TTL=127
Reply from 10.39.1.52: bytes=32 time=33508ms TTL=127
Reply from 10.39.1.52: bytes=32 time=33508ms TTL=127
Reply from 10.39.1.52: bytes=32 time=33529ms TTL=127
Reply from 10.39.1.52: bytes=32 time=33530ms TTL=127
Reply from 10.39.1.52: bytes=32 time=33707ms TTL=127
Reply from 10.39.1.52: bytes=32 time=33862ms TTL=127
Reply from 10.39.1.52: bytes=32 time=34203ms TTL=127
Reply from 10.39.1.52: bytes=32 time=34368ms TTL=127
Reply from 10.39.1.52: bytes=32 time=34934ms TTL=127
Reply from 10.39.1.52: bytes=32 time=34934ms TTL=127
Reply from 10.39.1.52: bytes=32 time=35677ms TTL=127
Reply from 10.39.1.52: bytes=32 time=35985ms TTL=127
Reply from 10.39.1.52: bytes=32 time=35985ms TTL=127
Reply from 10.39.1.52: bytes=32 time=36759ms TTL=127
Reply from 10.39.1.52: bytes=32 time=36759ms TTL=127
Reply from 10.39.1.52: bytes=32 time=36900ms TTL=127
Reply from 10.39.1.52: bytes=32 time=36940ms TTL=127
Reply from 10.39.1.52: bytes=32 time=36940ms TTL=127
Reply from 10.39.1.52: bytes=32 time=37119ms TTL=127
Reply from 10.39.1.52: bytes=32 time=37370ms TTL=127
Reply from 10.39.1.52: bytes=32 time=37370ms TTL=127
Reply from 10.39.1.52: bytes=32 time=37584ms TTL=127
Reply from 10.39.1.52: bytes=32 time=37635ms TTL=127
Reply from 10.39.1.52: bytes=32 time=37635ms TTL=127
Reply from 10.39.1.52: bytes=32 time=37645ms TTL=127
Reply from 10.39.1.52: bytes=32 time=37753ms TTL=127
Reply from 10.39.1.52: bytes=32 time=37753ms TTL=127
Reply from 10.39.1.52: bytes=32 time=37862ms TTL=127
Reply from 10.39.1.52: bytes=32 time=37972ms TTL=127
Reply from 10.39.1.52: bytes=32 time=37972ms TTL=127
Reply from 10.39.1.52: bytes=32 time=38124ms TTL=127
Reply from 10.39.1.52: bytes=32 time=38160ms TTL=127
Reply from 10.39.1.52: bytes=32 time=38160ms TTL=127
Reply from 10.39.1.52: bytes=32 time=38232ms TTL=127
Reply from 10.39.1.52: bytes=32 time=38306ms TTL=127
Reply from 10.39.1.52: bytes=32 time=38608ms TTL=127
Reply from 10.39.1.52: bytes=32 time=38756ms TTL=127
Reply from 10.39.1.52: bytes=32 time=38754ms TTL=127
Reply from 10.39.1.52: bytes=32 time=38754ms TTL=127
Reply from 10.39.1.52: bytes=32 time=38796ms TTL=127
Reply from 10.39.1.52: bytes=32 time=38806ms TTL=127
Reply from 10.39.1.52: bytes=32 time=39007ms TTL=127
Reply from 10.39.1.52: bytes=32 time=39007ms TTL=127
Reply from 10.39.1.52: bytes=32 time=39200ms TTL=127
Reply from 10.39.1.52: bytes=32 time=39200ms TTL=127
Reply from 10.39.1.52: bytes=32 time=39200ms TTL=127
Reply from 10.39.1.52: bytes=32 time=39253ms TTL=127
Reply from 10.39.1.52: bytes=32 time=39278ms TTL=127
Reply from 10.39.1.52: bytes=32 time=39278ms TTL=127
Reply from 10.39.1.52: bytes=32 time=39362ms TTL=127
Reply from 10.39.1.52: bytes=32 time=39918ms TTL=127
Reply from 10.39.1.52: bytes=32 time=39982ms TTL=127
Reply from 10.39.1.52: bytes=32 time=40126ms TTL=127
Reply from 10.39.1.52: bytes=32 time=40270ms TTL=127
Reply from 10.39.1.52: bytes=32 time=40456ms TTL=127
Reply from 10.39.1.52: bytes=32 time=40555ms TTL=127
Reply from 10.39.1.52: bytes=32 time=40777ms TTL=127
Reply from 10.39.1.52: bytes=32 time=40855ms TTL=127
Reply from 10.39.1.52: bytes=32 time=40855ms TTL=127
Reply from 10.39.1.52: bytes=32 time=41132ms TTL=127
Reply from 10.39.1.52: bytes=32 time=41509ms TTL=127
Reply from 10.39.1.52: bytes=32 time=41597ms TTL=127
Reply from 10.39.1.52: bytes=32 time=41552ms TTL=127
Reply from 10.39.1.52: bytes=32 time=41552ms TTL=127
Reply from 10.39.1.52: bytes=32 time=41552ms TTL=127
Reply from 10.39.1.52: bytes=32 time=41627ms TTL=127
Reply from 10.39.1.52: bytes=32 time=41627ms TTL=127
Reply from 10.39.1.52: bytes=32 time=41779ms TTL=127
Reply from 10.39.1.52: bytes=32 time=41779ms TTL=127
Reply from 10.39.1.52: bytes=32 time=41919ms TTL=127
Reply from 10.39.1.52: bytes=32 time=42105ms TTL=127
Reply from 10.39.1.52: bytes=32 time=42255ms TTL=127
Reply from 10.39.1.52: bytes=32 time=42375ms TTL=127
Reply from 10.39.1.52: bytes=32 time=42375ms TTL=127
Reply from 10.39.1.52: bytes=32 time=42542ms TTL=127
Reply from 10.39.1.52: bytes=32 time=42542ms TTL=127
Reply from 10.39.1.52: bytes=32 time=42542ms TTL=127
Reply from 10.39.1.52: bytes=32 time=42617ms TTL=127
Reply from 10.39.1.52: bytes=32 time=42764ms TTL=127
Reply from 10.39.1.52: bytes=32 time=42764ms TTL=127
Reply from 10.39.1.52: bytes=32 time=42918ms TTL=127
Reply from 10.39.1.52: bytes=32 time=42918ms TTL=127
Reply from 10.39.1.52: bytes=32 time=43326ms TTL=127
Reply from 10.39.1.52: bytes=32 time=43327ms TTL=127
Reply from 10.39.1.52: bytes=32 time=43362ms TTL=127
Reply from 10.39.1.52: bytes=32 time=43547ms TTL=127
Reply from 10.39.1.52: bytes=32 time=43547ms TTL=127
Reply from 10.39.1.52: bytes=32 time=43581ms TTL=127
Reply from 10.39.1.52: bytes=32 time=43581ms TTL=127
Reply from 10.39.1.52: bytes=32 time=43692ms TTL=127
Reply from 10.39.1.52: bytes=32 time=43983ms TTL=127
Reply from 10.39.1.52: bytes=32 time=44080ms TTL=127
Reply from 10.39.1.52: bytes=32 time=44129ms TTL=127
Reply from 10.39.1.52: bytes=32 time=44273ms TTL=127
Reply from 10.39.1.52: bytes=32 time=44273ms TTL=127
Reply from 10.39.1.52: bytes=32 time=44535ms TTL=127
Reply from 10.39.1.52: bytes=32 time=44535ms TTL=127
Reply from 10.39.1.52: bytes=32 time=44572ms TTL=127
Reply from 10.39.1.52: bytes=32 time=44670ms TTL=127
Reply from 10.39.1.52: bytes=32 time=44700ms TTL=127
Reply from 10.39.1.52: bytes=32 time=44771ms TTL=127
Reply from 10.39.1.52: bytes=32 time=44961ms TTL=127
Reply from 10.39.1.52: bytes=32 time=45159ms TTL=127
Reply from 10.39.1.52: bytes=32 time=45247ms TTL=127
Reply from 10.39.1.52: bytes=32 time=45340ms TTL=127
Reply from 10.39.1.52: bytes=32 time=45340ms TTL=127
Reply from 10.39.1.52: bytes=32 time=45460ms TTL=127
Reply from 10.39.1.52: bytes=32 time=46079ms TTL=127
Reply from 10.39.1.52: bytes=32 time=46079ms TTL=127
Reply from 10.39.1.52: bytes=32 time=46344ms TTL=127
Reply from 10.39.1.52: bytes=32 time=46476ms TTL=127
Reply from 10.39.1.52: bytes=32 time=46504ms TTL=127
Reply from 10.39.1.52: bytes=32 time=46728ms TTL=127
Reply from 10.39.1.52: bytes=32 time=46728ms TTL=127
Reply from 10.39.1.52: bytes=32 time=46728ms TTL=127
Reply from 10.39.1.52: bytes=32 time=46921ms TTL=127
Reply from 10.39.1.52: bytes=32 time=47255ms TTL=127
Reply from 10.39.1.52: bytes=32 time=47225ms TTL=127
Reply from 10.39.1.52: bytes=32 time=47337ms TTL=127
Reply from 10.39.1.52: bytes=32 time=47862ms TTL=127
Reply from 10.39.1.52: bytes=32 time=47946ms TTL=127
Reply from 10.39.1.52: bytes=32 time=48155ms TTL=127
Reply from 10.39.1.52: bytes=32 time=48268ms TTL=127
Reply from 10.39.1.52: bytes=32 time=48268ms TTL=127
Reply from 10.39.1.52: bytes=32 time=48396ms TTL=127
Reply from 10.39.1.52: bytes=32 time=48645ms TTL=127
Reply from 10.39.1.52: bytes=32 time=48645ms TTL=127
Reply from 10.39.1.52: bytes=32 time=48759ms TTL=127
Reply from 10.39.1.52: bytes=32 time=48850ms TTL=127
Reply from 10.39.1.52: bytes=32 time=49366ms TTL=127
Reply from 10.39.1.52: bytes=32 time=49515ms TTL=127
Reply from 10.39.1.52: bytes=32 time=49603ms TTL=127
Reply from 10.39.1.52: bytes=32 time=49603ms TTL=127
Reply from 10.39.1.52: bytes=32 time=49830ms TTL=127
Reply from 10.39.1.52: bytes=32 time=50038ms TTL=127
Reply from 10.39.1.52: bytes=32 time=50316ms TTL=127
Reply from 10.39.1.52: bytes=32 time=50316ms TTL=127
Reply from 10.39.1.52: bytes=32 time=50671ms TTL=127
Reply from 10.39.1.52: bytes=32 time=50762ms TTL=127
Reply from 10.39.1.52: bytes=32 time=50831ms TTL=127
Reply from 10.39.1.52: bytes=32 time=51119ms TTL=127
Reply from 10.39.1.52: bytes=32 time=51309ms TTL=127
Reply from 10.39.1.52: bytes=32 time=51373ms TTL=127
Reply from 10.39.1.52: bytes=32 time=90ms TTL=127
Reply from 10.39.1.52: bytes=32 time=167ms TTL=127
Reply from 10.39.1.52: bytes=32 time=618ms TTL=127
Reply from 10.39.1.52: bytes=32 time=768ms TTL=127
Reply from 10.39.1.52: bytes=32 time=994ms TTL=127
Reply from 10.39.1.52: bytes=32 time=994ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1179ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1686ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2098ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2098ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2098ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2259ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2433ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2523ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2706ms TTL=127
Reply from 10.39.1.52: bytes=32 time=2880ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3208ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3394ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3543ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3805ms TTL=127
Reply from 10.39.1.52: bytes=32 time=3887ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4307ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4387ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4427ms TTL=127
Reply from 10.39.1.52: bytes=32 time=4903ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5229ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5283ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5317ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5686ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5775ms TTL=127
Reply from 10.39.1.52: bytes=32 time=5973ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6152ms TTL=127
Reply from 10.39.1.52: bytes=32 time=6449ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7018ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7018ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7161ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7487ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7588ms TTL=127
Reply from 10.39.1.52: bytes=32 time=7922ms TTL=127
Reply from 10.39.1.52: bytes=32 time=8066ms TTL=127
Reply from 10.39.1.52: bytes=32 time=8279ms TTL=127
Reply from 10.39.1.52: bytes=32 time=8501ms TTL=127
Reply from 10.39.1.52: bytes=32 time=8659ms TTL=127
Reply from 10.39.1.52: bytes=32 time=8798ms TTL=127
Reply from 10.39.1.52: bytes=32 time=8976ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9334ms TTL=127
Reply from 10.39.1.52: bytes=32 time=9965ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10272ms TTL=127
Reply from 10.39.1.52: bytes=32 time=10503ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11037ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11131ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11738ms TTL=127
Reply from 10.39.1.52: bytes=32 time=11792ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12077ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12195ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12302ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12623ms TTL=127
Reply from 10.39.1.52: bytes=32 time=12709ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13245ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13358ms TTL=127
Reply from 10.39.1.52: bytes=32 time=13469ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14285ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14609ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14694ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14928ms TTL=127
Reply from 10.39.1.52: bytes=32 time=14928ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15065ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15094ms TTL=127
Reply from 10.39.1.52: bytes=32 time=15878ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16058ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16202ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16475ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16768ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16776ms TTL=127
Reply from 10.39.1.52: bytes=32 time=16982ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17088ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17399ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17691ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17828ms TTL=127
Reply from 10.39.1.52: bytes=32 time=17869ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18834ms TTL=127
Reply from 10.39.1.52: bytes=32 time=18950ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19245ms TTL=127
Reply from 10.39.1.52: bytes=32 time=19659ms TTL=127
Reply from 10.39.1.52: bytes=32 time=20088ms TTL=127
Reply from 10.39.1.52: bytes=32 time=20088ms TTL=127
Reply from 10.39.1.52: bytes=32 time=20397ms TTL=127
Reply from 10.39.1.52: bytes=32 time=20606ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21088ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21594ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21644ms TTL=127
Reply from 10.39.1.52: bytes=32 time=21936ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22241ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22394ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22528ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22687ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22772ms TTL=127
Reply from 10.39.1.52: bytes=32 time=22956ms TTL=127
Reply from 10.39.1.52: bytes=32 time=23109ms TTL=127
Reply from 10.39.1.52: bytes=32 time=23706ms TTL=127
Reply from 10.39.1.52: bytes=32 time=23914ms TTL=127
Reply from 10.39.1.52: bytes=32 time=24046ms TTL=127
Request timed out.
Request timed out.
Request timed out.
Request timed out.
Request timed out.
```

## 115. SW-HQ-3 forwards on both ring ports

```
show spanning-tree vlan 30
VLAN0030
  Spanning tree enabled protocol ieee
  Root ID    Priority    4126
             Address     0040.0B85.3223
             Cost        19
             Port        25(GigabitEthernet0/1)
             Hello Time  2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32798  (priority 32768 sys-id-ext 30)
             Address     0060.5C37.276E
             Hello Time  2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  20

Interface        Role Sts Cost      Prio.Nbr Type
---------------- ---- --- --------- -------- --------------------------------
Gi0/2            Altn BLK 19        128.26   P2p
Gi0/1            Root FWD 19        128.25   P2p

SW-HQ-3#
```

## 116. IT-PC1 pings LAB-PC1 through SW-HQ-3

```
ping 10.39.0.203

Pinging 10.39.0.203 with 32 bytes of data:

Request timed out.
Reply from 10.39.0.203: bytes=32 time=315ms TTL=127
Reply from 10.39.0.203: bytes=32 time=376ms TTL=127
Request timed out.

Ping statistics for 10.39.0.203:
    Packets: Sent = 4, Received = 2, Lost = 2 (50% loss),
Approximate round trip times in milli-seconds:
    Minimum = 315ms, Maximum = 376ms, Average = 345ms

C:\>
```

## 117. ADMIN-PC2 pings APP-SERVER after the trunk returns

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Request timed out.
Request timed out.
Request timed out.
```
