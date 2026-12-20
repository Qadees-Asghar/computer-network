# Addressing, VLAN and port tables

X = 39, block 10.39.0.0/16, enterprise AS 65039, application TCP port 5039

## VLSM plan

| LAN | VLAN | Hosts | With growth | Network | Mask | First usable | Last usable | Broadcast | Gateway |
|---|---|---|---|---|---|---|---|---|---|
| Medical Records | 20 | 100 | 120 | 10.39.0.0/25 | 255.255.255.128 | 10.39.0.1 | 10.39.0.126 | 10.39.0.127 | 10.39.0.1 |
| Pharmacy | 70 | 40 | 48 | 10.39.0.128/26 | 255.255.255.192 | 10.39.0.129 | 10.39.0.190 | 10.39.0.191 | 10.39.0.129 |
| Diagnostic Laboratory | 10 | 25 | 30 | 10.39.0.192/27 | 255.255.255.224 | 10.39.0.193 | 10.39.0.222 | 10.39.0.223 | 10.39.0.193 |
| Regional Healthcare Branch | 60 | 20 | 24 | 10.39.0.224/27 | 255.255.255.224 | 10.39.0.225 | 10.39.0.254 | 10.39.0.255 | 10.39.0.225 |
| Hospital Administration | 30 | 15 | 18 | 10.39.1.0/27 | 255.255.255.224 | 10.39.1.1 | 10.39.1.30 | 10.39.1.31 | 10.39.1.1 |
| IT Management | 40 | 10 | 12 | 10.39.1.32/28 | 255.255.255.240 | 10.39.1.33 | 10.39.1.46 | 10.39.1.47 | 10.39.1.33 |
| Servers | 100 | 10 | 12 | 10.39.1.48/28 | 255.255.255.240 | 10.39.1.49 | 10.39.1.62 | 10.39.1.63 | 10.39.1.49 |
| R-HQ to R-CORE | - | - | - | 10.39.1.64/30 | 255.255.255.252 | 10.39.1.65 | 10.39.1.66 | 10.39.1.67 | - |
| R-CORE to R-BRANCH | - | - | - | 10.39.1.68/30 | 255.255.255.252 | 10.39.1.69 | 10.39.1.70 | 10.39.1.71 | - |
| R-CORE to R-BRANCH (backup) | - | - | - | 10.39.1.72/30 | 255.255.255.252 | 10.39.1.73 | 10.39.1.74 | 10.39.1.75 | - |
| R-HQ to ISP (fixed by guidelines) | - | - | - | 203.0.113.0/30 | 255.255.255.252 | 203.0.113.1 | 203.0.113.2 | 203.0.113.3 | - |
| ISP Internet LAN (fixed by guidelines) | - | - | - | 198.51.100.0/24 | 255.255.255.0 | 198.51.100.1 | 198.51.100.254 | 198.51.100.255 | - |

## Router interfaces

| Device | Interface | Address |
|---|---|---|
| R-ISP | GigabitEthernet0/0 | 203.0.113.1 / 255.255.255.252 |
| R-ISP | GigabitEthernet0/1 | 198.51.100.1 / 255.255.255.0 |
| R-HQ | GigabitEthernet0/0.10 | 10.39.0.193 / 255.255.255.224 |
| R-HQ | GigabitEthernet0/0.20 | 10.39.0.1 / 255.255.255.128 |
| R-HQ | GigabitEthernet0/0.30 | 10.39.1.1 / 255.255.255.224 |
| R-HQ | GigabitEthernet0/0.40 | 10.39.1.33 / 255.255.255.240 |
| R-HQ | GigabitEthernet0/0.70 | 10.39.0.129 / 255.255.255.192 |
| R-HQ | GigabitEthernet0/0.100 | 10.39.1.49 / 255.255.255.240 |
| R-HQ | GigabitEthernet0/1 | 203.0.113.2 / 255.255.255.252 |
| R-HQ | GigabitEthernet0/2 | 10.39.1.65 / 255.255.255.252 |
| R-CORE | GigabitEthernet0/0 | 10.39.1.66 / 255.255.255.252 |
| R-CORE | GigabitEthernet0/1 | 10.39.1.69 / 255.255.255.252 |
| R-CORE | GigabitEthernet0/2 | 10.39.1.73 / 255.255.255.252 |
| R-BRANCH | GigabitEthernet0/0 | 10.39.1.70 / 255.255.255.252 |
| R-BRANCH | GigabitEthernet0/1 | 10.39.0.225 / 255.255.255.224 |
| R-BRANCH | GigabitEthernet0/2 | 10.39.1.74 / 255.255.255.252 |

## End devices and switch ports

| Device | Switch | Port | VLAN | Address |
|---|---|---|---|---|
| LAB-PC1 | SW-HQ-1 | FastEthernet0/1 | 10 | 10.39.0.203 |
| LAB-PC2 | SW-HQ-1 | FastEthernet0/2 | 10 | 10.39.0.204 |
| RECORDS-PC1 | SW-HQ-1 | FastEthernet0/3 | 20 | 10.39.0.11 |
| RECORDS-PC2 | SW-HQ-1 | FastEthernet0/4 | 20 | 10.39.0.12 |
| ADMIN-PC1 | SW-HQ-2 | FastEthernet0/1 | 30 | 10.39.1.11 |
| ADMIN-PC2 | SW-HQ-2 | FastEthernet0/2 | 30 | 10.39.1.12 |
| IT-PC1 | SW-HQ-2 | FastEthernet0/3 | 40 | 10.39.1.43 |
| IT-PC2 | SW-HQ-2 | FastEthernet0/4 | 40 | 10.39.1.44 |
| PHARMACY-PC1 | SW-HQ-2 | FastEthernet0/5 | 70 | 10.39.0.139 |
| PHARMACY-PC2 | SW-HQ-2 | FastEthernet0/6 | 70 | 10.39.0.140 |
| WEB-SERVER | SW-HQ-1 | FastEthernet0/21 | 100 | 10.39.1.51 |
| DNS-SERVER | SW-HQ-1 | FastEthernet0/22 | 100 | 10.39.1.50 |
| APP-SERVER | SW-HQ-1 | FastEthernet0/23 | 100 | 10.39.1.52 |
| BRANCH-PC1 | SW-BRANCH | FastEthernet0/1 | 60 | DHCP from DHCP-SERVER |
| BRANCH-PC2 | SW-BRANCH | FastEthernet0/2 | 60 | DHCP from DHCP-SERVER |
| DHCP-SERVER | SW-BRANCH | FastEthernet0/24 | 60 | 10.39.0.226 |
| ISP-WEB | R-ISP router | GigabitEthernet0/1 | - | 198.51.100.10 |

## Cabling

| From | Port | To | Port | Role |
|---|---|---|---|---|
| R-ISP | GigabitEthernet0/0 | R-HQ | GigabitEthernet0/1 | eBGP |
| R-HQ | GigabitEthernet0/2 | R-CORE | GigabitEthernet0/0 | OSPF area 0 |
| R-CORE | GigabitEthernet0/1 | R-BRANCH | GigabitEthernet0/0 | OSPF area 1 |
| R-CORE | GigabitEthernet0/2 | R-BRANCH | GigabitEthernet0/2 | OSPF area 1 |
| R-HQ | GigabitEthernet0/0 | SW-HQ-1 | GigabitEthernet0/1 | 802.1Q trunk |
| SW-HQ-1 | GigabitEthernet0/2 | SW-HQ-2 | GigabitEthernet0/2 | 802.1Q trunk |
| R-BRANCH | GigabitEthernet0/1 | SW-BRANCH | GigabitEthernet0/1 | Access VLAN 60 |
| R-ISP | GigabitEthernet0/1 | ISP-WEB | FastEthernet0 | Internet LAN |
