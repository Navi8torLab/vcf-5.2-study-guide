#!/usr/bin/env python3
"""Check forward and reverse host DNS using the local resolver; no changes."""
import csv
import socket
import sys
import ipaddress

def main(path):
    failures = 0
    with open(path, newline='') as stream:
        for row in csv.DictReader(stream):
            name = row['fqdn'].rstrip('.').lower()
            expected = str(ipaddress.IPv4Address(row['management_ip']))
            try:
                addresses = {x[4][0] for x in socket.getaddrinfo(name, None, socket.AF_INET)}
                reverse = socket.gethostbyaddr(expected)[0].rstrip('.').lower()
                ok = addresses == {expected} and reverse == name
                print(f'{"PASS" if ok else "FAIL"} {name}: A={sorted(addresses)} PTR={reverse}')
            except OSError as exc:
                ok = False
                print(f'FAIL {name}: {exc}')
            failures += not ok
    return int(failures > 0)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: check_dns.py hosts.csv')
    sys.exit(main(sys.argv[1]))
