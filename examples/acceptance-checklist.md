# Deployment acceptance checklist

- [ ] Exact BOM and compatibility approved; all eight hosts inventoried.
- [ ] iDRAC, independent PSU feeds, switch peer-links and keepalive validated.
- [ ] All cable IDs, optics, LACP and vPC consistency confirmed.
- [ ] VLANs, gateway routing, DNS/PTR, NTP, IP uniqueness and MTU validated.
- [ ] Cloud Builder validation and bring-up completed without unresolved errors.
- [ ] Four R660 hosts in management domain; management vCenter, NSX and SDDC Manager healthy.
- [ ] Four R760 commissioned and added to VI domain with distinct vCenter.
- [ ] vSAN storage policies compliant, capacity headroom approved, no unhealthy objects.
- [ ] HA admission control and DRS configured; test VM migration successful.
- [ ] NSX host transport healthy; Edge and BGP validated if deployed.
- [ ] One approved uplink/member failover exercise passed; health restored.
- [ ] Management access restricted; temporary SSH disabled when appropriate.
- [ ] Appliance and workload backups configured, restore test recorded.
- [ ] Monitoring, lifecycle baseline, support contacts and recovery runbook approved.

Record owner, evidence, date, exception and sign-off for every item in the private change record.
