# 09 — Day-2 operations and disaster recovery

## Lifecycle management

Use SDDC Manager supported update/upgrade workflows and the target release's dependency order. The management domain is normally updated before VI domains as directed by the workflow. Do not apply independent ESXi, vCenter or NSX updates unless explicitly supported by the relevant async patch or out-of-band procedure. Check depot entitlement and authentication (connected or approved offline bundles), BOM, hardware compatibility, prechecks, backups, certificates, free space, DNS/NTP, HA capacity and vSAN resync status. Plan outage and rollback criteria; not all upgrades are reversible. Remediate one host at a time with appropriate evacuation and wait for health before the next. Verify image compliance and record results.

## Monitoring

| Area | Watch |
|---|---|
| ESXi | CPU ready, memory contention, NIC errors, latency, hardware alarms |
| vSAN | Object health/compliance, capacity, resync, congestion, disk/network latency |
| NSX | Manager quorum, transport tunnels, Edge CPU, BGP, firewall events |
| Nexus | vPC consistency, member states, drops, optics, STP, route neighbors |
| VCF | Task failures, certificates, credentials, version compliance, backup status |

Use vCenter alarms, vSAN Skyline Health, NSX UI, SDDC Manager and Dell iDRAC; optionally integrate approved Aria or external monitoring and centralized syslog. Establish baselines and actionable alerts, not arbitrary universal thresholds.

## Backup and recovery

Configure supported SDDC Manager backups, vCenter file-based backups through VAMI (port 5480), and NSX Manager backups to supported remote destinations; check frequency, encryption, passphrases and restore compatibility. Back up workloads separately using application-consistent methods. Export physical switch configurations and maintain approved offline documentation. Keep backup storage and recovery credentials outside the failed cluster's dependency chain. Snapshots and vSAN FTT are not backups. Test restores in an isolated environment and define RPO/RTO per service.

If the rack loses power, restore external services and network first; confirm OOB and switch health, bring hosts up following supported recovery guidance, check vSAN quorum and object availability before attempting appliance recovery, then validate vCenter/NSX/SDDC Manager dependencies and workloads. Avoid forced disk/cluster operations. Preserve logs and engage vendor support for quorum or appliance-state problems. For planned full shutdown use the release-specific VCF shutdown/startup procedure, not arbitrary host power-offs.

## Security baseline

Use named administrator accounts, least privilege, MFA where supported, trusted certificates, approved identity integration, restricted management ACLs, secure NTP/DNS, syslog, TPM/Secure Boot where supported, and unique vaulted credentials. Disable temporary SSH and ESXi Shell after work. Use SDDC Manager credential/certificate workflows for managed components. Do not rotate credentials directly without synchronizing VCF state. Review firewall rules against the vendor port matrix; do not open all ports permanently.

## Routine cadence

Daily: health, alerts, failed backups. Weekly: capacity and resync, drift, switch errors and backup logs. Monthly: patch advisories, firmware/BOM review, access audit and restore sampling. Quarterly: failover and recovery exercises under change control. All schedules are examples.
