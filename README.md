# VMware vSphere 8 & Cloud Foundation 5.2

A practical study guide and greenfield deployment reference for an eight-host Dell vSAN Ready Node private cloud, with Cisco Nexus networking. Target: infrastructure, virtualization, platform and DevOps engineers.

![Physical overview](diagrams/03-physical-overview.png)

> **Design status:** educational reference, not an approved low-level design. Exact NICs, disk models, firmware, NX-OS releases, optics, VLANs, addresses and VCF patch level must be validated. The original illustrated overviews are conceptual: use the authoritative cabling matrix and logical diagram below for implementation. No live equipment was tested.

## Environment

| Layer | Equipment | Quantity | Purpose |
|---|---|---:|---|
| Management | Dell R660 vSAN Ready Node | 4 | VCF control plane |
| Workload | Dell R760 vSAN Ready Node | 4 | Application VMs |
| Access | Cisco Nexus 9000 ToR | 2 | Redundant server access |
| Core | Cisco Nexus core | 2 | Upstream connectivity |

Assumed design: two independent ESXi uplinks per host, double-sided vPC between the ToR and core pairs, separate iDRAC network, one vSAN cluster per domain, dedicated workload vCenter, and dedicated workload NSX management cluster. Example 25 GbE host links and 100 GbE inter-switch links are planning assumptions, not verified hardware specifications.

## Learning path

| Chapter | Topics |
|---|---|
| [01 Fundamentals](docs/01-fundamentals.md) | ESXi, vSphere, SDDC, VCF, vCenter, HA, DRS |
| [02 Physical design](docs/02-physical-design.md) | Dell hardware, cabling, rack, redundancy, vPC |
| [03 Network design](docs/03-network-design.md) | VLANs, VMkernel, vDS, MTU, LACP |
| [04 ESXi installation](docs/04-esxi-installation.md) | Firmware, installation, DCUI, verification |
| [05 vSAN](docs/05-vsan.md) | OSA, ESA, storage policies, sizing, maintenance |
| [06 VCF bring-up](docs/06-vcf-bringup.md) | Cloud Builder, workbook, management domain |
| [07 Workload domain](docs/07-workload-domain.md) | Commissioning, network pools, domain creation |
| [08 NSX](docs/08-nsx.md) | Underlay, overlay, TEP, Edge, Tier-0/1, DFW |
| [09 Operations](docs/09-operations.md) | Lifecycle, security, monitoring, backup, recovery |
| [10 Troubleshooting](docs/10-troubleshooting.md) | Commands, symptoms, logs, decision paths |
| [11 Labs and quiz](docs/11-labs-and-quiz.md) | Exercises, acceptance tests, questions and answers |
| [12 Automation](docs/12-automation.md) | PowerCLI, APIs, Terraform, Kubernetes integration |
| [13 vSAN labs](docs/13-vsan-labs.md) | Storage validation exercises and quiz |
| [References](docs/references.md) | Vendor documentation and version checks |

## Diagrams

- [Core concepts](diagrams/01-core-concepts.png)
- [Build checklist](diagrams/02-build-checklist.png)
- [Corrected physical overview — 16 direct server cables](diagrams/03-physical-overview.png)
- [Original logical overview](diagrams/04-logical-overview.png)
- [Engineering physical topology](diagrams/05-physical-engineering.png)
- [Corrected domain architecture](diagrams/06-domain-engineering.png)
- [NSX packet path](diagrams/07-nsx-packet-path.png)
- [NSX Edge networking topology](diagrams/13-nsx-edge-network-topology.png)

- [vSAN shared datastore](diagrams/08-vsan-shared-datastore.png)
- [OSA vs ESA](diagrams/09-vsan-osa-vs-esa.png)
- [Data distribution and RAID](diagrams/10-vsan-data-distribution.png)
- [VM I/O path](diagrams/11-vsan-io-flow.png)
- [Host failure and recovery](diagrams/12-vsan-host-failure.png)

![vSAN shared datastore](diagrams/08-vsan-shared-datastore.png)

See the expanded [vSAN chapter](docs/05-vsan.md), [hands-on labs](docs/13-vsan-labs.md) and [illustrative capacity worksheet](examples/vsan-capacity.csv). All new PNGs include editable Graphviz DOT source.

The original logical infographic simplifies vCenter ownership; each VI workload domain has its own vCenter. The engineering diagrams explicitly show this. The corrected physical topology shows 16 separate host uplinks, 4 inter-pair vPC members, and 4 peer-link members matching the example cable schedule. Switch port positions are schematic.

## Implementation resources

- [Host inventory](examples/hosts.csv), [VLAN plan](examples/vlans.csv), [Cable matrix](examples/cabling.csv)
- [Cisco NX-OS configuration template](examples/nexus-vpc.md)
- [Build input worksheet](examples/build-inputs.md)
- [Acceptance checklist](examples/acceptance-checklist.md)
- [DNS preflight script](scripts/check_dns.py), [ESXi read-only checks](scripts/esxi-health.sh), [PowerCLI inventory](scripts/inventory.ps1)

## Use locally or publish to GitHub

```bash
cd vcf-5.2-study-guide
python3 scripts/check_dns.py examples/hosts.csv
# DNS checks will fail until you replace example records and configure DNS.
git init -b main
git add .
git commit -m "Add VCF 5.2 study guide and build reference"
# Create an empty GitHub repository before adding your remote.
git remote add origin https://github.com/YOUR-ACCOUNT/vcf-5.2-study-guide.git
git push -u origin main
```

Do not commit passwords, tokens, support bundles, production IP inventories or completed Cloud Builder workbooks. Proprietary installers are not included. Follow vendor licensing and support requirements.
