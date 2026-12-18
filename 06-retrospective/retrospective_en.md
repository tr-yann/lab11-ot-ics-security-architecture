[Lire en Français](retrospective_fr.md) | English Version

# Retrospective: Lab 11

## What Worked Well
- **The Purdue Model:** It provides a simple, visual way to explain to the Plant Manager why connecting the SCADA server directly to the corporate email network is a terrible idea.
- **OT vs IT Mindset:** Writing the incident response playbook forced a complete shift in priorities. In IT, you unplug the cable. In OT, you communicate with the plant engineer before touching a cable, because unplugging it might stop a cooling pump.

## What I Would Do Differently
- **Hands-on Protocol Analysis:** I would add a section where we use Wireshark to capture the Modbus traffic and show that it is unencrypted. This would prove to a CTO that anyone on the OT network can read the PLC commands.
- **Physical Security:** I would include a section on physical security (e.g., locking the server cabinets in the factory). In OT, a USB stick plugged into a PLC is often a bigger threat than a remote hacker.

## Residual Risks
- The virtual PLC in Docker does not have the same real-world latency or hardware constraints as a physical Siemens or Rockwell PLC.
- IEC 62443 compliance requires a full asset inventory and network diagram of the physical plant, which is often missing in older factories.

## Evidence and interpretation note

The virtual PLC and Docker exercise demonstrate selected architecture and containment concepts only. They do not reproduce the safety, timing, vendor constraints or failure modes of a physical industrial process. Do not instruct operators to switch equipment to manual mode or disconnect network segments without site-specific procedures and approval from process-safety and OT authorities.
