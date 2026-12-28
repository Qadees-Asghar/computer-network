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
| Radiology | 50 | 10 | 12 | 10.39.1.64/28 | 255.255.255.240 | 10.39.1.65 | 10.39.1.78 | 10.39.1.79 | 10.39.1.65 |
| Blood Bank | 80 | 10 | 12 | 10.39.1.80/28 | 255.255.255.240 | 10.39.1.81 | 10.39.1.94 | 10.39.1.95 | 10.39.1.81 |
| Emergency Clinic | 90 | 10 | 12 | 10.39.1.96/28 | 255.255.255.240 | 10.39.1.97 | 10.39.1.110 | 10.39.1.111 | 10.39.1.97 |
| R-HQ to R-CORE | - | - | - | 10.39.1.112/30 | 255.255.255.252 | 10.39.1.113 | 10.39.1.114 | 10.39.1.115 | - |
| R-HQ-2 to R-CORE-2 | - | - | - | 10.39.1.116/30 | 255.255.255.252 | 10.39.1.117 | 10.39.1.118 | 10.39.1.119 | - |
| R-CORE to R-CORE-2 | - | - | - | 10.39.1.120/30 | 255.255.255.252 | 10.39.1.121 | 10.39.1.122 | 10.39.1.123 | - |
| R-CORE to R-BRANCH | - | - | - | 10.39.1.124/30 | 255.255.255.252 | 10.39.1.125 | 10.39.1.126 | 10.39.1.127 | - |
| R-CORE-2 to R-CLINIC | - | - | - | 10.39.1.128/30 | 255.255.255.252 | 10.39.1.129 | 10.39.1.130 | 10.39.1.131 | - |
| R-BRANCH to R-CLINIC | - | - | - | 10.39.1.132/30 | 255.255.255.252 | 10.39.1.133 | 10.39.1.134 | 10.39.1.135 | - |
| R-HQ to ISP (fixed by guidelines) | - | - | - | 203.0.113.0/30 | 255.255.255.252 | 203.0.113.1 | 203.0.113.2 | 203.0.113.3 | - |
| ISP Internet LAN (fixed by guidelines) | - | - | - | 198.51.100.0/24 | 255.255.255.0 | 198.51.100.1 | 198.51.100.254 | 198.51.100.255 | - |

HQ VLAN gateways use HSRP: the gateway address is the virtual address. R-HQ has the last usable address of each HQ subnet (priority 110, active) and R-HQ-2 the one before it (standby).

## Router interfaces

| Device | Interface | Address |
|---|---|---|
| R-ISP | GigabitEthernet0/0 | 203.0.113.1 / 255.255.255.252 |
| R-ISP | GigabitEthernet0/1 | 198.51.100.1 / 255.255.255.0 |
| R-HQ | GigabitEthernet0/0.10 | 10.39.0.222 / 255.255.255.224 |
| R-HQ | GigabitEthernet0/0.20 | 10.39.0.126 / 255.255.255.128 |
| R-HQ | GigabitEthernet0/0.30 | 10.39.1.30 / 255.255.255.224 |
| R-HQ | GigabitEthernet0/0.40 | 10.39.1.46 / 255.255.255.240 |
| R-HQ | GigabitEthernet0/0.50 | 10.39.1.78 / 255.255.255.240 |
| R-HQ | GigabitEthernet0/0.70 | 10.39.0.190 / 255.255.255.192 |
| R-HQ | GigabitEthernet0/0.80 | 10.39.1.94 / 255.255.255.240 |
| R-HQ | GigabitEthernet0/0.100 | 10.39.1.62 / 255.255.255.240 |
| R-HQ | GigabitEthernet0/1 | 203.0.113.2 / 255.255.255.252 |
| R-HQ | GigabitEthernet0/2 | 10.39.1.113 / 255.255.255.252 |
| R-HQ-2 | GigabitEthernet0/0.10 | 10.39.0.221 / 255.255.255.224 |
| R-HQ-2 | GigabitEthernet0/0.20 | 10.39.0.125 / 255.255.255.128 |
| R-HQ-2 | GigabitEthernet0/0.30 | 10.39.1.29 / 255.255.255.224 |
| R-HQ-2 | GigabitEthernet0/0.40 | 10.39.1.45 / 255.255.255.240 |
| R-HQ-2 | GigabitEthernet0/0.50 | 10.39.1.77 / 255.255.255.240 |
| R-HQ-2 | GigabitEthernet0/0.70 | 10.39.0.189 / 255.255.255.192 |
| R-HQ-2 | GigabitEthernet0/0.80 | 10.39.1.93 / 255.255.255.240 |
| R-HQ-2 | GigabitEthernet0/0.100 | 10.39.1.61 / 255.255.255.240 |
| R-HQ-2 | GigabitEthernet0/1 | 10.39.1.117 / 255.255.255.252 |
| R-CORE | GigabitEthernet0/0 | 10.39.1.114 / 255.255.255.252 |
| R-CORE | GigabitEthernet0/2 | 10.39.1.121 / 255.255.255.252 |
| R-CORE | GigabitEthernet0/1 | 10.39.1.125 / 255.255.255.252 |
| R-CORE-2 | GigabitEthernet0/0 | 10.39.1.118 / 255.255.255.252 |
| R-CORE-2 | GigabitEthernet0/2 | 10.39.1.122 / 255.255.255.252 |
| R-CORE-2 | GigabitEthernet0/1 | 10.39.1.129 / 255.255.255.252 |
| R-BRANCH | GigabitEthernet0/0 | 10.39.1.126 / 255.255.255.252 |
| R-BRANCH | GigabitEthernet0/2 | 10.39.1.133 / 255.255.255.252 |
| R-BRANCH | GigabitEthernet0/1 | 10.39.0.225 / 255.255.255.224 |
| R-CLINIC | GigabitEthernet0/0 | 10.39.1.130 / 255.255.255.252 |
| R-CLINIC | GigabitEthernet0/2 | 10.39.1.134 / 255.255.255.252 |
| R-CLINIC | GigabitEthernet0/1 | 10.39.1.97 / 255.255.255.240 |

## End devices and switch ports

| Device | Switch | Port | VLAN | Address |
|---|---|---|---|---|
| LAB-PC1 | SW-HQ-1 | FastEthernet0/1 | 10 | 10.39.0.203 |
| LAB-PC2 | SW-HQ-1 | FastEthernet0/2 | 10 | 10.39.0.204 |
| LAB-PC3 | SW-HQ-1 | FastEthernet0/3 | 10 | 10.39.0.202 |
| RECORDS-PC1 | SW-HQ-1 | FastEthernet0/4 | 20 | 10.39.0.11 |
| RECORDS-PC2 | SW-HQ-1 | FastEthernet0/5 | 20 | 10.39.0.12 |
| RECORDS-PC3 | SW-HQ-1 | FastEthernet0/6 | 20 | 10.39.0.10 |
| RECORDS-PRINTER | SW-HQ-1 | FastEthernet0/7 | 20 | 10.39.0.20 |
| ADMIN-PC1 | SW-HQ-2 | FastEthernet0/1 | 30 | 10.39.1.11 |
| ADMIN-PC2 | SW-HQ-2 | FastEthernet0/2 | 30 | 10.39.1.12 |
| ADMIN-PC3 | SW-HQ-2 | FastEthernet0/3 | 30 | 10.39.1.10 |
| IT-PC1 | SW-HQ-2 | FastEthernet0/4 | 40 | 10.39.1.43 |
| IT-PC2 | SW-HQ-2 | FastEthernet0/5 | 40 | 10.39.1.44 |
| IT-PC3 | SW-HQ-2 | FastEthernet0/6 | 40 | 10.39.1.42 |
| PHARMACY-PC1 | SW-HQ-2 | FastEthernet0/7 | 70 | 10.39.0.139 |
| PHARMACY-PC2 | SW-HQ-2 | FastEthernet0/8 | 70 | 10.39.0.140 |
| PHARMACY-PC3 | SW-HQ-2 | FastEthernet0/9 | 70 | 10.39.0.138 |
| RADIOLOGY-PC1 | SW-HQ-3 | FastEthernet0/1 | 50 | 10.39.1.75 |
| RADIOLOGY-PC2 | SW-HQ-3 | FastEthernet0/2 | 50 | 10.39.1.76 |
| RADIOLOGY-PC3 | SW-HQ-3 | FastEthernet0/3 | 50 | 10.39.1.74 |
| BLOODBANK-PC1 | SW-HQ-3 | FastEthernet0/4 | 80 | 10.39.1.91 |
| BLOODBANK-PC2 | SW-HQ-3 | FastEthernet0/5 | 80 | 10.39.1.92 |
| BLOODBANK-PC3 | SW-HQ-3 | FastEthernet0/6 | 80 | 10.39.1.90 |
| WEB-SERVER | SW-HQ-1 | FastEthernet0/21 | 100 | 10.39.1.51 |
| DNS-SERVER | SW-HQ-1 | FastEthernet0/22 | 100 | 10.39.1.50 |
| APP-SERVER | SW-HQ-1 | FastEthernet0/23 | 100 | 10.39.1.52 |
| BRANCH-PC1 | SW-BRANCH | FastEthernet0/1 | 60 | DHCP from DHCP-SERVER |
| BRANCH-PC2 | SW-BRANCH | FastEthernet0/2 | 60 | DHCP from DHCP-SERVER |
| BRANCH-PC3 | SW-BRANCH | FastEthernet0/3 | 60 | DHCP from DHCP-SERVER |
| BRANCH-PRINTER | SW-BRANCH | FastEthernet0/4 | 60 | 10.39.0.229 |
| DHCP-SERVER | SW-BRANCH | FastEthernet0/24 | 60 | 10.39.0.226 |
| CLINIC-PC1 | SW-CLINIC | FastEthernet0/1 | 90 | 10.39.1.107 |
| CLINIC-PC2 | SW-CLINIC | FastEthernet0/2 | 90 | 10.39.1.108 |
| CLINIC-PC3 | SW-CLINIC | FastEthernet0/3 | 90 | 10.39.1.106 |
| ISP-WEB | R-ISP router | GigabitEthernet0/1 | - | 198.51.100.10 |

## Cabling

| From | Port | To | Port | Role |
|---|---|---|---|---|
| R-ISP | GigabitEthernet0/0 | R-HQ | GigabitEthernet0/1 | eBGP |
| R-ISP | GigabitEthernet0/1 | ISP-WEB | FastEthernet0 | Internet LAN |
| R-HQ | GigabitEthernet0/2 | R-CORE | GigabitEthernet0/0 | OSPF area 0 |
| R-HQ-2 | GigabitEthernet0/1 | R-CORE-2 | GigabitEthernet0/0 | OSPF area 0 |
| R-CORE | GigabitEthernet0/2 | R-CORE-2 | GigabitEthernet0/2 | OSPF area 0 |
| R-CORE | GigabitEthernet0/1 | R-BRANCH | GigabitEthernet0/0 | OSPF area 1 |
| R-CORE-2 | GigabitEthernet0/1 | R-CLINIC | GigabitEthernet0/0 | OSPF area 1 |
| R-BRANCH | GigabitEthernet0/2 | R-CLINIC | GigabitEthernet0/2 | OSPF area 1 |
| R-HQ | GigabitEthernet0/0 | SW-HQ-1 | GigabitEthernet0/1 | 802.1Q trunk |
| R-HQ-2 | GigabitEthernet0/0 | SW-HQ-2 | GigabitEthernet0/1 | 802.1Q trunk |
| SW-HQ-1 | GigabitEthernet0/2 | SW-HQ-2 | GigabitEthernet0/2 | 802.1Q trunk |
| SW-HQ-1 | FastEthernet0/24 | SW-HQ-3 | GigabitEthernet0/1 | 802.1Q trunk |
| SW-HQ-2 | FastEthernet0/24 | SW-HQ-3 | GigabitEthernet0/2 | 802.1Q trunk |
| R-BRANCH | GigabitEthernet0/1 | SW-BRANCH | GigabitEthernet0/1 | Access VLAN 60 |
| R-CLINIC | GigabitEthernet0/1 | SW-CLINIC | GigabitEthernet0/1 | Access VLAN 90 |
