# Version 6 — NSX Edge topology

- Added a high-resolution physical/logical Edge networking diagram and generator.
- Expanded NSX chapter with example host/Edge TEP VLANs, external uplinks and eBGP peering.

# Version 5 — ToR peer-link placement

- Moved the two ToR peer-link members to the upper edge of the ToR layer, above all server connections, matching the core peer-link layout.
- Preserved all existing connections and cable assignments.

# Version 4 — corrected physical cabling

- Replaced the generated overview with a deterministic engineering diagram: 16 separate host cables, 4 inter-pair uplinks, 4 peer-link members.
- Added a reproducible diagram renderer and updated the README and physical design chapter.
- Port numbers are examples from the existing cable schedule.

## Version 3 — physical overview update

Replaced the physical overview illustration with the latest user-requested revision. Use the detailed engineering diagram and cabling CSV for individual point-to-point connections; the generated overview is illustrative and contains ambiguous line crossings.

# Changelog

## v2 — vSAN expansion

- Preserved original repository contents.
- Added five engineering PNGs and editable DOT sources.
- Expanded vSAN chapter with deployment, placement, I/O, recovery and troubleshooting.
- Added eight labs, fifteen review questions and a sample capacity worksheet.
- Updated README navigation.
