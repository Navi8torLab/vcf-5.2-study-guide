# 10 — Troubleshooting playbook and command reference

Start with scope: one VM, one host, one VLAN, one domain, or all domains? Record timestamps, recent changes, expected path and actual symptoms. Prefer read-only observations before remediation. Use iDRAC/console access when management networking is impaired.

| Symptom | First checks | Next action |
|---|---|---|
| Cloud Builder validation fails | A/PTR, NTP, BOM, credentials, host reachability | Fix input or underlying service and revalidate |
| Host disconnected | iDRAC, vmnic, management vmk, DNS, hostd/vpxa logs | Restore management path; avoid blanket agent restart |
| vSAN network partition | vmk service/tag, VLAN, MTU, switch counters, peer health | Restore connectivity; do not recreate datastore |
| vSAN object inaccessible | Object health/quorum, failed disks/hosts, resync | Preserve state; recover missing path or engage support |
| vMotion fails | vmk stack, MTU, EVC, destination capacity | Correct specific mismatch and retry test VM |
| NSX tunnel down | TEP IP/pool, transport VLAN, routing, UDP 6081, MTU | Repair underlay/transport configuration |
| VM cannot reach outside | Guest gateway, DFW, Tier-1/0 routes, Edge/BGP, return path, NAT | Trace each hop, repair narrow failure |
| vPC suspended | Peer-link/keepalive, consistency, member config, LACP | Compare both peers, fix mismatch under change control |
| SDDC task fails | Task ID, appliance logs, component health, credentials, BOM | Follow task-specific KB and supported retry |
| ESXi storage not eligible | Device model/firmware, controller mode, partitions, HCL | Verify hardware and safe disk preparation; never wipe unidentified devices |

## ESXi commands

```bash
vmware -vl
esxcli network nic list
esxcli network nic stats get -n vmnic0
esxcli network ip interface list
esxcli network ip interface tag get -i vmk0
esxcli network ip route ipv4 list
esxcli network vswitch standard list
esxcli network vswitch dvs vmware list
vmkping -I vmkX -d -s 8972 PEER_IP
esxcli vsan cluster get
esxcli vsan network list
esxcli storage core device list
esxtop
```

Use esxtop views c (CPU), m (memory), n (network), d (disk adapter), u (disk device), v (VM disk). Compare latency and ready time against baseline; percentages depend on sample and vCPU aggregation. ESXi logs under `/var/log/`: vmkernel.log (kernel/I/O), hostd.log (host management), vpxa.log (vCenter agent), vobd.log (observations). Inspect with `tail` or `grep`, avoid collecting sensitive output into public Git.

## Nexus commands

```text
show interface status
show interface counters errors
show interface trunk
show port-channel summary
show lacp neighbor
show vpc brief
show vpc consistency-parameters global
show spanning-tree vlan 100
show mac address-table vlan 100
show ip route
show bgp ipv4 unicast summary
```

Commands and output depend on configured features and NX-OS release. Look for bundled members, peer adjacency, suspended ports, mismatched VLANs and rising errors; verify both peers. Do not clear counters before evidence is captured.

## Appliance diagnosis

vCenter: inspect VAMI health and `service-control --status --all` from authorized appliance shell; vpxd logs are commonly under `/var/log/vmware/vpxd/`. SDDC Manager: inspect task details first; common logs include `/var/log/vmware/vcf/domainmanager/` and `/var/log/vmware/vcf/operationsmanager/`. Cloud Builder: common bring-up logs under `/var/log/vmware/vcf/bringup/`. Exact names vary. NSX: use manager/Edge health, transport node and tunnel views, Traceflow and supported CLI for the actual release. Collect official support bundles when needed. Do not restart all services or edit internal databases as a first step.
