# 08 — NSX networking and security

![Packet path](../diagrams/07-nsx-packet-path.png)

## Vocabulary

- Underlay: physical IP/VLAN connectivity supplied by Cisco Nexus.
- Overlay: logical network carried in Geneve encapsulation (UDP 6081 between TEPs).
- TEP: tunnel endpoint IP on a host or Edge transport node.
- Transport node: ESXi host or NSX Edge participating in the NSX data plane.
- Transport zone: defines scope of segment availability (overlay or VLAN).
- Uplink profile: defines uplinks, teaming, transport VLAN and MTU-related design.
- Segment: logical L2 network where VM interfaces attach.
- Tier-1: application/tenant logical router; distributed routing and optional centralized services.
- Tier-0: connects logical networks to external routing; often BGP with physical routers.
- Edge node/cluster: provides centralized services and north-south connectivity; plan redundancy, sizing, placement and failure domains.
- DFW: distributed firewall enforced close to workload interfaces; supports east-west microsegmentation.
- Gateway firewall: centralized policy at applicable gateways.

## East-west flow

VM A on R760-01 sends to VM B on R760-02 in the same overlay segment. Source host applies relevant policy, encapsulates the original frame in Geneve, sends via source TEP through Nexus underlay to destination TEP. Destination host decapsulates and delivers to VM B. Same-host forwarding need not leave the server. Inter-subnet traffic can use distributed routing without an Edge hairpin when no centralized service is required.

## North-south flow

VM → distributed Tier-1/Tier-0 routing as designed → Edge service router → Edge external VLAN → Nexus routed interface → upstream network. The return route must exist in the external routing domain. An Edge TEP network is distinct from its external uplink VLANs. BGP establishes route exchange; NAT is address translation, not a replacement for routing. Stateful services constrain supported HA modes and asymmetric paths.

## Example deployment exercise

Plan two Edge nodes on different workload hosts (subject to supported placement). Reserve management IPs, Edge TEP IPs and separate uplink VLANs 251/252. Establish reachability to host TEPs. Deploy via approved workflow, configure Edge cluster and Tier-0 using a supported HA mode. Peer with redundant core routing endpoints, use approved ASNs and explicit prefix filters; advertise only authorized prefixes. Connect Tier-1 and create overlay segment 172.20.10.0/24 with gateway .1. Connect a test VM. Validate BGP state, learned/advertised routes, return routing, MTU and Edge failover. Never blindly redistribute all connected networks into the core.

## Edge physical and logical topology

![Edge networking topology](../diagrams/13-nsx-edge-network-topology.png)

In this example two Edge VMs are placed on different R760 workload hosts (verify supported placement and sizing for the chosen VCF 5.2.x release). Their virtual NICs use approved vDS port groups, which reach the Nexus fabric through the host NICs. Each physical host retains its independent connections to both ToRs; BGP is a logical adjacency, not separate physical cabling from the VM.

| Network | VLAN | Subnet | Example addresses |
|---|---:|---|---|
| Edge management | 100 | 10.52.100.0/24 | Edge-01 .22; Edge-02 .23 |
| ESXi host TEP | 230 | 10.52.230.0/24 | Host TEPs .50–.53; gateway .1 |
| Edge TEP | 240 | 10.52.240.0/24 | Edge TEPs .50–.51; gateway .1 |
| External A | 251 | 10.52.251.0/24 | Core A .1; Edges .11/.12 |
| External B | 252 | 10.52.252.0/24 | Core B .1; Edges .11/.12 |

Use routed connectivity between the separate host and Edge TEP VLANs and validate Geneve UDP 6081 and the planned 9000-byte IP MTU across all relevant paths (including SVI MTU and encapsulation overhead). The example uses one TEP per node for clarity; the actual Edge uplink/TEP design and number of interfaces must match the supported VCF workflow. See [Broadcom: Edge TEP networking options](https://knowledge.broadcom.com/external/article/317168/edge-tep-networking-options-vmware-nsx.html) and [separate VLAN troubleshooting](https://knowledge.broadcom.com/external/article/388345/nsx-edge-tunnels-down-in-a-collapsed-clu.html).

Both Edge service-router instances of a single illustrative active/active Tier-0 peer with both cores (four eBGP sessions total; example Edge AS 65010 and core AS 65000). The left core provides an external interface in VLAN 251 and the right core in VLAN 252. Configure approved routing and prefix filters, redundant underlay gateway implementation, upstream reachability and ECMP as appropriate. Validate supported HA mode and stateful service requirements before implementation. The diagram does not show separate iDRAC, management cluster or peer-keepalive networks.

## Security exercise

Create application groups for web and database VMs. Add a rule permitting web group to DB group on TCP 5432 only, retain required DNS/NTP and management flows, and verify policy order with logging for selected rules. Stage deny rules in a test scope; do not activate a global default deny before checking management and dependency traffic. Test allowed/denied traffic and NSX Traceflow. DFW does not replace guest patching or perimeter policy.
