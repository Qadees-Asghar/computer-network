# Packet Tracer test results: final

2026-12-20 23:18, X = 39, 41 of 41 passed. Output below is copied from the devices.

| # | Test | Command | Expected | Result |
|---|---|---|---|---|
| 1 | BR-PC1 gets its address by DHCP | `ipconfig /all` | Address in 10.39.0.160/27 from 10.39.0.162 | Pass |
| 2 | BR-PC2 gets its address by DHCP | `ipconfig /all` | Address in 10.39.0.160/27 from 10.39.0.162 | Pass |
| 3 | LAB-PC1 pings REC-PC1 | `ping 10.39.0.11 (attempt 2)` | 4 of 4 replies | Pass |
| 4 | REC-PC1 pings ADM-PC1 | `ping 10.39.0.203 (attempt 2)` | 4 of 4 replies | Pass |
| 5 | ADM-PC1 pings IT-PC1 | `ping 10.39.0.235 (attempt 2)` | 4 of 4 replies | Pass |
| 6 | IT-PC1 pings LAB-PC2 | `ping 10.39.0.140 (attempt 2)` | 4 of 4 replies | Pass |
| 7 | LAB-PC1 pings BR-PC1 | `ping 10.39.0.170 (attempt 2)` | 4 of 4 replies | Pass |
| 8 | BR-PC1 pings REC-PC2 | `ping 10.39.0.12 (attempt 3)` | 4 of 4 replies | Pass |
| 9 | LAB-PC1 pings FileTransfer-Server | `ping 10.39.0.244 (attempt 2)` | 4 of 4 replies | Pass |
| 10 | REC-PC1 pings FileTransfer-Server | `ping 10.39.0.244` | 4 of 4 replies | Pass |
| 11 | ADM-PC1 pings FileTransfer-Server | `ping 10.39.0.244` | 4 of 4 replies | Pass |
| 12 | IT-PC1 pings FileTransfer-Server | `ping 10.39.0.244` | 4 of 4 replies | Pass |
| 13 | BR-PC1 pings FileTransfer-Server | `ping 10.39.0.244` | 4 of 4 replies | Pass |
| 14 | ADM-PC2 pings ISP-Web-Server | `ping 198.51.100.10 (attempt 2)` | 4 of 4 replies | Pass |
| 15 | BR-PC2 pings ISP-Web-Server | `ping 198.51.100.10 (attempt 2)` | 4 of 4 replies | Pass |
| 16 | LAB-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 17 | LAB-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 18 | REC-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 19 | REC-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 20 | ADM-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 21 | ADM-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 22 | IT-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 23 | IT-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 24 | BR-PC1 opens www.healthexchange.com | `Web browser: http://www.healthexchange.com` | Page containing 'Healthcare Information Exchange' | Pass |
| 25 | BR-PC1 opens www.isp-test.com | `Web browser: http://www.isp-test.com` | Page containing 'ISP Internet Test Site' | Pass |
| 26 | BR-PC1 traces the path to FileTransfer-Server | `tracert 10.39.0.244` | 10.39.0.161 > 10.39.1.5 > 10.39.1.1 > 10.39.0.244 | Pass |
| 27 | BR-PC1 traces the path to ISP-Web-Server | `tracert 198.51.100.10` | 10.39.0.161 > 10.39.1.5 > 10.39.1.1 > 203.0.113.1 > 198.51.100.10 | Pass |
| 28 | R-HQ routing table | `show ip route` | O IA to the Branch, B to the ISP | Pass |
| 29 | R-CORE routing table | `show ip route` | O routes and S* default to R-HQ | Pass |
| 30 | R-BRANCH routing table | `show ip route` | O IA routes and S* default to R-CORE | Pass |
| 31 | ISP routing table | `show ip route` | B route for each of the 6 LANs | Pass |
| 32 | R-CORE has both OSPF neighbours | `show ip ospf neighbor` | 1.1.1.1 and 3.3.3.3 in FULL | Pass |
| 33 | R-CORE is the area border router | `show ip ospf` | area border router | Pass |
| 34 | R-HQ has an established BGP session | `show ip bgp summary` | ISP AS 100 with a prefix count | Pass |
| 35 | SW-HQ1 has all HQ VLANs | `show vlan brief` | 5 named VLANs | Pass |
| 36 | SW-HQ1 trunks are up | `show interfaces trunk` | Gig0/1, Gig0/2 trunking | Pass |
| 37 | SW-HQ2 has all HQ VLANs | `show vlan brief` | 5 named VLANs | Pass |
| 38 | SW-HQ2 trunks are up | `show interfaces trunk` | Gig0/2 trunking | Pass |
| 39 | Port security on SW-HQ1 | `show port-security` | 4 ports, maximum 1, Shutdown, no violations | Pass |
| 40 | IT-PC1 logs in to R-HQ with SSH | `ssh -l admin 10.39.0.225` | R-HQ prompt | Pass |
| 41 | Telnet to R-HQ is refused | `telnet 10.39.0.225` | Connection closed | Pass |

## 1. BR-PC1 gets its address by DHCP

```
ipconfig /all

FastEthernet0 Connection:(default port)

   Connection-specific DNS Suffix..: 
   Physical Address................: 000C.CF2E.52D5
   Link-local IPv6 Address.........: FE80::20C:CFFF:FE2E:52D5
   IPv6 Address....................: ::
   IPv4 Address....................: 10.39.0.170
   Subnet Mask.....................: 255.255.255.224
   Default Gateway.................: ::
                                     10.39.0.161
   DHCP Servers....................: 10.39.0.162
   DHCPv6 IAID.....................: 
   DHCPv6 Client DUID..............: 00-01-00-01-23-EC-CD-25-00-0C-CF-2E-52-D5
   DNS Servers.....................: ::
                                     10.39.0.242

Bluetooth Connection:

   Connection-specific DNS Suffix..: 
   Physical Address................: 0005.5E6C.C58B
   Link-local IPv6 Address.........: ::
 --More--
```

## 2. BR-PC2 gets its address by DHCP

```
ipconfig /all

FastEthernet0 Connection:(default port)

   Connection-specific DNS Suffix..: 
   Physical Address................: 0001.965A.21BA
   Link-local IPv6 Address.........: FE80::201:96FF:FE5A:21BA
   IPv6 Address....................: ::
   IPv4 Address....................: 10.39.0.171
   Subnet Mask.....................: 255.255.255.224
   Default Gateway.................: ::
                                     10.39.0.161
   DHCP Servers....................: 10.39.0.162
   DHCPv6 IAID.....................: 
   DHCPv6 Client DUID..............: 00-01-00-01-58-A9-B6-47-00-01-96-5A-21-BA
   DNS Servers.....................: ::
                                     10.39.0.242

Bluetooth Connection:

   Connection-specific DNS Suffix..: 
   Physical Address................: 00E0.F9D8.8AED
   Link-local IPv6 Address.........: ::
 --More--
```

## 3. LAB-PC1 pings REC-PC1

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

## 4. REC-PC1 pings ADM-PC1

```
ping 10.39.0.203

Pinging 10.39.0.203 with 32 bytes of data:

Reply from 10.39.0.203: bytes=32 time<1ms TTL=127
Reply from 10.39.0.203: bytes=32 time<1ms TTL=127
Reply from 10.39.0.203: bytes=32 time<1ms TTL=127
Reply from 10.39.0.203: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.0.203:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\>
```

## 5. ADM-PC1 pings IT-PC1

```
ping 10.39.0.235

Pinging 10.39.0.235 with 32 bytes of data:

Reply from 10.39.0.235: bytes=32 time=1ms TTL=127
Reply from 10.39.0.235: bytes=32 time<1ms TTL=127
Reply from 10.39.0.235: bytes=32 time=1ms TTL=127
Reply from 10.39.0.235: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.0.235:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 1ms, Average = 0ms

C:\>
```

## 6. IT-PC1 pings LAB-PC2

```
ping 10.39.0.140

Pinging 10.39.0.140 with 32 bytes of data:

Reply from 10.39.0.140: bytes=32 time<1ms TTL=127
Reply from 10.39.0.140: bytes=32 time<1ms TTL=127
Reply from 10.39.0.140: bytes=32 time<1ms TTL=127
Reply from 10.39.0.140: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.0.140:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\>
```

## 7. LAB-PC1 pings BR-PC1

```
ping 10.39.0.170

Pinging 10.39.0.170 with 32 bytes of data:

Reply from 10.39.0.170: bytes=32 time<1ms TTL=125
Reply from 10.39.0.170: bytes=32 time<1ms TTL=125
Reply from 10.39.0.170: bytes=32 time<1ms TTL=125
Reply from 10.39.0.170: bytes=32 time=10ms TTL=125

Ping statistics for 10.39.0.170:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 10ms, Average = 2ms

C:\>
```

## 8. BR-PC1 pings REC-PC2

```
ping 10.39.0.12

Pinging 10.39.0.12 with 32 bytes of data:

Reply from 10.39.0.12: bytes=32 time<1ms TTL=125
Reply from 10.39.0.12: bytes=32 time<1ms TTL=125
Reply from 10.39.0.12: bytes=32 time=12ms TTL=125
Reply from 10.39.0.12: bytes=32 time<1ms TTL=125

Ping statistics for 10.39.0.12:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 12ms, Average = 3ms

C:\>
```

## 9. LAB-PC1 pings FileTransfer-Server

```
ping 10.39.0.244

Pinging 10.39.0.244 with 32 bytes of data:

Reply from 10.39.0.244: bytes=32 time<1ms TTL=127
Reply from 10.39.0.244: bytes=32 time<1ms TTL=127
Reply from 10.39.0.244: bytes=32 time<1ms TTL=127
Reply from 10.39.0.244: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.0.244:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\>
```

## 10. REC-PC1 pings FileTransfer-Server

```
ping 10.39.0.244

Pinging 10.39.0.244 with 32 bytes of data:

Reply from 10.39.0.244: bytes=32 time=2ms TTL=127
Reply from 10.39.0.244: bytes=32 time<1ms TTL=127
Reply from 10.39.0.244: bytes=32 time<1ms TTL=127
Reply from 10.39.0.244: bytes=32 time=10ms TTL=127

Ping statistics for 10.39.0.244:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 10ms, Average = 3ms

C:\>
```

## 11. ADM-PC1 pings FileTransfer-Server

```
ping 10.39.0.244

Pinging 10.39.0.244 with 32 bytes of data:

Reply from 10.39.0.244: bytes=32 time<1ms TTL=127
Reply from 10.39.0.244: bytes=32 time<1ms TTL=127
Reply from 10.39.0.244: bytes=32 time<1ms TTL=127
Reply from 10.39.0.244: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.0.244:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\>
```

## 12. IT-PC1 pings FileTransfer-Server

```
ping 10.39.0.244

Pinging 10.39.0.244 with 32 bytes of data:

Reply from 10.39.0.244: bytes=32 time<1ms TTL=127
Reply from 10.39.0.244: bytes=32 time=28ms TTL=127
Reply from 10.39.0.244: bytes=32 time<1ms TTL=127
Reply from 10.39.0.244: bytes=32 time<1ms TTL=127

Ping statistics for 10.39.0.244:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 28ms, Average = 7ms

C:\>
```

## 13. BR-PC1 pings FileTransfer-Server

```
ping 10.39.0.244

Pinging 10.39.0.244 with 32 bytes of data:

Reply from 10.39.0.244: bytes=32 time<1ms TTL=125
Reply from 10.39.0.244: bytes=32 time<1ms TTL=125
Reply from 10.39.0.244: bytes=32 time=10ms TTL=125
Reply from 10.39.0.244: bytes=32 time<1ms TTL=125

Ping statistics for 10.39.0.244:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 10ms, Average = 2ms

C:\>
```

## 14. ADM-PC2 pings ISP-Web-Server

```
ping 198.51.100.10

Pinging 198.51.100.10 with 32 bytes of data:

Reply from 198.51.100.10: bytes=32 time<1ms TTL=126
Reply from 198.51.100.10: bytes=32 time<1ms TTL=126
Reply from 198.51.100.10: bytes=32 time<1ms TTL=126
Reply from 198.51.100.10: bytes=32 time=12ms TTL=126

Ping statistics for 198.51.100.10:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 12ms, Average = 3ms

C:\>
```

## 15. BR-PC2 pings ISP-Web-Server

```
ping 198.51.100.10

Pinging 198.51.100.10 with 32 bytes of data:

Reply from 198.51.100.10: bytes=32 time=24ms TTL=124
Reply from 198.51.100.10: bytes=32 time=10ms TTL=124
Reply from 198.51.100.10: bytes=32 time<1ms TTL=124
Reply from 198.51.100.10: bytes=32 time=14ms TTL=124

Ping statistics for 198.51.100.10:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 24ms, Average = 12ms

C:\>
```

## 16. LAB-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital and the regional healthcare branch.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, IT Management</p></center></body></html>
```

## 17. LAB-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 18. REC-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital and the regional healthcare branch.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, IT Management</p></center></body></html>
```

## 19. REC-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 20. ADM-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital and the regional healthcare branch.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, IT Management</p></center></body></html>
```

## 21. ADM-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 22. IT-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital and the regional healthcare branch.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, IT Management</p></center></body></html>
```

## 23. IT-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 24. BR-PC1 opens www.healthexchange.com

```
<html><head><title>Healthcare Information Exchange</title></head><body><center><h1>Healthcare Information Exchange</h1><p>Connecting the central hospital and the regional healthcare branch.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, IT Management</p></center></body></html>
```

## 25. BR-PC1 opens www.isp-test.com

```
<html><head><title>ISP Internet Test Site</title></head><body><center><h1>ISP Internet Test Site</h1><p>This page is served from the ISP network, AS 100.</p></center></body></html>
```

## 26. BR-PC1 traces the path to FileTransfer-Server

```
tracert 10.39.0.244

Tracing route to 10.39.0.244 over a maximum of 30 hops: 

  1   0 ms      0 ms      0 ms      10.39.0.161
  2   0 ms      1 ms      0 ms      10.39.1.5
  3   0 ms      0 ms      1 ms      10.39.1.1
  4   0 ms      0 ms      0 ms      10.39.0.244

Trace complete.

C:\>
```

## 27. BR-PC1 traces the path to ISP-Web-Server

```
tracert 198.51.100.10

Tracing route to 198.51.100.10 over a maximum of 30 hops: 

  1   0 ms      2 ms      0 ms      10.39.0.161
  2   29 ms     0 ms      16 ms     10.39.1.5
  3   11 ms     14 ms     0 ms      10.39.1.1
  4   12 ms     11 ms     11 ms     203.0.113.1
  5   10 ms     13 ms     0 ms      198.51.100.10

Trace complete.

C:\>
```

## 28. R-HQ routing table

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

     10.0.0.0/8 is variably subnetted, 14 subnets, 5 masks
C       10.39.0.0/25 is directly connected, GigabitEthernet0/0.20
L       10.39.0.1/32 is directly connected, GigabitEthernet0/0.20
C       10.39.0.128/27 is directly connected, GigabitEthernet0/0.10
L       10.39.0.129/32 is directly connected, GigabitEthernet0/0.10
O IA    10.39.0.160/27 [110/3] via 10.39.1.2, 00:05:39, GigabitEthernet0/2
C       10.39.0.192/27 is directly connected, GigabitEthernet0/0.30
L       10.39.0.193/32 is directly connected, GigabitEthernet0/0.30
C       10.39.0.224/28 is directly connected, GigabitEthernet0/0.40
L       10.39.0.225/32 is directly connected, GigabitEthernet0/0.40
C       10.39.0.240/28 is directly connected, GigabitEthernet0/0.100
L       10.39.0.241/32 is directly connected, GigabitEthernet0/0.100
C       10.39.1.0/30 is directly connected, GigabitEthernet0/2
L       10.39.1.1/32 is directly connected, GigabitEthernet0/2
O IA    10.39.1.4/30 [110/2] via 10.39.1.2, 00:05:49, GigabitEthernet0/2
B    198.51.100.0/24 [20/0] via 203.0.113.1, 00:00:00
     203.0.113.0/24 is variably subnetted, 2 subnets, 2 masks
C       203.0.113.0/30 is directly connected, GigabitEthernet0/1
L       203.0.113.2/32 is directly connected, GigabitEthernet0/1

R-HQ#
```

## 29. R-CORE routing table

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 10.39.1.1 to network 0.0.0.0

     10.0.0.0/8 is variably subnetted, 10 subnets, 5 masks
O       10.39.0.0/25 [110/2] via 10.39.1.1, 00:05:51, GigabitEthernet0/0
O       10.39.0.128/27 [110/2] via 10.39.1.1, 00:05:51, GigabitEthernet0/0
O       10.39.0.160/27 [110/2] via 10.39.1.6, 00:05:46, GigabitEthernet0/1
O       10.39.0.192/27 [110/2] via 10.39.1.1, 00:05:51, GigabitEthernet0/0
O       10.39.0.224/28 [110/2] via 10.39.1.1, 00:05:51, GigabitEthernet0/0
O       10.39.0.240/28 [110/2] via 10.39.1.1, 00:05:51, GigabitEthernet0/0
C       10.39.1.0/30 is directly connected, GigabitEthernet0/0
L       10.39.1.2/32 is directly connected, GigabitEthernet0/0
C       10.39.1.4/30 is directly connected, GigabitEthernet0/1
L       10.39.1.5/32 is directly connected, GigabitEthernet0/1
S*   0.0.0.0/0 [1/0] via 10.39.1.1

R-CORE#
```

## 30. R-BRANCH routing table

```
show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 10.39.1.5 to network 0.0.0.0

     10.0.0.0/8 is variably subnetted, 10 subnets, 5 masks
O IA    10.39.0.0/25 [110/3] via 10.39.1.5, 00:05:39, GigabitEthernet0/0
O IA    10.39.0.128/27 [110/3] via 10.39.1.5, 00:05:39, GigabitEthernet0/0
C       10.39.0.160/27 is directly connected, GigabitEthernet0/1
L       10.39.0.161/32 is directly connected, GigabitEthernet0/1
O IA    10.39.0.192/27 [110/3] via 10.39.1.5, 00:05:39, GigabitEthernet0/0
O IA    10.39.0.224/28 [110/3] via 10.39.1.5, 00:05:39, GigabitEthernet0/0
O IA    10.39.0.240/28 [110/3] via 10.39.1.5, 00:05:39, GigabitEthernet0/0
O IA    10.39.1.0/30 [110/2] via 10.39.1.5, 00:05:49, GigabitEthernet0/0
C       10.39.1.4/30 is directly connected, GigabitEthernet0/0
L       10.39.1.6/32 is directly connected, GigabitEthernet0/0
S*   0.0.0.0/0 [1/0] via 10.39.1.5

R-BRANCH#
```

## 31. ISP routing table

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

     10.0.0.0/8 is variably subnetted, 6 subnets, 3 masks
B       10.39.0.0/25 [20/0] via 203.0.113.2, 00:00:00
B       10.39.0.128/27 [20/0] via 203.0.113.2, 00:00:00
B       10.39.0.160/27 [20/0] via 203.0.113.2, 00:00:00
B       10.39.0.192/27 [20/0] via 203.0.113.2, 00:00:00
B       10.39.0.224/28 [20/0] via 203.0.113.2, 00:00:00
B       10.39.0.240/28 [20/0] via 203.0.113.2, 00:00:00
     198.51.100.0/24 is variably subnetted, 2 subnets, 2 masks
C       198.51.100.0/24 is directly connected, GigabitEthernet0/1
L       198.51.100.1/32 is directly connected, GigabitEthernet0/1
     203.0.113.0/24 is variably subnetted, 2 subnets, 2 masks
C       203.0.113.0/30 is directly connected, GigabitEthernet0/0
L       203.0.113.1/32 is directly connected, GigabitEthernet0/0

ISP#
```

## 32. R-CORE has both OSPF neighbours

```
show ip ospf neighbor


Neighbor ID     Pri   State           Dead Time   Address         Interface
1.1.1.1           1   FULL/BDR        00:00:36    10.39.1.1       GigabitEthernet0/0
3.3.3.3           1   FULL/DR         00:00:36    10.39.1.6       GigabitEthernet0/1
R-CORE#
```

## 33. R-CORE is the area border router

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
        SPF algorithm executed 4 times
        Area ranges are
        Number of LSA 5. Checksum Sum 0x02b82c
        Number of opaque link LSA 0. Checksum Sum 0x000000
        Number of DCbitless LSA 0
        Number of indication LSA 0
        Number of DoNotAge LSA 0
Flood list length 0
    Area 1
        Number of interfaces in this area is 1
        Area has no authentication
        SPF algorithm executed 2 times
        Area ranges are
        Number of LSA 9. Checksum Sum 0x04ed0a
        Number of opaque link LSA 0. Checksum Sum 0x000000
        Number of DCbitless LSA 0
        Number of indication LSA 0
        Number of DoNotAge LSA 0
        Flood list length 0

R-CORE#
```

## 34. R-HQ has an established BGP session

```
show ip bgp summary
BGP router identifier 1.1.1.1, local AS number 65039
BGP table version is 8, main routing table version 6
7 network entries using 924 bytes of memory
7 path entries using 364 bytes of memory
1/1 BGP path/bestpath attribute entries using 184 bytes of memory
2 BGP AS-PATH entries using 48 bytes of memory
0 BGP route-map cache entries using 0 bytes of memory
0 BGP filter-list cache entries using 0 bytes of memory
Bitfield cache entries: current 1 (at peak 1) using 32 bytes of memory
BGP using 1552 total bytes of memory
BGP activity 7/0 prefixes, 7/0 paths, scan interval 60 secs

Neighbor        V    AS MsgRcvd MsgSent   TblVer  InQ OutQ Up/Down  State/PfxRcd
203.0.113.1     4   100       9       8        8    0    0 00:06:45        4

R-HQ#
```

## 35. SW-HQ1 has all HQ VLANs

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
100  SERVERS                          active    Fa0/21, Fa0/22, Fa0/23
1002 fddi-default                     active    
1003 token-ring-default               active    
1004 fddinet-default                  active    
1005 trnet-default                    active    
SW-HQ1#
```

## 36. SW-HQ1 trunks are up

```
show interfaces trunk
Port        Mode         Encapsulation  Status        Native vlan
Gig0/1      on           802.1q         trunking      1
Gig0/2      on           802.1q         trunking      1

Port        Vlans allowed on trunk
Gig0/1      10,20,30,40,100
Gig0/2      10,20,30,40,100

Port        Vlans allowed and active in management domain
Gig0/1      10,20,30,40,100
Gig0/2      10,20,30,40,100

Port        Vlans in spanning tree forwarding state and not pruned
Gig0/1      10,20,30,40,100
Gig0/2      10,20,30,40,100

SW-HQ1#
```

## 37. SW-HQ2 has all HQ VLANs

```
show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Fa0/5, Fa0/6, Fa0/7, Fa0/8
                                                Fa0/9, Fa0/10, Fa0/11, Fa0/12
                                                Fa0/13, Fa0/14, Fa0/15, Fa0/16
                                                Fa0/17, Fa0/18, Fa0/19, Fa0/20
                                                Fa0/21, Fa0/22, Fa0/23, Fa0/24
                                                Gig0/1
10   LABORATORY                       active    
20   MEDICAL_RECORDS                  active    
30   ADMINISTRATION                   active    Fa0/1, Fa0/2
40   IT_MANAGEMENT                    active    Fa0/3, Fa0/4
100  SERVERS                          active    
1002 fddi-default                     active    
1003 token-ring-default               active    
1004 fddinet-default                  active    
1005 trnet-default                    active    
SW-HQ2#
```

## 38. SW-HQ2 trunks are up

```
show interfaces trunk
Port        Mode         Encapsulation  Status        Native vlan
Gig0/2      on           802.1q         trunking      1

Port        Vlans allowed on trunk
Gig0/2      10,20,30,40,100

Port        Vlans allowed and active in management domain
Gig0/2      10,20,30,40,100

Port        Vlans in spanning tree forwarding state and not pruned
Gig0/2      10,20,30,40,100

SW-HQ2#
```

## 39. Port security on SW-HQ1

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
SW-HQ1#
```

## 40. IT-PC1 logs in to R-HQ with SSH

```
ssh -l admin 10.39.0.225

Password: 

Authorized access only. Healthcare Information Exchange network.

R-HQ>show ip ssh
SSH Enabled - version 2.0
Authentication timeout: 120 secs; Authentication retries: 3
R-HQ>
```

## 41. Telnet to R-HQ is refused

```
telnet 10.39.0.225
Trying 10.39.0.225 ...Open

[Connection to 10.39.0.225 closed by foreign host]
C:\>
```
