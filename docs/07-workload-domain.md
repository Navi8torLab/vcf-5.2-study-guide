# 07 — Create the VI workload domain

A VI workload domain has its own vCenter and one or more clusters. Its vCenter appliance is generally hosted in the management domain. NSX management can be dedicated or shared with eligible VI domains according to release constraints; this reference chooses dedicated NSX for the first VI domain. Do not assume the management domain NSX instance is shared with VI domains.

## Prepare and commission

1. Verify the management domain is healthy and capacity is available for new management appliances.
2. Prepare the four R760 hosts at the required BOM build with DNS, NTP, management IPs, matching NIC layout, eligible data devices and required access. Ensure they are not attached to another vCenter.
3. In SDDC Manager create a network pool for the workload vMotion and vSAN networks, entering VLAN, subnet, MTU and nonoverlapping address ranges. A network pool allocates host VMkernel addressing; it is not the NSX TEP pool. Use the official workflow for TEP allocation.
4. Navigate to host inventory and commission the four hosts with credentials, network pool and intended storage type as prompted. Run validation, fix errors and confirm hosts become available/unassigned.
5. Start the VI workload domain creation wizard. Select domain and cluster names, vCenter networking/SSO settings, NSX instance settings, vSAN architecture and hosts; provide vDS/uplink mapping and TEP settings when prompted. Review the summary and start.
6. Monitor SDDC Manager tasks. Confirm a new vCenter inventory, four R760 hosts, healthy vSAN datastore, DRS/HA and NSX transport readiness.
7. Deploy an NSX Edge cluster through the supported VCF workflow if north-south overlay connectivity is needed. Create Tier-0, Tier-1, segments and policies using the appropriate NSX/VCF workflows.

## Network pool sizing example

Four hosts need at least four addresses for each single-VMkernel service; use a range of .21–.40 to allow expansion. Reserve separately the NSX TEP range based on actual number of TEPs per transport node. Avoid overlap with static assignments, gateways or DHCP exclusions. Confirm exact commissioning workflow supports the chosen architecture.

## Validate workload isolation

Deploy two disposable VMs, verify intra-segment connectivity, vMotion and storage policy compliance. Test routing to an approved external network through Edge, then a narrowly scoped DFW policy. Confirm workload permissions do not confer management-domain access. Document a recovery point and export inventory.
