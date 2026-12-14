param([Parameter(Mandatory=$true)][string]$Server)
# Requires VMware PowerCLI and a trusted vCenter certificate.
$ErrorActionPreference = 'Stop'
$session = Connect-VIServer -Server $Server -Credential (Get-Credential)
try {
    Get-Cluster -Server $session | Select-Object Name,HAEnabled,DrsEnabled
    Get-VMHost -Server $session | Select-Object Name,ConnectionState,Version,Build,Manufacturer,Model
    Get-Datastore -Server $session | Select-Object Name,Type,CapacityGB,FreeSpaceGB
} finally {
    Disconnect-VIServer -Server $session -Confirm:$false
}
