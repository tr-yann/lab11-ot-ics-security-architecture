[Lire en Français](ot-incident-response_fr.md) | English Version

# OT Incident Response Playbook

> This is a training framework, not an instruction to operate plant equipment. Follow site emergency procedures, process-safety rules, vendor guidance and the authority of the control-room and safety personnel. Human and environmental safety takes priority.

## 1. Scenario and activation
A ransomware message appears on an HMI or engineering workstation. Treat the message and claimed impact as unverified. Activate the site incident process and notify the control-room supervisor, OT manager, process-safety lead, incident commander and relevant engineering/vendor support.

## 2. Initial assessment
1. Establish whether the physical process remains within its safe operating envelope. Operators retain control under approved site procedures.
2. Identify affected assets, zones, conduits, control functions, safety systems, remote-access paths and dependencies.
3. Preserve alarms, historian data, HMI/SCADA logs, network telemetry and relevant identity records where safe and available.
4. Do not instruct operators to switch to manual mode, stop a process, change setpoints or manipulate actuators solely on the basis of this playbook. Such actions require the authorised process-safety decision and site-specific procedure.

## 3. Containment decision
1. There is no universal instruction to keep PLCs/SCADA powered on or to shut them down. The control-room supervisor and process-safety authority decide based on process state, hazards and approved emergency procedures.
2. Do not disconnect the industrial DMZ, switches, PLC links or remote-access paths automatically. Assess the actual attack path and process consequences; apply a documented, approved containment action.
3. Prefer reversible, narrowly scoped controls where effective, such as disabling a confirmed compromised remote account or restricting a specific conduit, with engineering approval and monitoring.
4. Record the decision, approver, time, expected process impact, rollback and verification.

## 4. Evidence and recovery
1. Use trained OT/forensic personnel and approved acquisition methods. Do not introduce portable media into OT unless the site procedure authorises it and the media has been checked and controlled.
2. Preserve PLC logic, configuration, firmware versions, engineering project files and relevant logs before changes where safe and feasible.
3. Do not wipe or rebuild OT workstations until evidence, vendor dependencies, validated golden images, licences and recovery procedures have been assessed.
4. Restore only from trusted, tested backups. Validate configuration, safety functions, communications and process behaviour with engineering and operations before reconnecting or restarting.
5. Resume production in stages under the site's approved restart and change-control process.

## 5. Regulatory and external reporting
1. Determine whether the affected legal entity and activity fall within NIS2 scope and whether the event meets the significant-incident criteria. Identify the CSIRT or competent authority designated under national implementation; do not assume ANSSI is always the recipient.
2. Assess other applicable regimes and contractual obligations separately. Do not assume DORA applies to an industrial operator merely because financial systems are affected.
3. If environmental, worker or public safety is affected, follow the applicable emergency and sector-specific notification procedures.
4. Preserve scope decisions, trigger timestamps, approvals, submissions and acknowledgements.

## 6. Closure
Close only after safe operation is confirmed by authorised process personnel, affected assets and access paths are reviewed, evidence is retained, residual risks are accepted by the proper owner and corrective actions have accountable owners and dates.