[🇫🇷 Lire en Français](ot-soc-monitoring-edr-constraints_fr.md) | 🇬🇧 English Version

# OT SOC, Monitoring and EDR Constraints

## 1. Priorities
In OT, safety, availability and process integrity come before confidentiality and data collection. Monitoring must not introduce latency or risk to control systems.

## 2. Monitoring by Purdue level
- Level 0 and 1: no agents on PLC/RTU. Passive network monitoring only.
- Level 2: agent-based EDR only on HMI and SCADA servers after vendor approval.
- Level 3: EDR and SIEM collection on engineering workstations and historians.
- Level 3.5 DMZ: central log collection, proxy, IDS and SIEM forwarding.

## 3. Recommended OT detection sources
- Network security monitoring: SPAN, TAP, industrial IDS for Modbus, DNP3, IEC 61850, OPC UA.
- SCADA and HMI logs.
- Engineering workstation and jump host logs.
- Firewall logs at the IT/OT boundary.
- Physical access control and CCTV events for critical rooms.
- Asset inventory and firmware baseline changes.

## 4. EDR constraints in OT
- Do not deploy EDR agents on PLCs, RTUs or safety systems.
- Use vendor-certified agents only on Windows or Linux servers approved for OT.
- Configure scan exclusions for process-critical directories and databases.
- Test in a staging environment before production.
- Containment actions must be approved by the OT manager and process owner.

## 5. Incident response difference
- Isolate network segment only when process safety is assured.
- Prefer passive monitoring and controlled shutdown over automatic host isolation.
- Preserve PLC program and configuration evidence.
- Coordinate with engineering before any restart.

## 6. SOC integration
- Forward OT alerts to the central SOC with asset criticality and process context.
- Maintain a separate runbook for OT incidents.
- Train SOC analysts on OT safety and escalation rules.
