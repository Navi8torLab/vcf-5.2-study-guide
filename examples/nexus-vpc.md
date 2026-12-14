# Nexus configuration reference — double-sided vPC

**Illustrative fragments only. Not a paste-ready four-switch configuration.** Exact NX-OS syntax, ports, supported speeds/MTU, existing VLANs, management VRF, STP, FHRP and vPC topology must be reviewed. Establish OOB console and backups before changes. Do not apply to existing fabric without a reviewed migration plan.

Each pair uses a distinct vPC domain (core 10, ToR 20), a two-member peer-link and an independent reachable keepalive network. Example keepalive addresses: core A/B 192.0.2.11/12; ToR A/B 192.0.2.21/22 (documentation IPs; replace). Configure management addresses and routing separately. Each side of a pair uses reciprocal source/destination. Enable required features where supported.

```text
feature lacp
feature vpc
vpc domain 20
  peer-keepalive destination 192.0.2.22 source 192.0.2.21 vrf management
```

Example ToR A above. ToR B reverses addresses; core pair uses domain 10 and its own addresses. Verify keepalive before peer-link activation. Create all required VLANs on both pairs; omit OOB VLAN from data trunk. For each chassis:

```text
vlan 100,110,120,130,210,220,230,240,251,252,300
interface port-channel1
  description LOCAL-VPC-PEER-LINK
  switchport
  switchport mode trunk
  switchport trunk allowed vlan 100,110,120,130,210,220,230,240,251,252,300
  spanning-tree port type network
  vpc peer-link
  no shutdown
interface ethernet1/49-50
  channel-group 1 mode active
  no shutdown
```

Verify physical members' switchport mode and compatibility before channel grouping; some releases require explicit member settings. Example ports only; core model may use other numbers. Peer-link VLAN allowance must match design. Configure both ends consistently.

## Inter-pair link (all four switches)

Each switch uses its two local links to the other pair (matrix below). Configure the same local vPC ID on both peers; example 100 on each pair. Use a normal switch-to-switch trunk, not edge port type. Set STP and gateway redundancy according to reviewed topology.

```text
interface port-channel100
  description CORE-TOR-DOUBLE-SIDED-VPC
  switchport
  switchport mode trunk
  switchport trunk allowed vlan 100,110,120,130,210,220,230,240,251,252,300
  vpc 100
  no shutdown
interface ethernet1/51-52
  channel-group 100 mode active
  no shutdown
```

## Server ports (ToRs only)

Example for management host R660-01, same interface number on each ToR. No channel-group or vPC on server ports. Explicitly tag management VLAN on ESXi. Native VLAN policy must match environment and avoid unexpected untagged traffic.

```text
interface ethernet1/1
  description R660-01-INDEPENDENT-ESXI-UPLINK
  switchport
  switchport mode trunk
  switchport trunk allowed vlan 100,110,120,130
  spanning-tree port type edge trunk
  no shutdown
```

Repeat 1/2–4 for R660 and 1/5–8 for R760 using appropriate allowed VLANs: 100,210,220,230 and, if hosting Edge or VLAN-backed VMs, 240,251,252,300 as required. Host uplinks may need additional approved VLANs. Configure MTU on all applicable interfaces/port-channels and global QoS as required by model (consult exact platform documentation); validate actual path with DF ping. Core SVI/FHRP and BGP configuration deliberately omitted until actual gateway/ASN/upstream information is supplied. Use separate OOB switches or approved dedicated management fabric for iDRAC.

## Verify and rollback

`show vpc brief`, `show port-channel summary`, `show lacp neighbor`, `show vpc consistency-parameters global`, `show interface trunk`, `show spanning-tree vlan 100`. Verify both pairs and all four member links before enabling server trunks. Confirm expected traffic and failover in maintenance window. Save approved config only after validation. Rollback via reviewed previous configuration and console access, not an indiscriminate feature removal.
