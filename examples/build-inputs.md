# Private build worksheet template (not a Cloud Builder upload file)

Record approved release and BOM, media hashes, entitlement, Ready Node profile and hardware compatibility evidence. Example names use reserved `example.test` and must be replaced.

| Appliance | FQDN example | IP example |
|---|---|---|
| Cloud Builder | cb.example.test | 10.52.100.10 |
| SDDC Manager | sddc.example.test | 10.52.100.11 |
| Management vCenter | vc-mgmt.example.test | 10.52.100.12 |
| Management NSX VIP | nsx-mgmt.example.test | 10.52.100.13 |
| Management NSX nodes | nsx-mgmt-01 through 03.example.test | 10.52.100.14–16 |
| Workload vCenter | vc-work.example.test | 10.52.100.17 |
| Workload NSX VIP | nsx-work.example.test | 10.52.100.18 |
| Workload NSX nodes | nsx-work-01 through 03.example.test | 10.52.100.19–21 |
| Edge nodes (optional) | edge-01/02.example.test | 10.52.100.22–23 |

Management gateway example 10.52.100.1; DNS/NTP values supplied by infrastructure team. Host addresses are in hosts.csv. Reserve A and PTR records for every required appliance and host. Check actual workbook rules for SSO domain, appliance sizing, VIP and placement. Use unique vaulted secrets (references only). Plan separate storage architectures if supported, cluster names mgmt-cl01/work-cl01, domain names mgmt-domain/vi-domain01, vDS names and NIC mapping from actual MAC inventory. Network pool ranges .21–.40 for each vSAN/vMotion subnet; example TEP range .50–.99 on each TEP subnet, size to actual node count. Do not use these ranges in production without IPAM approval.
