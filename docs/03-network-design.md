# 03 — vSphere network design

A physical NIC (vmnic) is an uplink from ESXi to a physical switch. A VMkernel adapter (vmk) is an ESXi IP interface used by host services. A guest vNIC attaches to a port group or NSX segment. A standard vSwitch (vSS) is configured per host; a distributed switch (vDS) is configured centrally by vCenter and implemented on participating hosts. A distributed port group defines VLAN, security and teaming settings; NSX segments provide logical connectivity.

## Example VLAN plan

See [vlans.csv](../examples/vlans.csv). All values are illustrative. Separate management and workload vSAN/vMotion networks; management appliances and host management use the same example routed management VLAN. Actual VCF workbook constraints may require changes.

| VLAN | Purpose | Subnet | MTU target |
|---|---|---|---:|
| 100 | ESXi/appliance management | 10.52.100.0/24 | 1500 |
| 110 | Management vMotion | 10.52.110.0/24 | 9000 |
| 120 | Management vSAN | 10.52.120.0/24 | 9000 |
| 130 | Management host TEP | 10.52.130.0/24 | 9000 |
| 210 | Workload vMotion | 10.52.210.0/24 | 9000 |
| 220 | Workload vSAN | 10.52.220.0/24 | 9000 |
| 230 | Workload host TEP | 10.52.230.0/24 | 9000 |
| 240 | Edge TEP | 10.52.240.0/24 | 9000 |
| 251/252 | Edge external uplinks A/B | 10.52.251.0/24, 10.52.252.0/24 | design-dependent |
| 300 | Example VLAN-backed guest network | 10.53.30.0/24 | 1500 |
| 99 | iDRAC/OOB | 10.52.99.0/24 | 1500 |

For TEPs, use the supported static pool or DHCP method for the selected workflow; size for number of TEPs per host and Edge, growth and reserved addresses. If TEP VLANs differ, route between them and verify MTU. vSAN and vMotion within each cluster can be L2-only; do not create unnecessary default gateways on VMkernel adapters. DNS and NTP must be reachable from management networks. Do not use an arbitrary VLAN tag for initial ESXi management: configure the DCUI VLAN to match the switch trunk. Use the Cloud Builder workbook for final vDS/uplink design.

## Teaming vs LACP

Route based on originating virtual port or another supported policy distributes ports across independent uplinks. Load-based teaming on vDS can move traffic based on uplink load. Active/standby is useful for deterministic paths when supported. A single flow does not automatically obtain the sum of all physical link rates. Use NIOC where supported to prioritize management and storage traffic during contention. A vDS LAG requires explicit end-to-end LACP coordination; the example does not use one.

## Jumbo frames

Set the vDS, VMkernel and physical path consistently. Switch system/interface MTU semantics vary by model; a switch allowance such as 9216 may be needed for 9000-byte IP packets. NSX Geneve adds encapsulation overhead; validate supported minimum and chosen transport MTU end-to-end. Test with IPv4 DF:

```bash
esxcli network ip interface list
esxcli network ip interface ipv4 get
esxcli network ip netstack list
vmkping -I vmkX -d -s 8972 PEER_IP
# For dedicated vMotion stack, when applicable:
vmkping -I vmkX -S vmotion -d -s 8972 PEER_IP
```

Replace vmkX after checking service tags. 8972 + 28 bytes IPv4/ICMP = 9000. A successful ordinary ping does not prove jumbo frames work. Test across ToRs and after planned link failover.

## Packet path

A VLAN-backed guest: VM vNIC → vDS port → vmnic → ToR trunk → destination switch/host or routed gateway. NSX overlay traffic additionally crosses a local transport node and Geneve tunnel between TEPs. Management and vSAN traffic does not ordinarily traverse an NSX Edge just to reach another host in its own VLAN.
