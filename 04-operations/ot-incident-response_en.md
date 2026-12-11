[🇫🇷 Lire en Français](ot-incident-response_fr.md) | 🇬🇧 English Version

# OT Incident Response Playbook

## 1. The OT vs. IT Mindset
In an IT ransomware attack, the standard playbook is to disconnect the infected machines from the network to prevent spread. 
In an OT environment, **you cannot just unplug a running machine.** Doing so could cause a physical explosion, destroy equipment, or injure an operator. Safety (Human and Environmental) always comes before Data Security.

## 2. The Scenario
A ransomware note appears on the SCADA HMI (Human-Machine Interface) at the plant. The attackers claim they have locked the engineering workstations and threaten to shut down the production line.

## 3. Response Phases

### Phase 1: Safety & Triage (First 15 Minutes)
1. **Do not power off:** Do not turn off the PLCs or the SCADA servers. This could leave actuators in a dangerous state.
2. **Manual Override:** Instruct the plant operators to switch the machinery to **Manual Mode** (using physical buttons/levers) to ensure safety. 
3. **Isolate the IT-OT Boundary:** Disconnect the Industrial DMZ from the corporate IT network immediately to prevent the ransomware from spreading to other factories.

### Phase 2: Containment (First 2 Hours)
1. **Network Segmentation:** If the ransomware is spreading within the OT network, disconnect the compromised network switches (Level 2 and 3) from the Level 1 PLCs. 
2. **Use Portable Media:** If you need to transfer data out for forensics, use freshly formatted USB drives with a known hash. Do not connect an infected laptop to the OT network.

### Phase 3: Eradication & Recovery (Hours 4+)
1. **Rebuild from Scratch:** Do not attempt to "clean" an infected OT workstation. Wipe it and rebuild it from a known-good image.
2. **Validate Backups:** Restore the SCADA configurations from the offline, immutable backups. Verify the integrity of the PLC firmware before reconnecting.
3. **Controlled Restart:** Work with the plant engineers to gradually bring the systems back online. Test one machine at a time before restarting the full production line.

### Phase 4: Reporting
1. **NIS2 Reporting:** Because this is an essential entity, report the incident to the national authority (ANSSI) within the required timeline.
2. **Regulatory Bodies:** If environmental safety was breached, notify the local environmental agency.
