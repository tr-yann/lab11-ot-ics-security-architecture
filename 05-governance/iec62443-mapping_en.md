[Lire en Français](iec62443-mapping_fr.md) | English Version

# IEC 62443 Control Mapping

## 1. The Standard Series
IEC 62443 is a family of international standards for industrial automation and control systems (IACS) security. Different parts address security programmes, risk assessment, system requirements and component requirements. A control mapping must identify the relevant part and requirement; a short numeric label without that context is ambiguous.

## 2. Zones and Conduits
The zones-and-conduits concept groups assets with common security requirements and defines controlled communication paths between them. The Purdue reference model can inform the architecture, but it does not replace an IEC 62443 risk assessment or security-level target.

## 3. Selected IEC 62443-3-3 System Requirements

| Requirement | Description | Example implementation in this lab |
|---|---|---|
| **SR 1.1 – Human user identification and authentication** | Identify and authenticate human users. | Use individual accounts for SCADA and engineering users; prohibit shared operator identities where technically feasible. |
| **SR 1.3 – Account management** | Manage user accounts through their lifecycle. | Approve, review and revoke accounts through documented joiner/mover/leaver procedures. |
| **SR 3.1 – Communication integrity** | Protect the integrity of information in transit. | Use authenticated, integrity-protected protocols or secure tunnels for approved remote maintenance paths. |
| **SR 4.1 – Information confidentiality** | Protect information against unauthorised disclosure. | Protect sensitive engineering data and credentials in storage and transit, according to risk and system capability. |
| **SR 5.1 – Network segmentation** | Segment the control system into zones and conduits. | Define OT zones and tightly controlled conduits; use industrially appropriate firewalls and monitoring. |

These are selected examples, not a complete compliance mapping. The exact applicability and target security level must be established through a site-specific risk assessment using the relevant IEC 62443 parts.

## 4. Safety and Change Control
Evaluate every security control and change against process-safety and availability risks. A patch or configuration change that destabilises a PLC or safety function can create greater harm than the vulnerability being addressed. Test changes in a representative environment, obtain operational approval, define rollback criteria and schedule deployment with the plant's control engineers.
