# Lab 11: OT ICS Security Architecture

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
This fictional manufacturing-plant scenario examines the connection of an Operational Technology (OT) network to corporate IT for remote monitoring and maintenance. The exercise considers the resulting exposure of industrial control systems (ICS) and develops an architecture for governed IT/OT connectivity using Purdue-model zoning and selected IEC 62443 concepts. It is not an assessment of a real plant.

## Key Features
- **Extended Purdue-style zoning:** Designing segmentation from Level 0 (physical process) through the enterprise network. The repository uses an extended Level 5 representation; actual zone and conduit design must be validated against the site's architecture and IEC 62443 risk assessment.
- **Virtualized OT Environment:** A Docker-based simulation of an Industrial Control System (Modbus protocol) to demonstrate the risks of IT/OT convergence.
- **OT Incident Response:** A specialized playbook for responding to cyber incidents in an industrial environment (where safety and uptime are more critical than data confidentiality).
- **IEC 62443 Mapping:** Aligning the architecture with the international standard for industrial automation and control systems security.

## Run the isolated PLC simulator

```bash
cd 03-implementation
docker compose up --build -d
docker compose ps
docker compose logs -f virtual_plc
docker compose down
```

The simulator uses PyModbus 3.16.3, runs as UID 10001, drops Linux capabilities, uses a read-only container filesystem and publishes Modbus/TCP only on 127.0.0.1:5020. Modbus/TCP itself has no authentication or transport encryption; do not expose this training simulator to an operational network.

## Repository Structure
- `01-context/`: The manufacturing plant scenario.
- `02-architecture/`: The Purdue Model and network segmentation.
- `03-implementation/`: Docker Compose and the simulated PLC.
- `04-operations/`: OT Incident Response runbooks.
- `05-governance/`: IEC 62443 control mapping.

---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 11 : Architecture de Sécurité OT ICS

## Le Problème Métier
Ce scénario fictif d’usine examine la connexion d’un réseau de technologie opérationnelle (OT) au réseau informatique de l’entreprise (IT) pour la surveillance et la maintenance à distance. L’exercice étudie l’exposition qui en résulte pour les systèmes de contrôle industriels (ICS) et développe une architecture de connectivité IT/OT gouvernée à partir du zonage du modèle Purdue et de certains concepts de l’IEC 62443. Il ne s’agit pas de l’évaluation d’une usine réelle.

## Fonctionnalités Clés
- **Zonage étendu de type Purdue :** Conception de la segmentation depuis le Niveau 0 (processus physique) jusqu’au réseau d’entreprise. Le dépôt utilise une représentation étendue de niveau 5 ; la conception réelle des zones et conduits doit être validée au regard de l’architecture du site et de l’analyse de risques IEC 62443.
- **Environnement OT Virtualisé :** Une simulation Docker d'un Système de Contrôle Industriel (protocole Modbus) pour démontrer les risques de la convergence IT/OT.
- **Réponse aux Incidents OT :** Un playbook spécialisé pour répondre aux incidents cyber dans un environnement industriel (où la sécurité physique et la disponibilité sont plus critiques que la confidentialité des données).
- **Mapping IEC 62443 :** Alignement de l'architecture sur la norme internationale pour la sécurité des systèmes d'automatisation et de contrôle industriels.

## Exécuter le simulateur PLC isolé

```bash
cd 03-implementation
docker compose up --build -d
docker compose ps
docker compose logs -f virtual_plc
docker compose down
```

Le simulateur utilise PyModbus 3.16.3, s'exécute avec l'UID 10001, supprime les capacités Linux, utilise un système de fichiers de conteneur en lecture seule et ne publie Modbus/TCP que sur 127.0.0.1:5020. Modbus/TCP ne fournit ni authentification ni chiffrement du transport ; ne pas exposer ce simulateur pédagogique à un réseau opérationnel.

## Structure du Répertoire
- `01-context/` : Le scénario de l'usine de fabrication.
- `02-architecture/` : Le Modèle Purdue et la segmentation réseau.
- `03-implementation/` : Docker Compose et le PLC simulé.
- `04-operations/` : Runbooks de réponse aux incidents OT.
- `05-governance/` : Mapping des contrôles IEC 62443.

</details>




**Additional artifacts:** OT SOC monitoring and EDR constraints under 04-operations.
**Artefacts additionnels :** supervision SOC OT et contraintes EDR dans 04-operations.

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE.en-fr.md)


## OT zone and conduit design assurance / Assurance des zones et conduits OT

- [OT zone and conduit assurance methodology (EN/FR)](05-governance/ot-zone-conduit-assurance.en-fr.md)
- [Deterministic architecture policy checker](03-implementation/ot_conduit_assurance.py)
- [Automated architecture assurance tests](tests/test_ot_conduit_assurance.py)

## Governance and assurance work product / Livrable de gouvernance et d'assurance

- [ot cyber risk and safety governance (EN/FR)](05-governance/ot-cyber-risk-and-safety-governance.en-fr.md)
