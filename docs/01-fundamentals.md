# 01 — Virtualization fundamentals

![Concepts](../diagrams/01-core-concepts.png)

## Stack and responsibilities

| Term | Meaning | Function |
|---|---|---|
| ESXi | Bare-metal type-1 hypervisor | Runs VM execution, virtual CPU, memory, storage and virtual networking directly on hardware |
| vSphere | Virtualization platform | ESXi plus vCenter and cluster capabilities |
| vCenter Server (VCSA) | Linux-based management appliance | Inventory, permissions, provisioning, DRS, vMotion orchestration and cluster configuration |
| SDDC | Software-defined data center | Compute, storage, networking and security controlled through software and policies |
| VCF | VMware Cloud Foundation | Integrated, version-controlled private cloud platform combining vSphere, vSAN, NSX and SDDC Manager |
| SDDC Manager | VCF management appliance | Host commissioning, workload domains, credentials, certificates and coordinated lifecycle operations |
| Cloud Builder | Temporary deployment appliance | Validates deployment parameters and creates the initial management domain |
| vSAN | Distributed software-defined storage | Uses certified host-local devices to provide a shared datastore |
| NSX (formerly NSX-T Data Center) | Network virtualization and security | Logical networks, distributed routing, microsegmentation and Edge services |
| Aria | Operations/automation suite | Optional monitoring, logs and service automation; deployment and entitlement depend on release |
| VI workload domain | Virtual infrastructure domain | Logical lifecycle and resource boundary with its own vCenter and one or more clusters |

VCF is not a hypervisor. ESXi is the runtime; vCenter manages ESXi; SDDC Manager manages the integrated platform. An SDDC is the architectural concept, not a particular appliance.

## Host resources and virtual machines

The VMkernel schedules vCPUs on physical CPU threads, maps guest memory onto physical RAM, presents virtual NICs and virtual disks, and handles I/O. A VM is composed of configuration, disk and runtime files (for example VMX, VMDK and swap files). VMware Tools provides guest drivers and management integration. A snapshot records a point-in-time delta; it is not an independent backup.

CPU ready time measures time runnable vCPUs wait for scheduling. Oversized VMs can increase scheduling pressure. NUMA divides memory locality into CPU-associated regions; right-size VMs to physical NUMA topology where practical. Reservations guarantee resources; limits cap them; shares affect contention priority. Memory ballooning and host swapping can indicate pressure; monitor guest behavior as well.

## Inventory hierarchy

vCenter → datacenter → cluster → ESXi hosts → VMs. A resource pool divides compute resources, not security boundaries. A datastore contains VM files or represents distributed storage. A folder organizes objects. A template is a reusable VM image; a content library distributes images and templates.

## Cluster services

| Feature | What it does | What it does not do |
|---|---|---|
| HA | Restarts protected VMs on surviving hosts following failure | Does not guarantee zero downtime |
| DRS | Recommends or performs placement and balancing | Does not replace capacity planning |
| vMotion | Live migration of VM execution | Does not move disks unless storage migration is selected |
| Storage vMotion | Moves VM storage between datastores | Does not replace backup |
| EVC | Masks CPU features to a common compatible baseline | Does not make AMD and Intel interchangeable |
| vSphere FT | Secondary VM execution for supported workloads | Not a substitute for DR; restrictions apply |
| vLCM | Desired-image compliance and remediation | Not an invitation to patch VCF outside approved lifecycle |

For four equal hosts, a one-host HA reserve corresponds to roughly 25% of nominal cluster CPU and memory; actual admission control uses resource demand/reservations and policy. A vCenter failure does not normally stop running VMs; HA agents can continue protecting configured workloads, but management and DRS orchestration are impaired.

## Management, control and data planes

Management plane accepts administrator/API intent. Control plane distributes state and topology. Data plane forwards packets and executes workloads. An NSX Manager outage does not automatically halt all forwarding, but configuration changes and control functions are impaired. SDDC Manager is not in the VM packet path.
