[Lire en Français](purdue-model_fr.md) | English Version

# Purdue Model for Industrial Control Systems

## 1. Purpose and Limits
The Purdue Enterprise Reference Architecture is commonly used to describe hierarchical levels in industrial environments and to reason about separation between enterprise IT and operational technology (OT). It is a reference model, not a complete security architecture or a substitute for site-specific risk assessment. ISA-95 concepts are related and often used alongside Purdue, but the two should not be treated as identical standards.

## 2. Commonly Used Levels

### Level 0: Physical Process
- **Components:** Sensors, actuators, motors, valves and robotic equipment.
- **Security considerations:** Physical protection, safety interlocks, equipment integrity and the security features supported by the devices.

### Level 1: Basic Control
- **Components:** Programmable Logic Controllers (PLCs), Remote Terminal Units (RTUs) and local control devices.
- **Security considerations:** Hardened configurations, controlled engineering access, firmware integrity and validated change procedures.

### Level 2: Supervisory Control
- **Components:** SCADA servers, Human-Machine Interfaces (HMIs) and supervisory workstations.
- **Security considerations:** Segmentation, strong authentication, controlled remote access and monitored operator activity.

### Level 3: Site Operations
- **Components:** Historians, engineering workstations, manufacturing operations management and asset-management systems.
- **Security considerations:** Restrictive firewall policy, industrial-protocol-aware monitoring and controlled pathways to enterprise systems.

### Level 3.5: Industrial DMZ (Common Extension)
- **Components:** Brokered data exchange, replicated historians, jump hosts and security monitoring services.
- **Purpose:** A commonly used architectural extension that mediates exchanges between site operations and enterprise IT. It is not a mandatory level in every Purdue implementation.

### Levels 4 and 5: Enterprise IT
- **Components:** Corporate identity, email, ERP, business intelligence and enterprise services.
- **Security considerations:** Enterprise security controls, with explicit controls on any data exchange with OT.

## 3. Segmentation Principle
Avoid direct, unrestricted communication between enterprise IT and OT control zones. Define and document approved conduits, required protocols, direction of flow, monitoring, owners and fail-safe behaviour. Use replicated or brokered data where appropriate rather than exposing SCADA or PLC interfaces directly to corporate users.

The appropriate design depends on process safety, operational requirements, threat modelling and the capabilities of the installed equipment.
