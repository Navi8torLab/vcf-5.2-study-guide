# 04 — Install and baseline ESXi 8.x

## Before installation

Select a specific VCF 5.2.x BOM and record exact ESXi build, vCenter, NSX, Cloud Builder and SDDC Manager versions. Use a supported Dell customized image or supported base image/add-on combination that matches the BOM. Check each controller, NIC, driver, firmware and device against Broadcom and Dell compatibility resources. Do not assume the newest Dell catalog is compatible with an older VCF BOM.

Update firmware with approved Dell tools and configuration. Enable virtualization extensions, appropriate IOMMU if required, UEFI boot and supported Secure Boot/TPM configuration. Follow ESA or OSA controller mode guidance (never blindly create a RAID volume on vSAN data disks). Back up any existing data; installation can erase the selected boot device. Ensure eligible data disks are clean and reserved for vSAN; do not manually format them as VMFS.

## Installation steps

1. Mount the approved ESXi ISO through iDRAC virtual media or a supported provisioning system.
2. Boot installer, accept license, identify the intended boot device by model/size, set keyboard and unique root password. Confirm installation target, then install and reboot.
3. At DCUI press F2, configure management NICs, VLAN ID, static IPv4 address, subnet, default gateway, DNS servers and host FQDN. Confirm management connectivity and DNS. Configure the second uplink according to approved bring-up prerequisites.
4. Use Host Client `https://ESXI-FQDN/ui` to inspect storage, hardware and network. Configure consistent NTP servers and start NTP. Use the exact Cloud Builder prerequisites for SSH, passwords, certificates and host configuration; enable temporary SSH only if required.
5. Repeat on four R660 and four R760 hosts. Validate all eight; keep them available and unassigned as required for VCF commissioning. Do not independently add them to another vCenter or pre-create the VCF clusters.

## Useful verification commands

```bash
vmware -vl
esxcli software profile get
esxcli hardware platform get
esxcli hardware cpu list
esxcli network nic list
esxcli network ip interface ipv4 get
esxcli network ip route ipv4 list
esxcli storage core adapter list
esxcli storage core device list
esxcli system ntp get
esxcli system time get
```

Check DNS forward/reverse from the deployment network and host; compare clocks to the authoritative NTP source. Test management path from Cloud Builder's intended network. Check physical links, MAC mapping and firmware inventory against the build worksheet. Do not leave a host in an undocumented partial installation state. After VCF claims hosts, change settings through supported VCF workflows.
