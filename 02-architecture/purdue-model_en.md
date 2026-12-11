[🇫🇷 Lire en Français](purdue-model_fr.md) | 🇬🇧 English Version

# The Purdue Model for Industrial Control Systems

## 1. What is the Purdue Model?
The Purdue Model (part of the ISA-95 standard) is a reference architecture that divides an industrial enterprise into hierarchical levels. Its primary purpose is to enforce network segmentation between the physical processes (OT) and the corporate network (IT).

## 2. The Levels

### Level 0: The Physical Process
- **Components:** Sensors, actuators, robotic arms, valves.
- **Security:** Physical locks, safety interlocks. No digital security here; these are physical devices.

### Level 1: Basic Control
- **Components:** Programmable Logic Controllers (PLCs), Remote Terminal Units (RTUs).
- **Security:** Hardened devices, firmware integrity checks. Direct control of the physical process.

### Level 2: Supervisory Control
- **Components:** SCADA servers, Human-Machine Interfaces (HMIs).
- **Security:** Network segmentation, strict access control. Operators monitor and control the process from here.

### Level 3: Operations Management (The OT Perimeter)
- **Components:** Historians (data logging), Engineering Workstations, Asset Management.
- **Security:** This is the top of the OT network. It requires strict firewall rules, IDS/IPS tailored for industrial protocols (Modbus, DNP3), and a Demilitarized Zone (DMZ).

### Level 3.5: The Industrial DMZ
- **Components:** Data diodes, reverse proxies, mirrored historian servers.
- **Purpose:** The DMZ is the only bridge between IT and OT. No traffic passes directly from Level 4 to Level 3. Data must be replicated across the DMZ.

### Level 4 & 5: Enterprise IT
- **Components:** Corporate email, ERP, Business Intelligence, Internet access.
- **Security:** Traditional IT security (EDR, firewalls, IAM).

## 3. The Golden Rule of OT Security
**Never allow direct communication between Level 4 (Corporate IT) and Level 3 (OT Operations).** 
If a user in the corporate network needs to see machine data, they query the DMZ historian, not the SCADA server directly. This prevents a ransomware infection on an employee's laptop from spreading to the factory floor.
