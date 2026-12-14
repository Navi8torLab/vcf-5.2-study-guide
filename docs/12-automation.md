# 12 — Automation and platform engineering

Start with read-only discovery and a reviewed source of truth. Use Dell iDRAC Redfish/OpenManage for supported inventory and provisioning, NX-OS APIs or Ansible for switch configuration, Cloud Builder for initial deployment and SDDC Manager APIs for domain/lifecycle operations. Use PowerCLI for vSphere inventory and approved VM workflows, and NSX Policy API for supported network/security objects. Terraform vSphere/NSX providers can manage selected resources; do not take ownership of VCF-created infrastructure outside supported workflows.

## PowerCLI example

Install VMware PowerCLI in a supported PowerShell environment and trust the vCenter CA. Run `scripts/inventory.ps1 -Server vc-mgmt.example.test` using an authorized account; repeat for workload vCenter. Review inventory and compare it to design. Do not configure PowerCLI to ignore invalid certificates globally.

## API approach

Use the exact API Explorer/OpenAPI schema for the installed SDDC Manager and NSX releases. Authenticate with approved credentials/tokens, validate TLS, use least privilege, submit one reviewed operation, capture its task ID and poll to terminal status. Treat retries of POST operations carefully; check whether the object/task already exists. Keep secrets in a vault, not Git. Implement timeouts, redacted logs and idempotence checks. A supported API does not mean every manual configuration change is safe in VCF.

## Kubernetes integration

A workload domain can host Kubernetes worker/control-plane VMs; vSphere CSI can provide persistent volumes backed by vSAN via CNS, subject to supported platform and CSI versions. NSX can supply connectivity in supported integrations, while a Kubernetes CNI handles pod networking according to its design. vSphere HA restarts failed VMs; Kubernetes independently reconciles pods. A Kubernetes LoadBalancer service needs an appropriate implementation; NSX presence alone does not guarantee one. Keep cluster management, storage policy, node networking and application GitOps ownership distinct. For EKS Anywhere validate its vSphere provider and CSI support separately.

## Git workflow

Keep design docs, sanitized examples, validation scripts and change plans in Git. Require pull requests, review and environment approval for changes. Keep completed deployment workbooks, passwords, licenses and live inventory private. No automatic production apply is provided in this repository.
