[Lire en Français](context_fr.md) | English Version

# Context: IT/OT Convergence at a Manufacturing Plant

## The Scenario
A fictional automotive-parts manufacturer operates a plant with robotic cells, conveyors and a SCADA environment. The plant is considering adding condition-monitoring sensors and sharing selected operational data with enterprise systems or cloud services.

## The Threat
The OT network has historically been segmented from corporate IT, but isolation is not immunity. Removable media, supplier access, engineering laptops, remote maintenance and misconfigured conduits can introduce malware or unauthorised access. Connecting OT to enterprise or cloud services increases the need for explicit trust boundaries and controlled data flows.

A cyber incident can affect production, equipment integrity and human safety. Security controls and incident response must be designed with process safety and operational constraints in mind.

## Regulatory and Compliance Context
- **IEC 62443 series:** International standards for the security of industrial automation and control systems (IACS), including risk assessment, zones and conduits, system security requirements and component requirements.
- **NIS2:** Manufacturing is listed among the other critical sectors in Annex II. Whether a particular manufacturer is an important entity depends on the Directive, national transposition and the organisation's size and circumstances; it is not automatically an essential entity.
- **Purdue Model:** A reference model for industrial enterprise architecture, commonly used alongside ISA-95 concepts. It is not itself a security standard.

## Success Criteria
1. **Segmentation:** Design zones and conduits with controlled pathways between enterprise IT, the industrial DMZ and OT cells.
2. **Visibility:** Monitor OT network traffic passively wherever possible, without disrupting industrial operations.
3. **Safety First:** Incident response and change control prioritise human safety and safe process operation, alongside availability, integrity and confidentiality.

This is a design exercise; it does not authorise active testing or changes on a live industrial control system.
