[🇫🇷 Lire en Français](context_fr.md) | 🇬🇧 English Version

# Context: IT/OT Convergence at a Manufacturing Plant

## The Scenario
A large automotive parts manufacturer operates a plant with robotic arms and automated conveyor belts. The plant uses a Supervisory Control and Data Acquisition (SCADA) system to monitor the machines.

The plant manager wants to install IoT sensors on the machines to predict when they will break down. To do this, the OT network must connect to the corporate cloud. 

## The Threat
Historically, the OT network was "air-gapped" (completely disconnected from the internet). It was immune to ransomware. By connecting it to the IT network, we introduce a path for attackers. If an employee clicks a phishing link on their corporate laptop, the attacker could pivot into the OT network and order the robotic arms to destroy themselves.

## Regulatory and Compliance Constraints
- **IEC 62443:** The global standard for Industrial Automation and Control Systems (IACS) security.
- **NIS2:** Manufacturing is an "essential entity" sector. Operational disruption is a national security issue.
- **Purdue Model:** The ISA-95 standard for separating IT and OT networks.

## Success Criteria
1. **Segmentation:** A design that strictly enforces the boundary between IT and OT (using a Demilitarized Zone or DMZ).
2. **Visibility:** The ability to monitor OT network traffic without disrupting industrial operations.
3. **Safety First:** Any security incident response plan must prioritize human safety and physical uptime over data confidentiality.
