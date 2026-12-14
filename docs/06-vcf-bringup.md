# 06 — Build the management domain with Cloud Builder

![Build overview](../diagrams/02-build-checklist.png)

## Phase 0: release and readiness gate

Choose the exact 5.2.x release and obtain its deployment guide, BOM, Cloud Builder OVA, ESXi media and entitlement. Record checksums and versions in the private build record. The 5.2 family uses vSphere 8 Update 3 and NSX 4.2-era components; exact builds vary by patch. Do not combine arbitrary releases. Verify supported hardware, passwords, certificates, DNS A/PTR, NTP, VLAN/MTU, IP uniqueness, firewall rules and host root access as required. Use [build inputs](../examples/build-inputs.md) as a planning aid, not a substitute for the official deployment workbook.

## Phase 1: deploy Cloud Builder

Deploy the matching OVA on an available supported bootstrap ESXi/vSphere environment that can reach the four clean management hosts. Prefer an independent temporary environment so bring-up does not depend on a host it will reconfigure. Configure the appliance IP, gateway, DNS and credentials using the OVA properties. Confirm HTTPS access and time sync. Download the release-specific deployment parameter workbook from the Cloud Builder workflow or vendor documentation.

## Phase 2: complete deployment parameters

Enter the management domain name, datacenter/cluster names, four R660 FQDNs and credentials, vCenter FQDN/IP and SSO domain, SDDC Manager FQDN/IP, NSX Manager nodes and VIP, vDS and uplink mappings, vSAN architecture and network, vMotion network, TEP addressing method, DNS/NTP and licensing inputs as applicable. Match workbook constraints exactly; do not upload the examples in this repository directly. Protect the workbook because it can contain secrets.

## Phase 3: validate and deploy

Upload the official workbook or supported generated deployment JSON. Run validation. Correct errors at their source, including inconsistent host builds, DNS PTR mismatches, unavailable IPs, storage eligibility, mismatched uplink names, inaccessible hosts, and time drift. Review warnings against vendor guidance. Save the validated private record. Start bring-up only after sign-off.

Cloud Builder orchestrates the management vCenter, cluster and networking configuration, vSAN, NSX management components and SDDC Manager. The internal order is controlled by the release workflow; do not manually deploy competing appliances. Observe task progress and collect exact error messages. If a task fails, diagnose and use supported retry/resume; do not delete partially deployed components or rerun from scratch without understanding state.

## Phase 4: acceptance

Log into SDDC Manager, confirm management domain inventory and all four hosts. In vCenter check HA/DRS, vDS/uplinks, VMkernel tags, datastore and Skyline Health. In NSX check manager cluster health and expected host transport state. Verify DNS/NTP, certificates, management connectivity and backups. Save the bring-up report securely, disable temporary access when no longer required, and retire Cloud Builder after successful acceptance in accordance with vendor guidance.

![Domain design](../diagrams/06-domain-engineering.png)

A dedicated management cluster protects infrastructure resources from routine application demand; it does not eliminate dependencies on DNS, physical switching or storage. Keep essential external recovery services accessible even when VCF is unavailable.
