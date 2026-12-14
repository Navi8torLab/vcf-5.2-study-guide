# 11 — Hands-on labs and knowledge checks

Use isolated lab VMs and approved maintenance windows. Do not inject faults into production. Record baseline, expected result, actual result and rollback for each exercise.

| Lab | Exercise | Pass criteria |
|---|---|---|
| 1 | Map each host NIC MAC to physical port and iDRAC | Inventory and cable matrix agree |
| 2 | Validate A/PTR and time for eight hosts | All match intended names and time source |
| 3 | Test 1500/9000 MTU on intended service networks | DF ping succeeds at configured size |
| 4 | Build management domain | Four R660 healthy; manager appliances available |
| 5 | Commission R760 and build VI domain | Separate vCenter, four hosts, healthy datastore |
| 6 | Create test VM with FTT=1 policy | Policy compliant; VM powers on |
| 7 | vMotion test VM | Guest traffic continues within expected tolerance |
| 8 | Remove one host uplink temporarily | Management and guest reachability preserved; restore link |
| 9 | Simulate one inter-switch member loss | Port-channel remains available; no unexpected suspension |
| 10 | NSX segment and DFW test | Allowed flow succeeds; denied flow blocked |
| 11 | Approved single-host maintenance | Precheck passes, workloads evacuated, health recovers |
| 12 | Restore test workload and review appliance restore plan | Recovery validated against target RPO/RTO |

Before disruptive labs verify backups, vSAN health, capacity and rollback access; change one element at a time. Do not test a second failure until full redundancy is restored. Switch-level failure testing requires network-team approval and traffic monitoring.

## Quiz (answer without looking below)

1. Is VCF itself a hypervisor?
2. What is the distinction between vSphere and ESXi?
3. Which appliance performs initial VCF bring-up?
4. Which appliance coordinates VCF lifecycle?
5. Does one vCenter manage both domains in this design?
6. What is the difference between vMotion, HA and DRS?
7. What is a VMkernel adapter?
8. Why are host ports not placed in LACP in this reference?
9. What enables a cross-chassis port-channel on Nexus?
10. Does vPC eliminate the need for a peer-link and keepalive?
11. Why test 8972-byte IPv4 ping payload with DF?
12. What does FTT=1 mean?
13. Can four nodes satisfy standard FTT=2 RAID-6 placement?
14. What is the ESA small-cluster RAID-5 layout?
15. Why might OSA RAID-5 full evacuation fail on four hosts?
16. What is a TEP and what encapsulation does NSX use?
17. How do Tier-0 and Tier-1 differ?
18. Does same-segment traffic always traverse an Edge?
19. Is a vSAN replica equivalent to a backup?
20. Why not patch ESXi to an arbitrary newer build?
21. What is the difference between a network pool and TEP pool?
22. What is the first check if NSX tunnels fail after a switch change?
23. Can running VMs continue when vCenter is down?
24. What is a rack-level common failure in this design?

## Answer key

1. No; ESXi is the hypervisor. 2. ESXi runs VMs; vSphere is the virtualization platform. 3. Cloud Builder. 4. SDDC Manager. 5. No, separate vCenters. 6. Live migration, restart on failure, resource placement/balancing respectively. 7. Host IP interface for services. 8. Independent vSphere teaming is the chosen design. 9. vPC on a supported pair. 10. No, both are required for the selected design. 11. 8972 plus 28 bytes header tests a 9000-byte IPv4 packet. 12. One fault-domain failure tolerated under healthy policy conditions. 13. No, six fault domains minimum. 14. 2+1. 15. Remaining three hosts cannot place 3+1. 16. Tunnel endpoint; Geneve. 17. Tier-0 external connectivity; Tier-1 application/tenant routing. 18. No, distributed forwarding is possible. 19. No. 20. BOM and compatibility drift. 21. VMkernel service IP allocation versus tunnel endpoint IP allocation. 22. Underlay VLAN, MTU, reachability and interfaces. 23. Normally yes, with management limitations. 24. Shared rack power/cooling or physical damage, among others.

## Interview exercise

Explain the complete build in five minutes: validate hardware and BOM, establish physical redundancy and VLANs, install ESXi, validate and bring up management domain, commission workload hosts and create VI domain, deploy NSX Edge as needed, validate HA/storage/network security, configure backup and lifecycle. Draw both management and workload vCenters and trace a VM packet out through Tier-0. Explain what happens when one ToR or one host fails and why a four-node cluster has limited maintenance headroom.
