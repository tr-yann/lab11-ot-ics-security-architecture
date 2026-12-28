[Lire en Français](retrospective_fr.md) | English Version

# Retrospective: Lab 11

## What Worked Well
- **The Purdue Model:** It provides a simple, visual way to explain to the Plant Manager why connecting the SCADA server directly to the corporate email network is a terrible idea.
- **OT vs IT Mindset:** Writing the incident response playbook forced a complete shift in priorities. In IT, you unplug the cable. In OT, you communicate with the plant engineer before touching a cable, because unplugging it might stop a cooling pump.

## What I Would Do Differently
- **Protocol analysis in an isolated lab:** I would add a controlled Wireshark exercise using synthetic Modbus traffic between isolated virtual endpoints. The exercise should identify which fields are observable in the selected protocol variant and configuration. It must not be run on a live plant network or used to infer that every OT segment is equally exposed.
- **Physical Security:** I would include a section on physical security (e.g., locking the server cabinets in the factory). In OT, a USB stick plugged into a PLC is often a bigger threat than a remote hacker.

## Residual Risks
- The virtual PLC in Docker does not reproduce the timing, safety, vendor-specific behaviour or hardware constraints of a physical controller. Any protocol demonstration is limited to the isolated lab topology and software versions documented with the exercise.
- IEC 62443 compliance requires a full asset inventory and network diagram of the physical plant, which is often missing in older factories.

## Evidence and interpretation note

The virtual PLC and Docker exercise demonstrate selected architecture and containment concepts only. They do not reproduce the safety, timing, vendor constraints or failure modes of a physical industrial process. Do not instruct operators to switch equipment to manual mode or disconnect network segments without site-specific procedures and approval from process-safety and OT authorities.
