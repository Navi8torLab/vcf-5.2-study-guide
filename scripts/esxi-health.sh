#!/bin/sh
# Run locally on an authorized ESXi shell. Read-only; disable temporary shell afterward.
for section in version nic interfaces routes storage vsan time; do
  printf '\n=== %s ===\n' "$section"
  case "$section" in
    version) vmware -vl ;;
    nic) esxcli network nic list ;;
    interfaces) esxcli network ip interface ipv4 get ;;
    routes) esxcli network ip route ipv4 list ;;
    storage) esxcli storage core device list ;;
    vsan) esxcli vsan cluster get; esxcli vsan network list ;;
    time) esxcli system ntp get; esxcli system time get ;;
  esac
done
