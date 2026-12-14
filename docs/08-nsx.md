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

## Security exercise

Create application groups for web and database VMs. Add a rule permitting web group to DB group on TCP 5432 only, retain required DNS/NTP and management flows, and verify policy order with logging for selected rules. Stage deny rules in a test scope; do not activate a global default deny before checking management and dependency traffic. Test allowed/denied traffic and NSX Traceflow. DFW does not replace guest patching or perimeter policy.
