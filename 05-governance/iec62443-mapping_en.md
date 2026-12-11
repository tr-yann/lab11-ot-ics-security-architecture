[🇫🇷 Lire en Français](iec62443-mapping_fr.md) | 🇬🇧 English Version

# IEC 62443 Control Mapping

## 1. The Standard
IEC 62443 is the leading international standard for Industrial Automation and Control Systems (IACS) security. Unlike ISO 27001 (which is IT-focused), IEC 62443 addresses the unique requirements of OT: safety, availability, and resilience.

## 2. The Zones and Conduits Model
The core of IEC 62443 is the "Zones and Conduits" model, which aligns perfectly with the Purdue Model:
- **Zones:** Groupings of physical or logical assets that share the same security requirements (e.g., the "Robotics Zone" or the "SCADA Zone").
- **Conduits:** The communication paths between zones (e.g., the firewall between the SCADA Zone and the DMZ).

## 3. Key Controls Mapping

| IEC 62443 Control | Description | put in placeation in this Lab |
| :--- | :--- | :--- |
| **1.1 Human User Identification** | Ensure users have unique IDs. | Enforce unique credentials for SCADA HMI operators. No shared accounts. |
| **1.2 Account Management** | Manage the lifecycle of accounts. | Revoke access immediately when an engineer leaves. |
| **3.1 Communication Integrity** | Protect data in transit. | Use VPNs or encrypted tunnels for remote maintenance access. |
| **4.1 Device Security** | Secure the physical devices (PLCs). | Enable password protection on the PLC configuration interface. Disable unused ports. |
| **5.1 Network Segmentation** | Separate networks into zones. | put in place the DMZ between Level 3 and Level 4. Use industrial firewalls, not IT firewalls. |

## 4. The "Safety First" Principle
Any control put in placeed must be evaluated against the risk of physical harm. A software patch that crashes a PLC is worse than the vulnerability it fixes. This is why OT environments require rigorous testing in a staging environment before deployment.
