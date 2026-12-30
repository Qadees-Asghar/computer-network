# Packet Tracer test results: final

2026-12-20 23:57, X = 39, 72 of 72 passed. Output below is copied from the devices.

| # | Test | Command | Expected | Result |
|---|---|---|---|---|
| 1 | BRANCH-PC1 gets its address by DHCP | `ipconfig /all` | Address in 10.39.0.224/27 from 10.39.0.226 | Pass |
| 2 | BRANCH-PC2 gets its address by DHCP | `ipconfig /all` | Address in 10.39.0.224/27 from 10.39.0.226 | Pass |
| 3 | LAB-PC1 pings RECORDS-PC1 | `ping 10.39.0.11 (attempt 2)` | 4 of 4 replies | Pass |
| 4 | RECORDS-PC1 pings ADMIN-PC1 | `ping 10.39.1.11 (attempt 2)` | 4 of 4 replies | Pass |
| 5 | ADMIN-PC1 pings IT-PC1 | `ping 10.39.1.43 (attempt 2)` | 4 of 4 replies | Pass |
| 6 | IT-PC1 pings LAB-PC2 | `ping 10.39.0.204 (attempt 2)` | 4 of 4 replies | Pass |
| 7 | PHARMACY-PC1 pings RECORDS-PC1 | `ping 10.39.0.11` | 4 of 4 replies | Pass |
| 8 | LAB-PC1 pings BRANCH-PC1 | `ping 10.39.0.234 (attempt 2)` | 4 of 4 replies | Pass |
| 9 | BRANCH-PC1 pings RECORDS-PC2 | `ping 10.39.0.12 (attempt 3)` | 4 of 4 replies | Pass |
| 10 | LAB-PC1 pings APP-SERVER | `ping 10.39.1.52 (attempt 2)` | 4 of 4 replies | Pass |
| 11 | RECORDS-PC1 pings APP-SERVER | `ping 10.39.1.52` | 4 of 4 replies | Pass |
| 12 | ADMIN-PC1 pings APP-SERVER | `ping 10.39.1.52` | 4 of 4 replies | Pass |
| 13 | PHARMACY-PC1 pings APP-SERVER | `ping 10.39.1.52` | 4 of 4 replies | Pass |
| 14 | IT-PC1 pings APP-SERVER | `ping 10.39.1.52` | 4 of 4 replies | Pass |
| 15 | BRANCH-PC1 pings APP-SERVER | `ping 10.39.1.52` | 4 of 4 replies | Pass |
| 16 | ADMIN-PC2 pings ISP-WEB | `ping 198.51.100.10 (attempt 2)` | 4 of 4 replies | Pass |
| 17 | BRANCH-PC2 pings ISP-WEB | `ping 198.51.100.10 (attempt 2)` | 4 of 4 replies | Pass |
| 18 | LAB-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 19 | LAB-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 20 | RECORDS-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 21 | RECORDS-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 22 | ADMIN-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 23 | ADMIN-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 24 | PHARMACY-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 25 | PHARMACY-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 26 | IT-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 27 | IT-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 28 | BRANCH-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 29 | BRANCH-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 30 | BRANCH-PC1 traces the path to APP-SERVER | `tracert 10.39.1.52` | 10.39.0.225 > 10.39.1.69 > 10.39.1.65 > 10.39.1.52 | Pass |
| 31 | BRANCH-PC1 traces the path to ISP-WEB | `tracert 198.51.100.10` | 10.39.0.225 > 10.39.1.69 > 10.39.1.65 > 203.0.113.1 > 198.51.100.10 | Pass |
| 32 | R-HQ routing table | `show ip route` | O IA to the Branch, B to the ISP | Pass |
| 33 | R-CORE routing table | `show ip route` | O routes and S* default to R-HQ | Pass |
| 34 | R-BRANCH routing table | `show ip route` | O IA routes and S* default to R-CORE | Pass |
| 35 | R-ISP routing table | `show ip route` | B route for each of the 7 LANs | Pass |
| 36 | R-CORE has both OSPF neighbours | `show ip ospf neighbor` | 1.1.1.1 and 3.3.3.3 in FULL | Pass |
| 37 | R-CORE is the area border router | `show ip ospf` | area border router | Pass |
| 38 | R-HQ has an established BGP session | `show ip bgp summary` | ISP AS 100 with a prefix count | Pass |
| 39 | SW-HQ-1 has all HQ VLANs | `show vlan brief` | 6 named VLANs | Pass |
| 40 | SW-HQ-1 trunks are up | `show interfaces trunk` | Gig0/1, Gig0/2 trunking | Pass |
| 41 | SW-HQ-2 has all HQ VLANs | `show vlan brief` | 6 named VLANs | Pass |
| 42 | SW-HQ-2 trunks are up | `show interfaces trunk` | Gig0/2 trunking | Pass |
| 43 | Port security on SW-HQ-1 | `show port-security` | 4 ports, maximum 1, Shutdown, no violations | Pass |
| 44 | IT-PC1 logs in to R-HQ with SSH | `ssh -l admin 10.39.1.33` | R-HQ prompt | Pass |
| 45 | Telnet to R-HQ is refused | `telnet 10.39.1.33` | Connection closed | Pass |
| 46 | IT-PC1 logs in to R-CORE with SSH | `ssh -l admin 10.39.1.66` | R-CORE prompt | Pass |
| 47 | IT-PC1 logs in to R-BRANCH with SSH | `ssh -l admin 10.39.1.70` | R-BRANCH prompt | Pass |
| 48 | LAB-PC1 is blocked from SSH to R-HQ | `ssh -l admin 10.39.1.33` | Connection refused or closed, no password prompt | Pass |
| 49 | LAB-PC1 is blocked from SSH to R-CORE | `ssh -l admin 10.39.1.66` | Connection refused or closed, no password prompt | Pass |
| 50 | LAB-PC1 is blocked from SSH to R-BRANCH | `ssh -l admin 10.39.1.70` | Connection refused or closed, no password prompt | Pass |
| 51 | RECORDS-PC1 is blocked from SSH to R-HQ | `ssh -l admin 10.39.1.33` | Connection refused or closed, no password prompt | Pass |
| 52 | RECORDS-PC1 is blocked from SSH to R-CORE | `ssh -l admin 10.39.1.66` | Connection refused or closed, no password prompt | Pass |
| 53 | RECORDS-PC1 is blocked from SSH to R-BRANCH | `ssh -l admin 10.39.1.70` | Connection refused or closed, no password prompt | Pass |
| 54 | ADMIN-PC1 is blocked from SSH to R-HQ | `ssh -l admin 10.39.1.33` | Connection refused or closed, no password prompt | Pass |
| 55 | ADMIN-PC1 is blocked from SSH to R-CORE | `ssh -l admin 10.39.1.66` | Connection refused or closed, no password prompt | Pass |
| 56 | ADMIN-PC1 is blocked from SSH to R-BRANCH | `ssh -l admin 10.39.1.70` | Connection refused or closed, no password prompt | Pass |
| 57 | PHARMACY-PC1 is blocked from SSH to R-HQ | `ssh -l admin 10.39.1.33` | Connection refused or closed, no password prompt | Pass |
| 58 | PHARMACY-PC1 is blocked from SSH to R-CORE | `ssh -l admin 10.39.1.66` | Connection refused or closed, no password prompt | Pass |
| 59 | PHARMACY-PC1 is blocked from SSH to R-BRANCH | `ssh -l admin 10.39.1.70` | Connection refused or closed, no password prompt | Pass |
| 60 | BRANCH-PC1 is blocked from SSH to R-HQ | `ssh -l admin 10.39.1.33` | Connection refused or closed, no password prompt | Pass |
| 61 | BRANCH-PC1 is blocked from SSH to R-CORE | `ssh -l admin 10.39.1.66` | Connection refused or closed, no password prompt | Pass |
| 62 | BRANCH-PC1 is blocked from SSH to R-BRANCH | `ssh -l admin 10.39.1.70` | Connection refused or closed, no password prompt | Pass |
| 63 | Access list on R-HQ | `show access-lists` | Permit IT Management, deny any, with matches | Pass |
| 64 | Both R-CORE to R-BRANCH links have an OSPF neighbour | `show ip ospf neighbor` | 3.3.3.3 FULL on Gi0/1 and Gi0/2 | Pass |
| 65 | Main link shut down during a ping: traffic recovers | `ping -n 40 10.39.1.52 while R-CORE Gi0/1 is shut down` | Replies return; last 5 all answered | Pass |
| 66 | R-BRANCH uses the backup default route | `show ip route (main link down)` | S* [200/0] via 10.39.1.73 | Pass |
| 67 | R-HQ still has the Branch route | `show ip route (main link down)` | O IA to the Branch | Pass |
| 68 | BRANCH-PC1 traces the path to APP-SERVER over the backup link | `tracert 10.39.1.52` | 10.39.0.225 > 10.39.1.73 > 10.39.1.65 > 10.39.1.52 | Pass |
| 69 | BRANCH-PC2 pings ISP-WEB over the backup link | `ping 198.51.100.10` | 4 of 4 replies | Pass |
| 70 | LAB-PC1 pings BRANCH-PC1 over the backup link | `ping 10.39.0.234` | 4 of 4 replies | Pass |
| 71 | R-BRANCH returns to the main link | `show ip route (main link restored)` | S* [1/0] via 10.39.1.69 | Pass |
| 72 | BRANCH-PC1 traces the path to APP-SERVER after the main link returns | `tracert 10.39.1.52` | 10.39.0.225 > 10.39.1.69 > 10.39.1.65 > 10.39.1.52 | Pass |

## 1. BRANCH-PC1 gets its address by DHCP

```
ipconfig /all

FastEthernet0 Connection:(default port)

   Connection-specific DNS Suffix..: 
   Physical Address................: 0000.0CCA.87E4
   Link-local IPv6 Address.........: FE80::200:CFF:FECA:87E4
   IPv6 Address....................: ::
   IPv4 Address....................: 10.39.0.234
   Subnet Mask.....................: 255.255.255.224
   Default Gateway.................: ::
                                     10.39.0.225
   DHCP Servers....................: 10.39.0.226
   DHCPv6 IAID.....................: 
   DHCPv6 Client DUID..............: 00-01-00-01-D4-93-DE-9B-00-00-0C-CA-87-E4
   DNS Servers.....................: ::
                                     10.39.1.50

Bluetooth Connection:

   Connection-specific DNS Suffix..: 
   Physical Address................: 0030.F23E.521C
   Link-local IPv6 Address.........: ::
 --More--
```

## 2. BRANCH-PC2 gets its address by DHCP

```
ipconfig /all

FastEthernet0 Connection:(default port)

   Connection-specific DNS Suffix..: 
   Physical Address................: 0001.435C.3C23
   Link-local IPv6 Address.........: FE80::201:43FF:FE5C:3C23
   IPv6 Address....................: ::
   IPv4 Address....................: 10.39.0.235
   Subnet Mask.....................: 255.255.255.224
   Default Gateway.................: ::
                                     10.39.0.225
   DHCP Servers....................: 10.39.0.226
   DHCPv6 IAID.....................: 
   DHCPv6 Client DUID..............: 00-01-00-01-2B-0C-18-4D-00-01-43-5C-3C-23
   DNS Servers.....................: ::
                                     10.39.1.50

Bluetooth Connection:

   Connection-specific DNS Suffix..: 
   Physical Address................: 0030.A31E.A82D
   Link-local IPv6 Address.........: ::
 --More--
```

## 3. LAB-PC1 pings RECORDS-PC1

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

## 4. RECORDS-PC1 pings ADMIN-PC1

```
ping 10.39.1.11

Pinging 10.39.1.11 with 32 bytes of data:

Reply from 10.39.1.11: bytes=32 time<1ms TTL=127
Reply from 10.39.1.11: bytes=32 time<1ms TTL=127
Reply from 10.39.1.11: bytes=32 time<1ms TTL=127
Reply from 10.39.1.11: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.1.11:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\>
```

## 5. ADMIN-PC1 pings IT-PC1

```
ping 10.39.1.43

Pinging 10.39.1.43 with 32 bytes of data:

Reply from 10.39.1.43: bytes=32 time<1ms TTL=127
Reply from 10.39.1.43: bytes=32 time<1ms TTL=127
Reply from 10.39.1.43: bytes=32 time<1ms TTL=127
Reply from 10.39.1.43: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.1.43:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\>
```

## 6. IT-PC1 pings LAB-PC2

```
ping 10.39.0.204

Pinging 10.39.0.204 with 32 bytes of data:

Reply from 10.39.0.204: bytes=32 time<1ms TTL=127
Reply from 10.39.0.204: bytes=32 time<1ms TTL=127
Reply from 10.39.0.204: bytes=32 time<1ms TTL=127
Reply from 10.39.0.204: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.0.204:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\>
```

## 7. PHARMACY-PC1 pings RECORDS-PC1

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

## 8. LAB-PC1 pings BRANCH-PC1

```
ping 10.39.0.234

Pinging 10.39.0.234 with 32 bytes of data:

Reply from 10.39.0.234: bytes=32 time=10ms TTL=125
Reply from 10.39.0.234: bytes=32 time<1ms TTL=125
Reply from 10.39.0.234: bytes=32 time<1ms TTL=125
Reply from 10.39.0.234: bytes=32 time<1ms TTL=125

Ping statistics for 10.39.0.234:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 10ms, Average = 2ms

C:\>
```

## 9. BRANCH-PC1 pings RECORDS-PC2

```
ping 10.39.0.12

Pinging 10.39.0.12 with 32 bytes of data:

Reply from 10.39.0.12: bytes=32 time=12ms TTL=125
Reply from 10.39.0.12: bytes=32 time<1ms TTL=125
Reply from 10.39.0.12: bytes=32 time=11ms TTL=125
Reply from 10.39.0.12: bytes=32 time<1ms TTL=125

Ping statistics for 10.39.0.12:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 12ms, Average = 5ms

C:\>
```

## 10. LAB-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\>
```

## 11. RECORDS-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\>
```

## 12. ADMIN-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time=1ms TTL=127

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 1ms, Average = 0ms

C:\>
```

## 13. PHARMACY-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\>
```

## 14. IT-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127
Reply from 10.39.1.52: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\>
```

## 15. BRANCH-PC1 pings APP-SERVER

```
ping 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time=12ms TTL=125
Reply from 10.39.1.52: bytes=32 time=3ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125

Ping statistics for 10.39.1.52:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 12ms, Average = 3ms

C:\>
```

## 16. ADMIN-PC2 pings ISP-WEB

```
ping 198.51.100.10

Pinging 198.51.100.10 with 32 bytes of data:

Reply from 198.51.100.10: bytes=32 time<1ms TTL=126
Reply from 198.51.100.10: bytes=32 time<1ms TTL=126
Reply from 198.51.100.10: bytes=32 time<1ms TTL=126
Reply from 198.51.100.10: bytes=32 time<1ms TTL=126

Ping statistics for 198.51.100.10:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\>
```

## 17. BRANCH-PC2 pings ISP-WEB

```
ping 198.51.100.10

Pinging 198.51.100.10 with 32 bytes of data:

Reply from 198.51.100.10: bytes=32 time=12ms TTL=124
Reply from 198.51.100.10: bytes=32 time=25ms TTL=124
Reply from 198.51.100.10: bytes=32 time=13ms TTL=124
Reply from 198.51.100.10: bytes=32 time<1ms TTL=124

Ping statistics for 198.51.100.10:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 25ms, Average = 12ms

C:\>
```

## 18. LAB-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital and the regional healthcare branch.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, Pharmacy, IT Management</p></center></body></html>
```

## 19. LAB-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 20. RECORDS-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital and the regional healthcare branch.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, Pharmacy, IT Management</p></center></body></html>
```

## 21. RECORDS-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 22. ADMIN-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital and the regional healthcare branch.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, Pharmacy, IT Management</p></center></body></html>
```

## 23. ADMIN-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 24. PHARMACY-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital and the regional healthcare branch.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, Pharmacy, IT Management</p></center></body></html>
```

## 25. PHARMACY-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 26. IT-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital and the regional healthcare branch.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, Pharmacy, IT Management</p></center></body></html>
```

## 27. IT-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 28. BRANCH-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital and the regional healthcare branch.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, Pharmacy, IT Management</p></center></body></html>
```

## 29. BRANCH-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 30. BRANCH-PC1 traces the path to APP-SERVER

```
tracert 10.39.1.52

Tracing route to 10.39.1.52 over a maximum of 30 hops: 

  1   0 ms      1 ms      0 ms      10.39.0.225
  2   0 ms      0 ms      0 ms      10.39.1.69
  3   0 ms      11 ms     1 ms      10.39.1.65
  4   10 ms     0 ms      13 ms     10.39.1.52

Trace complete.

C:\>
```

## 31. BRANCH-PC1 traces the path to ISP-WEB

```
tracert 198.51.100.10

Tracing route to 198.51.100.10 over a maximum of 30 hops: 

  1   8 ms      0 ms      0 ms      10.39.0.225
  2   0 ms      0 ms      0 ms      10.39.1.69
  3   0 ms      10 ms     0 ms      10.39.1.65
  4   12 ms     0 ms      0 ms      203.0.113.1
  5   12 ms     0 ms      10 ms     198.51.100.10

Trace complete.

C:\>
```

## 32. R-HQ routing table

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

     10.0.0.0/8 is variably subnetted, 17 subnets, 6 masks
C       10.39.0.0/25 is directly connected, GigabitEthernet0/0.20
L       10.39.0.1/32 is directly connected, GigabitEthernet0/0.20
C       10.39.0.128/26 is directly connected, GigabitEthernet0/0.70
L       10.39.0.129/32 is directly connected, GigabitEthernet0/0.70
C       10.39.0.192/27 is directly connected, GigabitEthernet0/0.10
L       10.39.0.193/32 is directly connected, GigabitEthernet0/0.10
O IA    10.39.0.224/27 [110/3] via 10.39.1.66, 00:05:45, GigabitEthernet0/2
C       10.39.1.0/27 is directly connected, GigabitEthernet0/0.30
L       10.39.1.1/32 is directly connected, GigabitEthernet0/0.30
C       10.39.1.32/28 is directly connected, GigabitEthernet0/0.40
L       10.39.1.33/32 is directly connected, GigabitEthernet0/0.40
C       10.39.1.48/28 is directly connected, GigabitEthernet0/0.100
L       10.39.1.49/32 is directly connected, GigabitEthernet0/0.100
C       10.39.1.64/30 is directly connected, GigabitEthernet0/2
L       10.39.1.65/32 is directly connected, GigabitEthernet0/2
O IA    10.39.1.68/30 [110/2] via 10.39.1.66, 00:05:45, GigabitEthernet0/2
O IA    10.39.1.72/30 [110/101] via 10.39.1.66, 00:05:45, GigabitEthernet0/2
B    198.51.100.0/24 [20/0] via 203.0.113.1, 00:00:00
     203.0.113.0/24 is variably subnetted, 2 subnets, 2 masks
C       203.0.113.0/30 is directly connected, GigabitEthernet0/1
L       203.0.113.2/32 is directly connected, GigabitEthernet0/1

R-HQ#
```

## 33. R-CORE routing table

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 10.39.1.65 to network 0.0.0.0

     10.0.0.0/8 is variably subnetted, 13 subnets, 6 masks
O       10.39.0.0/25 [110/2] via 10.39.1.65, 00:05:47, GigabitEthernet0/0
O       10.39.0.128/26 [110/2] via 10.39.1.65, 00:05:47, GigabitEthernet0/0
O       10.39.0.192/27 [110/2] via 10.39.1.65, 00:05:47, GigabitEthernet0/0
O       10.39.0.224/27 [110/2] via 10.39.1.70, 00:05:52, GigabitEthernet0/1
O       10.39.1.0/27 [110/2] via 10.39.1.65, 00:05:47, GigabitEthernet0/0
O       10.39.1.32/28 [110/2] via 10.39.1.65, 00:05:47, GigabitEthernet0/0
O       10.39.1.48/28 [110/2] via 10.39.1.65, 00:05:47, GigabitEthernet0/0
C       10.39.1.64/30 is directly connected, GigabitEthernet0/0
L       10.39.1.66/32 is directly connected, GigabitEthernet0/0
C       10.39.1.68/30 is directly connected, GigabitEthernet0/1
L       10.39.1.69/32 is directly connected, GigabitEthernet0/1
C       10.39.1.72/30 is directly connected, GigabitEthernet0/2
L       10.39.1.73/32 is directly connected, GigabitEthernet0/2
S*   0.0.0.0/0 [1/0] via 10.39.1.65

R-CORE#
```

## 34. R-BRANCH routing table

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 10.39.1.69 to network 0.0.0.0

     10.0.0.0/8 is variably subnetted, 13 subnets, 6 masks
O IA    10.39.0.0/25 [110/3] via 10.39.1.69, 00:05:44, GigabitEthernet0/0
O IA    10.39.0.128/26 [110/3] via 10.39.1.69, 00:05:44, GigabitEthernet0/0
O IA    10.39.0.192/27 [110/3] via 10.39.1.69, 00:05:44, GigabitEthernet0/0
C       10.39.0.224/27 is directly connected, GigabitEthernet0/1
L       10.39.0.225/32 is directly connected, GigabitEthernet0/1
O IA    10.39.1.0/27 [110/3] via 10.39.1.69, 00:05:44, GigabitEthernet0/0
O IA    10.39.1.32/28 [110/3] via 10.39.1.69, 00:05:44, GigabitEthernet0/0
O IA    10.39.1.48/28 [110/3] via 10.39.1.69, 00:05:44, GigabitEthernet0/0
O IA    10.39.1.64/30 [110/2] via 10.39.1.69, 00:05:54, GigabitEthernet0/0
C       10.39.1.68/30 is directly connected, GigabitEthernet0/0
L       10.39.1.70/32 is directly connected, GigabitEthernet0/0
C       10.39.1.72/30 is directly connected, GigabitEthernet0/2
L       10.39.1.74/32 is directly connected, GigabitEthernet0/2
S*   0.0.0.0/0 [1/0] via 10.39.1.69

R-BRANCH#
```

## 35. R-ISP routing table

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

     10.0.0.0/8 is variably subnetted, 7 subnets, 4 masks
B       10.39.0.0/25 [20/0] via 203.0.113.2, 00:00:00
B       10.39.0.128/26 [20/0] via 203.0.113.2, 00:00:00
B       10.39.0.192/27 [20/0] via 203.0.113.2, 00:00:00
B       10.39.0.224/27 [20/0] via 203.0.113.2, 00:00:00
B       10.39.1.0/27 [20/0] via 203.0.113.2, 00:00:00
B       10.39.1.32/28 [20/0] via 203.0.113.2, 00:00:00
B       10.39.1.48/28 [20/0] via 203.0.113.2, 00:00:00
     198.51.100.0/24 is variably subnetted, 2 subnets, 2 masks
C       198.51.100.0/24 is directly connected, GigabitEthernet0/1
L       198.51.100.1/32 is directly connected, GigabitEthernet0/1
     203.0.113.0/24 is variably subnetted, 2 subnets, 2 masks
C       203.0.113.0/30 is directly connected, GigabitEthernet0/0
L       203.0.113.1/32 is directly connected, GigabitEthernet0/0

R-ISP#
```

## 36. R-CORE has both OSPF neighbours

```
show ip ospf neighbor


Neighbor ID     Pri   State           Dead Time   Address         Interface
1.1.1.1           1   FULL/BDR        00:00:31    10.39.1.65      GigabitEthernet0/0
3.3.3.3           1   FULL/DR         00:00:30    10.39.1.70      GigabitEthernet0/1
3.3.3.3           1   FULL/DR         00:00:31    10.39.1.74      GigabitEthernet0/2
R-CORE#
```

## 37. R-CORE is the area border router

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
        Number of interfaces in this area is 1
        Area has no authentication
        SPF algorithm executed 3 times
        Area ranges are
        Number of LSA 6. Checksum Sum 0x02e0e8
        Number of opaque link LSA 0. Checksum Sum 0x000000
        Number of DCbitless LSA 0
        Number of indication LSA 0
        Number of DoNotAge LSA 0
Flood list length 0
    Area 1
        Number of interfaces in this area is 2
        Area has no authentication
        SPF algorithm executed 3 times
        Area ranges are
        Number of LSA 11. Checksum Sum 0x04a637
        Number of opaque link LSA 0. Checksum Sum 0x000000
        Number of DCbitless LSA 0
        Number of indication LSA 0
        Number of DoNotAge LSA 0
        Flood list length 0

R-CORE#
```

## 38. R-HQ has an established BGP session

```
show ip bgp summary
BGP router identifier 1.1.1.1, local AS number 65039
BGP table version is 9, main routing table version 6
8 network entries using 1056 bytes of memory
8 path entries using 416 bytes of memory
1/1 BGP path/bestpath attribute entries using 184 bytes of memory
2 BGP AS-PATH entries using 48 bytes of memory
0 BGP route-map cache entries using 0 bytes of memory
0 BGP filter-list cache entries using 0 bytes of memory
Bitfield cache entries: current 1 (at peak 1) using 32 bytes of memory
BGP using 1736 total bytes of memory
BGP activity 8/0 prefixes, 8/0 paths, scan interval 60 secs

Neighbor        V    AS MsgRcvd MsgSent   TblVer  InQ OutQ Up/Down  State/PfxRcd
203.0.113.1     4   100       9       8        9    0    0 00:06:51        4

R-HQ#
```

## 39. SW-HQ-1 has all HQ VLANs

```
show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Fa0/5, Fa0/6, Fa0/7, Fa0/8
                                                Fa0/9, Fa0/10, Fa0/11, Fa0/12
                                                Fa0/13, Fa0/14, Fa0/15, Fa0/16
                                                Fa0/17, Fa0/18, Fa0/19, Fa0/20
                                                Fa0/24
10   LABORATORY                       active    Fa0/1, Fa0/2
20   MEDICAL_RECORDS                  active    Fa0/3, Fa0/4
30   ADMINISTRATION                   active    
40   IT_MANAGEMENT                    active    
70   PHARMACY                         active    
100  SERVERS                          active    Fa0/21, Fa0/22, Fa0/23
1002 fddi-default                     active    
1003 token-ring-default               active    
1004 fddinet-default                  active    
1005 trnet-default                    active    
SW-HQ-1#
```

## 40. SW-HQ-1 trunks are up

```
show interfaces trunk
Port        Mode         Encapsulation  Status        Native vlan
Gig0/1      on           802.1q         trunking      1
Gig0/2      on           802.1q         trunking      1

Port        Vlans allowed on trunk
Gig0/1      10,20,30,40,70,100
Gig0/2      10,20,30,40,70,100

Port        Vlans allowed and active in management domain
Gig0/1      10,20,30,40,70,100
Gig0/2      10,20,30,40,70,100

Port        Vlans in spanning tree forwarding state and not pruned
Gig0/1      10,20,30,40,70,100
Gig0/2      10,20,30,40,70,100

SW-HQ-1#
```

## 41. SW-HQ-2 has all HQ VLANs

```
show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Fa0/7, Fa0/8, Fa0/9, Fa0/10
                                                Fa0/11, Fa0/12, Fa0/13, Fa0/14
                                                Fa0/15, Fa0/16, Fa0/17, Fa0/18
                                                Fa0/19, Fa0/20, Fa0/21, Fa0/22
                                                Fa0/23, Fa0/24, Gig0/1
10   LABORATORY                       active    
20   MEDICAL_RECORDS                  active    
30   ADMINISTRATION                   active    Fa0/1, Fa0/2
40   IT_MANAGEMENT                    active    Fa0/3, Fa0/4
70   PHARMACY                         active    Fa0/5, Fa0/6
100  SERVERS                          active    
1002 fddi-default                     active    
1003 token-ring-default               active    
1004 fddinet-default                  active    
1005 trnet-default                    active    
SW-HQ-2#
```

## 42. SW-HQ-2 trunks are up

```
show interfaces trunk
Port        Mode         Encapsulation  Status        Native vlan
Gig0/2      on           802.1q         trunking      1

Port        Vlans allowed on trunk
Gig0/2      10,20,30,40,70,100

Port        Vlans allowed and active in management domain
Gig0/2      10,20,30,40,70,100

Port        Vlans in spanning tree forwarding state and not pruned
Gig0/2      10,20,30,40,70,100

SW-HQ-2#
```

## 43. Port security on SW-HQ-1

```
show port-security
Secure Port MaxSecureAddr CurrentAddr SecurityViolation Security Action
               (Count)       (Count)        (Count)
--------------------------------------------------------------------
        Fa0/1        1          1                 0         Shutdown
        Fa0/2        1          1                 0         Shutdown
        Fa0/3        1          1                 0         Shutdown
        Fa0/4        1          1                 0         Shutdown
----------------------------------------------------------------------
SW-HQ-1#
```

## 44. IT-PC1 logs in to R-HQ with SSH

```
ssh -l admin 10.39.1.33

Password: 

Authorized access only. Healthcare Information Exchange network.

R-HQ>show ip ssh
SSH Enabled - version 2.0
Authentication timeout: 120 secs; Authentication retries: 3
R-HQ>
```

## 45. Telnet to R-HQ is refused

```
telnet 10.39.1.33
Trying 10.39.1.33 ...Open

[Connection to 10.39.1.33 closed by foreign host]
C:\>
```

## 46. IT-PC1 logs in to R-CORE with SSH

```
ssh -l admin 10.39.1.66

Password: 

Authorized access only. Healthcare Information Exchange network.

R-CORE>
```

## 47. IT-PC1 logs in to R-BRANCH with SSH

```
ssh -l admin 10.39.1.70

Password: 

Authorized access only. Healthcare Information Exchange network.

R-BRANCH>
```

## 48. LAB-PC1 is blocked from SSH to R-HQ

```
ssh -l admin 10.39.1.33

% Connection refused by remote host
C:\>
```

## 49. LAB-PC1 is blocked from SSH to R-CORE

```
ssh -l admin 10.39.1.66

% Connection refused by remote host
C:\>
```

## 50. LAB-PC1 is blocked from SSH to R-BRANCH

```
ssh -l admin 10.39.1.70

% Connection refused by remote host
C:\>
```

## 51. RECORDS-PC1 is blocked from SSH to R-HQ

```
ssh -l admin 10.39.1.33

% Connection refused by remote host
C:\>
```

## 52. RECORDS-PC1 is blocked from SSH to R-CORE

```
ssh -l admin 10.39.1.66

% Connection refused by remote host
C:\>
```

## 53. RECORDS-PC1 is blocked from SSH to R-BRANCH

```
ssh -l admin 10.39.1.70

% Connection refused by remote host
C:\>
```

## 54. ADMIN-PC1 is blocked from SSH to R-HQ

```
ssh -l admin 10.39.1.33

% Connection refused by remote host
C:\>
```

## 55. ADMIN-PC1 is blocked from SSH to R-CORE

```
ssh -l admin 10.39.1.66

% Connection refused by remote host
C:\>
```

## 56. ADMIN-PC1 is blocked from SSH to R-BRANCH

```
ssh -l admin 10.39.1.70

% Connection refused by remote host
C:\>
```

## 57. PHARMACY-PC1 is blocked from SSH to R-HQ

```
ssh -l admin 10.39.1.33

% Connection refused by remote host
C:\>
```

## 58. PHARMACY-PC1 is blocked from SSH to R-CORE

```
ssh -l admin 10.39.1.66

% Connection refused by remote host
C:\>
```

## 59. PHARMACY-PC1 is blocked from SSH to R-BRANCH

```
ssh -l admin 10.39.1.70

% Connection refused by remote host
C:\>
```

## 60. BRANCH-PC1 is blocked from SSH to R-HQ

```
ssh -l admin 10.39.1.33

% Connection refused by remote host
C:\>
```

## 61. BRANCH-PC1 is blocked from SSH to R-CORE

```
ssh -l admin 10.39.1.66

% Connection refused by remote host
C:\>
```

## 62. BRANCH-PC1 is blocked from SSH to R-BRANCH

```
ssh -l admin 10.39.1.70

% Connection refused by remote host
C:\>
```

## 63. Access list on R-HQ

```
show access-lists
Standard IP access list 10
    10 permit 10.39.1.32 0.0.0.15 (3 match(es))
    20 deny any (25 match(es))

R-HQ#
```

## 64. Both R-CORE to R-BRANCH links have an OSPF neighbour

```
show ip ospf neighbor


Neighbor ID     Pri   State           Dead Time   Address         Interface
1.1.1.1           1   FULL/BDR        00:00:35    10.39.1.65      GigabitEthernet0/0
3.3.3.3           1   FULL/DR         00:00:35    10.39.1.70      GigabitEthernet0/1
3.3.3.3           1   FULL/DR         00:00:35    10.39.1.74      GigabitEthernet0/2
R-CORE#
```

## 65. Main link shut down during a ping: traffic recovers

```
ping -n 40 10.39.1.52

Pinging 10.39.1.52 with 32 bytes of data:

Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time=10ms TTL=125
Request timed out.
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time=5ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time=11ms TTL=125
Reply from 10.39.1.52: bytes=32 time=10ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time=10ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time=10ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time=11ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time=1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time<1ms TTL=125
Reply from 10.39.1.52: bytes=32 time=1ms TTL=125

Ping statistics for 10.39.1.52:
    Packets: Sent = 40, Received = 39, Lost = 1 (3% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 11ms, Average = 1ms

C:\>
```

## 66. R-BRANCH uses the backup default route

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 10.39.1.73 to network 0.0.0.0

     10.0.0.0/8 is variably subnetted, 11 subnets, 6 masks
O IA    10.39.0.0/25 [110/102] via 10.39.1.73, 00:00:36, GigabitEthernet0/2
O IA    10.39.0.128/26 [110/102] via 10.39.1.73, 00:00:36, GigabitEthernet0/2
O IA    10.39.0.192/27 [110/102] via 10.39.1.73, 00:00:36, GigabitEthernet0/2
C       10.39.0.224/27 is directly connected, GigabitEthernet0/1
L       10.39.0.225/32 is directly connected, GigabitEthernet0/1
O IA    10.39.1.0/27 [110/102] via 10.39.1.73, 00:00:36, GigabitEthernet0/2
O IA    10.39.1.32/28 [110/102] via 10.39.1.73, 00:00:36, GigabitEthernet0/2
O IA    10.39.1.48/28 [110/102] via 10.39.1.73, 00:00:36, GigabitEthernet0/2
O IA    10.39.1.64/30 [110/101] via 10.39.1.73, 00:00:36, GigabitEthernet0/2
C       10.39.1.72/30 is directly connected, GigabitEthernet0/2
L       10.39.1.74/32 is directly connected, GigabitEthernet0/2
S*   0.0.0.0/0 [200/0] via 10.39.1.73

R-BRANCH#
```

## 67. R-HQ still has the Branch route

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

     10.0.0.0/8 is variably subnetted, 16 subnets, 6 masks
C       10.39.0.0/25 is directly connected, GigabitEthernet0/0.20
L       10.39.0.1/32 is directly connected, GigabitEthernet0/0.20
C       10.39.0.128/26 is directly connected, GigabitEthernet0/0.70
L       10.39.0.129/32 is directly connected, GigabitEthernet0/0.70
C       10.39.0.192/27 is directly connected, GigabitEthernet0/0.10
L       10.39.0.193/32 is directly connected, GigabitEthernet0/0.10
O IA    10.39.0.224/27 [110/102] via 10.39.1.66, 00:00:33, GigabitEthernet0/2
C       10.39.1.0/27 is directly connected, GigabitEthernet0/0.30
L       10.39.1.1/32 is directly connected, GigabitEthernet0/0.30
C       10.39.1.32/28 is directly connected, GigabitEthernet0/0.40
L       10.39.1.33/32 is directly connected, GigabitEthernet0/0.40
C       10.39.1.48/28 is directly connected, GigabitEthernet0/0.100
L       10.39.1.49/32 is directly connected, GigabitEthernet0/0.100
C       10.39.1.64/30 is directly connected, GigabitEthernet0/2
L       10.39.1.65/32 is directly connected, GigabitEthernet0/2
O IA    10.39.1.72/30 [110/101] via 10.39.1.66, 00:07:28, GigabitEthernet0/2
B    198.51.100.0/24 [20/0] via 203.0.113.1, 00:00:00
     203.0.113.0/24 is variably subnetted, 2 subnets, 2 masks
C       203.0.113.0/30 is directly connected, GigabitEthernet0/1
L       203.0.113.2/32 is directly connected, GigabitEthernet0/1

R-HQ#
```

## 68. BRANCH-PC1 traces the path to APP-SERVER over the backup link

```
tracert 10.39.1.52

Tracing route to 10.39.1.52 over a maximum of 30 hops: 

  1   0 ms      0 ms      0 ms      10.39.0.225
  2   0 ms      0 ms      0 ms      10.39.1.73
  3   0 ms      0 ms      10 ms     10.39.1.65
  4   0 ms      0 ms      10 ms     10.39.1.52

Trace complete.

C:\>
```

## 69. BRANCH-PC2 pings ISP-WEB over the backup link

```
ping 198.51.100.10

Pinging 198.51.100.10 with 32 bytes of data:

Reply from 198.51.100.10: bytes=32 time<1ms TTL=124
Reply from 198.51.100.10: bytes=32 time<1ms TTL=124
Reply from 198.51.100.10: bytes=32 time=10ms TTL=124
Reply from 198.51.100.10: bytes=32 time=29ms TTL=124

Ping statistics for 198.51.100.10:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 29ms, Average = 9ms

C:\>
```

## 70. LAB-PC1 pings BRANCH-PC1 over the backup link

```
ping 10.39.0.234

Pinging 10.39.0.234 with 32 bytes of data:

Reply from 10.39.0.234: bytes=32 time=11ms TTL=125
Reply from 10.39.0.234: bytes=32 time=11ms TTL=125
Reply from 10.39.0.234: bytes=32 time<1ms TTL=125
Reply from 10.39.0.234: bytes=32 time<1ms TTL=125

Ping statistics for 10.39.0.234:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 11ms, Average = 5ms

C:\>
```

## 71. R-BRANCH returns to the main link

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 10.39.1.69 to network 0.0.0.0

     10.0.0.0/8 is variably subnetted, 13 subnets, 6 masks
O IA    10.39.0.0/25 [110/3] via 10.39.1.69, 00:00:06, GigabitEthernet0/0
O IA    10.39.0.128/26 [110/3] via 10.39.1.69, 00:00:06, GigabitEthernet0/0
O IA    10.39.0.192/27 [110/3] via 10.39.1.69, 00:00:06, GigabitEthernet0/0
C       10.39.0.224/27 is directly connected, GigabitEthernet0/1
L       10.39.0.225/32 is directly connected, GigabitEthernet0/1
O IA    10.39.1.0/27 [110/3] via 10.39.1.69, 00:00:06, GigabitEthernet0/0
O IA    10.39.1.32/28 [110/3] via 10.39.1.69, 00:00:06, GigabitEthernet0/0
O IA    10.39.1.48/28 [110/3] via 10.39.1.69, 00:00:06, GigabitEthernet0/0
O IA    10.39.1.64/30 [110/2] via 10.39.1.69, 00:00:06, GigabitEthernet0/0
C       10.39.1.68/30 is directly connected, GigabitEthernet0/0
L       10.39.1.70/32 is directly connected, GigabitEthernet0/0
C       10.39.1.72/30 is directly connected, GigabitEthernet0/2
L       10.39.1.74/32 is directly connected, GigabitEthernet0/2
S*   0.0.0.0/0 [1/0] via 10.39.1.69

R-BRANCH#
```

## 72. BRANCH-PC1 traces the path to APP-SERVER after the main link returns

```
tracert 10.39.1.52

Tracing route to 10.39.1.52 over a maximum of 30 hops: 

  1   0 ms      0 ms      0 ms      10.39.0.225
  2   0 ms      0 ms      0 ms      10.39.1.69
  3   0 ms      0 ms      0 ms      10.39.1.65
  4   0 ms      0 ms      0 ms      10.39.1.52

Trace complete.

C:\>
```
