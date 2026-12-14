# 05 — vSAN storage architecture

## 1. How local drives become shared storage

![Two vSAN clusters](../diagrams/08-vsan-shared-datastore.png)

VMware vSAN is software-defined, distributed object storage built into ESXi. Each host contributes eligible locally attached drives. The vSAN service discovers other members and uses a dedicated VMkernel network to distribute data and metadata. vCenter presents a datastore to every participating host; a VM can run on one host while its virtual disk components live on other hosts. There is no central physical disk controller and no single concatenated RAID volume spanning all eight hosts.

In this design, four R660s contribute to the management datastore and four R760s contribute to a separate workload datastore. Both share the physical Nexus fabric, but not a storage pool. Cross-cluster datastore sharing would require a separately validated supported design. Boot devices (such as BOSS) are not vSAN capacity devices. The diagram shows illustrative drives, not an actual bill of materials.

VM home namespace, VMDKs, snapshot-related objects and swap may have distinct object policies. Each object is composed of data components, parity or witnesses as appropriate. A witness supplies votes, not a full data copy. A datastore is the inventory abstraction; an object is the unit of storage and policy; a component is a placement unit. Availability requires sufficient votes and accessible data, not merely an online host count.

## 2. OSA vs ESA

![OSA versus ESA](../diagrams/09-vsan-osa-vs-esa.png)

vSAN distributes VM storage objects into components across hosts. SPBM (Storage Policy Based Management) selects protection and other storage characteristics per VM/object. Data access depends on component availability, voting/quorum and network health, not just whether a host appears online.

| Feature | OSA (Original Storage Architecture) | ESA (Express Storage Architecture) |
|---|---|---|
| Device organization | Disk groups with cache and capacity tiers | Single-tier storage pools of eligible devices |
| Media | Certified hybrid/all-flash configurations | Certified high-performance flash/NVMe configurations |
| RAID-5 FTT=1 | 3+1, minimum 4 fault domains | Adaptive 2+1 for small clusters; 4+1 for larger clusters |
| RAID-1 FTT=1 | Two data copies plus witness placement | Same protection concept |
| Architecture choice | Existing compatible hardware | New certified ESA build preferred where supported |

Select ESA only after validating exact Ready Node configuration, VCF release workflow and minimum sizing. No assumption that every R660/R760 is ESA-ready. OSA-to-ESA migration is not a simple toggle; plan a supported migration/rebuild path. See [Broadcom policy overhead table](https://knowledge.broadcom.com/external/article/387841) and [adaptive RAID-5](https://knowledge.broadcom.com/external/article/405876).

## Four-host policies

| Policy | Approximate raw space multiplier | Minimum fault domains for placement | Four-host suitability |
|---|---:|---:|---|
| RAID-1 FTT=1 | 2x | 3 | Yes |
| OSA RAID-5 FTT=1 | 1.33x | 4 | Yes, no spare placement domain during one-host outage |
| ESA RAID-5 FTT=1 (2+1) | 1.5x | 3 | Yes, four hosts recommended |
| RAID-1 FTT=2 | 3x | 5 | No |
| RAID-6 FTT=2 | 1.5x | 6 | No |

Minimum placement is not the same as recommended host count or rebuild headroom. Four hosts do not guarantee protection from two simultaneous host failures. With OSA RAID-5, full evacuation of one host can be impossible because only three fault domains remain. Fault domains may represent racks rather than hosts in larger designs; this single-rack build does not protect against rack failure.

## Capacity example (not hardware specification)

Assume 4 hosts, 4 eligible 3.84 TB data devices per host: raw = 61.44 TB per cluster (decimal). With a simplified 25% planning headroom, remaining raw budget = 46.08 TB. Approximate logical budget: RAID-1 23.04 TB; ESA small-cluster RAID-5 30.72 TB; OSA RAID-5 34.56 TB. Actual usable is lower/different due to filesystem/object overhead, reserved capacity, snapshots, metadata, compression, rebuild and device constraints. Use vendor sizing tools and configure applicable operations/host rebuild reserves; the example 25% is not a guarantee of enough space. For OSA, do not count cache devices as capacity.

## Maintenance modes

- Ensure accessibility: keeps objects accessible where possible, but some may lose redundancy. Use short approved maintenance only after precheck.
- Full data migration: attempts to preserve policy by evacuating all components; may fail due to placement or free-space constraints.
- No data migration: leaves components in place; can cause inaccessibility and is not routine maintenance.

Check Skyline Health, object health, resyncing objects, capacity, disk health and maintenance precheck. Wait for resync/redundancy to recover before the next host. Never indiscriminately remove disks or force cluster membership during a partition.

```bash
esxcli vsan cluster get
esxcli vsan network list
esxcli vsan storage list  # OSA-oriented; use ESA storage-pool views for ESA
```


## 3. Object placement and I/O

![Policy placement](../diagrams/10-vsan-data-distribution.png)

RAID-1 mirrors data. RAID-5 encodes data plus single parity; RAID-6 uses dual parity. These are distributed object policies, not hardware controller RAID levels. ESA uses adaptive RAID-5 2+1 for three to five hosts and 4+1 for six or more hosts in vSAN 8; existing objects may transition asynchronously. The diagram is simplified: ESA can also have a mirrored performance leg alongside the capacity leg. Do not infer physical drive layout from it.

![I/O flow](../diagrams/11-vsan-io-flow.png)

A guest issues I/O to its virtual disk. ESXi resolves the vSAN object's component layout and directs requests to local or remote components. Remote storage I/O crosses the vSAN VMkernel network, physical NIC and Nexus ToR fabric. Writes complete according to the storage architecture and required acknowledgments; reads can use accessible replicas or reconstruct missing data using parity. The NSX overlay is not required for vSAN traffic. vMotion moves compute execution while the shared datastore remains available to the destination host.

## 4. Deployment and configuration in VCF 5.2

1. Validate the exact VCF patch BOM, Dell Ready Node profile, controllers, drive models, firmware, drivers and ESA/OSA support. Use supported device presentation and do not configure an arbitrary hardware RAID volume for data drives.
2. Allocate storage VLANs (example management 120, workload 220) and static VMkernel addresses. Confirm consistent VLAN trunks, redundant uplinks, MTU and reachability across all members of each cluster. Size network speed for the certified profile and resync load.
3. Install the supported ESXi image on separate boot media; confirm all intended data devices are visible and free of prior claims. Never erase disks without identifying them and obtaining approval.
4. For management bring-up, select the supported vSAN architecture and disk/network inputs in the release-specific Cloud Builder workflow. Allow VCF to configure the management cluster. Do not independently create a competing cluster or claim drives before bring-up unless the applicable procedure explicitly requires it.
5. In SDDC Manager, create the workload network pool, commission the R760 hosts and create the VI workload domain using the supported vSAN workflow. Follow the exact release-specific storage claim process.
6. In the corresponding vSphere Client, select the cluster and inspect Configure > vSAN > Services and Disk Management (labels may vary). Confirm storage pools for ESA or disk groups for OSA. Check the expected datastore appears in inventory and is accessible to all four hosts.
7. Under Policies and Profiles > VM Storage Policies, create or select an appropriate policy; use compatibility checks and apply it to a test VM. Verify object compliance and placement in Monitor > vSAN > Virtual Objects. Do not change management appliance policies without checking VCF requirements.
8. Validate Skyline Health, capacity/reserves, performance, resync status and HA admission control before handoff. Save evidence and baseline throughput/latency.

## 5. Failure and recovery

![Host failure and repair](../diagrams/12-vsan-host-failure.png)

If one host fails, an FTT=1 object can remain accessible provided remaining data and voting quorum are healthy. HA can restart VMs from the failed host if compute capacity and dependencies permit. vSAN independently restores storage redundancy when placement, capacity and repair timing allow. A transient absence may be handled differently from a permanent device failure; do not assume instant rebuild. Review the repair timer and resync status rather than forcing repair. With four-host OSA RAID-5, only three hosts remain after failure, so full RAID-5 compliance cannot be restored until a fourth eligible fault domain returns. A second failure may make degraded objects inaccessible. Shared rack, power and switch dependencies remain risks. vSAN is not a backup.

## 6. Read-only troubleshooting quick reference

Run on the relevant ESXi host using approved shell access; disable SSH afterward if required. Verify command availability using `--help` for the exact ESXi build.

```bash
esxcli vsan cluster get
esxcli vsan network list
esxcli network ip interface ipv4 get
esxcli network nic list
esxcli storage core device list
esxcli vsan storage list       # OSA
esxcli vsan storagepool list   # ESA, where supported
esxcli vsan debug object list  # potentially lengthy output
```

Example only: if vmk2 is the vSAN adapter and 10.52.120.12 is a peer, test normal and jumbo frames (IPv4, 9000-byte IP MTU):

```bash
vmkping -I vmk2 -c 3 10.52.120.12
vmkping -I vmk2 -d -s 8972 -c 3 10.52.120.12
```

Use actual adapter and peer addresses; use the correct TCP/IP stack if applicable. Test all host pairs in both directions. Check physical switch port counters, VLANs, MTU, vPC consistency and uplink state. Successful ping alone does not prove storage health.

| Symptom | First checks | Next action |
|---|---|---|
| Datastore absent | Cluster membership, storage claims, vSAN service | Compare all hosts and VCF inventory; avoid reinitialization |
| Network partition | Member count, VMkernel connectivity, VLAN/MTU | Isolate affected link or switch with network team |
| Device absent | iDRAC, firmware, driver, device ID | Follow Dell/Broadcom replacement workflow |
| Noncompliant objects | Policy, host count, free capacity, fault domains | Restore eligible placement or review policy |
| High latency | VM latency, backend latency, disk and NIC errors, resync load | Correlate performance charts and switch counters |
| Resync stalled | Capacity, health, network and object state | Resolve blocker; escalate before destructive commands |

## 7. Practical exercises and review

See [vSAN hands-on lab and quiz](13-vsan-labs.md) and [capacity worksheet](../examples/vsan-capacity.csv). All failure exercises belong in an isolated lab or approved maintenance window with verified backups.

## References

- [vSAN 8 adaptive RAID-5](https://blogs.vmware.com/cloud-foundation/2022/09/08/adaptive-raid-5-erasure-coding-with-the-express-storage-architecture-in-vsan-8/)
- [Policy overhead and minimum hosts](https://knowledge.broadcom.com/external/article/387841)
- [ESA performance and capacity legs](https://knowledge.broadcom.com/external/article/434061/vsan-esa-objects-display-raid-1-and-raid.html)
- [Maintenance data migration options](https://knowledge.broadcom.com/external/article/377708/temporarily-take-an-esxi-host-out-of-a-v.html)
- [Cluster partition checks](https://knowledge.broadcom.com/external/article/398131/newly-built-vsan-cluster-with-hosts-in-n.html)
- [Hardware compatibility](https://compatibilityguide.broadcom.com/)
