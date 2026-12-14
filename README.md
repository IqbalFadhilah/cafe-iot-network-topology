# Cafe IoT Network Topology

An academic network design project built in **Cisco Packet Tracer** for the Computer Networks course at Universitas Pendidikan Indonesia (2023).

> This is a simulation, not a deployed network. It was built to practise VLAN segmentation, VLSM addressing, dynamic routing, and access control on a realistic multi-floor scenario.

## Overview

The design simulates a three-floor cafe with seven functional areas. Each area sits in its own VLAN with a VLSM-allocated subnet, traffic between VLANs is routed with router-on-a-stick, the three floor routers exchange routes over EIGRP, and extended ACLs restrict ICMP traffic from guest-facing segments toward internal ones.

![Overall topology](docs/topologi-keseluruhan.png)

## Team

| Member | Responsibility |
| --- | --- |
| Muhammad Iqbal Fadhilah | Network core: VLAN plan, VLSM addressing, inter-VLAN routing, DHCP/DNS, EIGRP, ACL |
| Daffa Fakhry Anshori | Web server |
| Franklin Impianro Turnip | Web server / IoT |
| Legi Kuswandi | IoT devices |

The web server and IoT parts are included for completeness; the network configuration was the focus of this work.

## VLAN and addressing plan

| Area | VLAN | Network | Gateway | Subnet mask |
| --- | --- | --- | --- | --- |
| Cashier | 10 | 192.168.10.0/29 | 192.168.10.1 | 255.255.255.248 |
| Public area | 20 | 192.168.20.0/27 | 192.168.20.1 | 255.255.255.224 |
| Server room | 30 | 192.168.30.0/29 | 192.168.30.1 | 255.255.255.248 |
| Internet cafe | 40 | 192.168.40.0/27 | 192.168.40.1 | 255.255.255.224 |
| Manager room | 50 | 192.168.50.0/30 | 192.168.50.1 | 255.255.255.252 |
| Meeting room 1 | 60 | 192.168.60.0/28 | 192.168.60.1 | 255.255.255.240 |
| Meeting room 2 | 70 | 192.168.70.0/28 | 192.168.70.1 | 255.255.255.240 |

Subnets were sized with VLSM according to the number of hosts in each room, so the public and internet cafe areas get larger blocks than the manager room.

### Serial links between floor routers

| Link | Network | Addresses |
| --- | --- | --- |
| Router LT1 – LT3 | 130.0.0.8/30 | LT1 130.0.0.10, LT3 130.0.0.9 |
| Router LT1 – LT2 | 130.0.0.0/30 | LT1 130.0.0.1, LT2 130.0.0.2 |
| Router LT2 – LT3 | 130.0.0.4/30 | LT2 130.0.0.5, LT3 130.0.0.6 |

## Configuration highlights

**Inter-VLAN routing** — each floor router uses 802.1Q subinterfaces, one per VLAN:

```text
Router(config)#int fa4/0.10
Router(config-subif)#encap dot1q 10
Router(config-subif)#ip add 192.168.10.1 255.255.255.248
```

**DHCP and DNS** — a pool per VLAN, with the server room DNS server handed out to clients:

```text
Router(config)#ip dhcp pool kasir
Router(dhcp-config)#net 192.168.10.0 255.255.255.248
Router(dhcp-config)#default-router 192.168.10.1
Router(dhcp-config)#dns-server 192.168.30.2
```

**EIGRP** — all floor routers run EIGRP AS 10 and advertise their connected VLANs and serial links:

```text
Router(config)#router eigrp 10
Router(config-router)#net 192.168.10.0
Router(config-router)#net 192.168.20.0
Router(config-router)#net 192.168.30.0
Router(config-router)#net 130.0.0.0
```

**Extended ACL** — guest-facing segments cannot reach internal segments with ICMP, while other traffic still passes:

```text
Router(config)#ip access-list extended lt1_kasir
Router(config-ext-nacl)#deny icmp 192.168.10.0 0.0.0.7 192.168.20.0 0.0.0.31
Router(config-ext-nacl)#deny icmp 192.168.10.0 0.0.0.7 192.168.60.0 0.0.0.15
Router(config-ext-nacl)#permit ip any any
```

The ACL was verified from a cashier PC: pings to the public area and meeting rooms return `Destination host unreachable`, as shown in [acl-ping-test.png](docs/acl-ping-test.png).

## Web server and IoT

The scenario also includes a web server (cashier, manager, internet cafe operator, customer ordering with Wi-Fi vouchers) and IoT devices (coffee machines, server-room AC, fire alarm, meeting-room RFID) driven by SBC scripts. These were built by other team members and live in `WebServer/` and `iot/`.

## Repository structure

```text
core/       Packet Tracer topologies (final: TUBES_FIX_2.pkt) and progress notes
iot/        SBC scripts and IoT topologies
WebServer/  Cafe web pages
docs/       Topology diagrams, ACL test, and the full report
```

## Running it

1. Open `core/TUBES_FIX_2.pkt` in Cisco Packet Tracer (8.x).
2. Give the simulation a moment to converge EIGRP.
3. Test connectivity from a PC in one VLAN to another, and confirm the blocked ICMP paths.

## Report

Full write-up (Indonesian): [docs/laporan-tugas-besar.pdf](docs/laporan-tugas-besar.pdf)
