# 02 — Physical infrastructure

![Physical topology — direct host cables](../diagrams/03-physical-overview.png)

Each of the eight hosts has two independent physical cables, one to a unique port on each ToR. See the [alternate engineering topology](../diagrams/05-physical-engineering.png).

## Host roles

R660 is a 1U server platform; R760 is a 2U platform. Both must be validated as their exact vSAN Ready Node configurations, not merely by model name. Dell Ready Nodes differ from VxRail: this reference uses ordinary VCF on certified hosts, not VxRail Manager workflows.

| Item | Management R660 | Workload R760 |
|---|---|---|
| Count | 4 | 4 |
| Hypervisor | ESXi BOM build | ESXi BOM build |
| Boot | Certified persistent boot device, e.g. mirrored BOSS if supported | Same approach |
| Data disks | Certified ESA NVMe or OSA devices | Certified ESA NVMe or OSA devices |
| Network | Two independent data uplinks minimum in this design | Same |
| Remote management | iDRAC dedicated OOB | iDRAC dedicated OOB |
| Power | Dual PSU, independent A/B feeds | Dual PSU, independent A/B feeds |

Eight servers occupy 12U before switches, cable management and other equipment. Do not derive rack power from PSU nameplate alone; use Dell sizing tools, facility circuit limits and measured load. Validate airflow direction, transceiver support, cable length, rack depth and weight. Record serial/service tags privately. Spread redundant NIC ports across physical adapters when possible; two ports on one adapter do not tolerate adapter failure.

## Network choice: double-sided vPC

Two core switches form one vPC domain; two ToRs form a second domain. Each pair has a dedicated peer-link (at least two compatible physical members in this design) and a separate routed peer-keepalive path. A double-sided vPC connects the two pairs using four physical links, one from each ToR to each core. The four links form one logical inter-pair port-channel; each physical chassis has two local member ports. Confirm support and topology restrictions for the actual Nexus models and NX-OS release. Alternative: routed point-to-point uplinks and ECMP, which require a different L3 design and do not extend VLANs by default.

Host uplinks remain independent trunk ports with vSphere teaming. Do not bundle the host links in LACP without explicitly configuring and validating the supported VCF/vDS LAG design. Do not build a cross-chassis LACP bundle on unrelated switches without vPC or another supported multichassis mechanism.

Use [cabling.csv](../examples/cabling.csv) and [NX-OS template](../examples/nexus-vpc.md). Example ports are placeholders. Core gateways are assumed redundant SVIs for routed VLANs; verify FHRP design, STP root placement, vPC consistency and upstream routing. Keep vSAN/vMotion local where practical. A single rack still has shared power, cooling and physical failure exposure; redundancy is not site disaster recovery.

## Acceptance before ESXi

Check both PSU feeds, iDRAC reachability, storage inventory, NIC MAC mapping, optics and interface counters. Test each link and verify LACP members, vPC consistency, peer-link and keepalive. Confirm all allowed VLANs and effective MTU on every path; ensure surviving links have enough bandwidth for failover.
