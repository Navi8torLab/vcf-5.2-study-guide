# 13 — vSAN hands-on labs and quiz

Use a disposable test VM and a healthy nonproduction cluster. Never simulate multiple host failures on the four-node management cluster. Verify backup recovery, access to iDRAC and rollback plan before any approved maintenance.

| Lab | Procedure | Expected evidence |
|---|---|---|
| 1 Inventory | Record host model, ESXi build, storage architecture, disk IDs and capacity | Four members per domain, correct devices |
| 2 Network | Identify vSAN VMkernel interfaces; test all pairs and configured MTU | Bidirectional reachability and no unexpected drops |
| 3 Policy | Create test VM with FTT=1 RAID-1, inspect Virtual Objects | Compliant object, separate data placement |
| 4 Shared storage | vMotion test VM to another host without storage migration | VM remains on same datastore |
| 5 RAID-5 | If supported, change test VM policy to RAID-5 and monitor resync | New policy compliant; record capacity difference |
| 6 Maintenance | Run data migration precheck for one host; compare modes without committing | Understand placement and capacity warnings |
| 7 Failover | In isolated lab only, with healthy FTT=1 objects and approval, evacuate one host using supported mode; observe object health | Accessibility maintained when precheck predicts it; possible reduced redundancy |
| 8 Recovery | Return host to service, monitor resync until healthy | No unexpected noncompliant objects; restore baseline |

## Quiz and answer key

1. Why is a vSAN datastore shared? — Every participating host can access distributed objects via the vSAN network.
2. Does the management datastore include R760 drives? — No, separate clusters in this design.
3. What is a witness? — Voting component, not a full replica.
4. Does vSAN require NSX? — No; storage traffic uses VMkernel networking.
5. What distinguishes OSA from ESA? — Disk groups with cache/capacity versus a single-tier device pool per host.
6. What is FTT? — Failures to tolerate, subject to policy, fault domains and healthy components.
7. Can four hosts use RAID-6 FTT=2? — No, six eligible fault domains are required for standard placement.
8. Can four-host OSA RAID-5 rebuild to full compliance on three hosts? — No.
9. What is ESA RAID-5 placement on four hosts? — 2+1 for the capacity leg in vSAN 8.
10. Does HA restore storage replicas? — No, HA restarts VMs; vSAN repairs storage objects.
11. Does Ensure Accessibility preserve full redundancy? — Not necessarily.
12. Is vSAN a backup? — No; maintain independently recoverable backups.
13. What does a jumbo vmkping failure suggest? — Investigate MTU consistency, VLAN, path and endpoint configuration.
14. What must be checked before replacing a drive? — Device identity, object health, capacity, supported removal/replacement procedure and backups.
15. When may another host enter maintenance? — After previous host returns and required health, resync and compliance checks pass.

Return to [vSAN chapter](05-vsan.md).
