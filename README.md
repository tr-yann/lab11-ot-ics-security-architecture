# Lab 11: OT ICS Security Architecture

🇬🇧 English Version (Scroll down for 🇫🇷 French Version)

## Business Problem
A manufacturing plant connects its Operational Technology (OT) network to the corporate IT network to enable remote monitoring and predictive maintenance. While this improves efficiency, it exposes industrial control systems (ICS) to ransomware and nation-state attacks. The CISO and Plant Manager need an architecture that enables IT/OT convergence while strictly adhering to the Purdue Model and IEC 62443 standards.

## Key Features
- **Purdue Model implementation:** Designing the network segmentation from Level 0 (Physical Process) to Level 5 (Enterprise Network).
- **Virtualized OT Environment:** A Docker-based simulation of an Industrial Control System (Modbus protocol) to demonstrate the risks of IT/OT convergence.
- **OT Incident Response:** A specialized playbook for responding to cyber incidents in an industrial environment (where safety and uptime are more critical than data confidentiality).
- **IEC 62443 Mapping:** Aligning the architecture with the international standard for industrial automation and control systems security.

## Repository Structure
- `01-context/`: The manufacturing plant scenario.
- `02-architecture/`: The Purdue Model and network segmentation.
- `03-implementation/`: Docker Compose and the simulated PLC.
- `04-operations/`: OT Incident Response runbooks.
- `05-governance/`: IEC 62443 control mapping.

---

<details>
<summary><b>🇫🇷 Cliquez ici pour lire la version française</b></summary>

<br>

# Lab 11 : Architecture de Sécurité OT ICS

## Le Problème Métier
Une usine de fabrication connecte son réseau de Technologie Opérationnelle (OT) au réseau informatique de l'entreprise (IT) pour permettre la surveillance à distance et la maintenance prédictive. Bien que cela améliore l'efficacité, cela expose les systèmes de contrôle industriels (ICS) aux rançongiciels et aux attaques d'États-nations. Le CISO et le Directeur de l'Usine ont besoin d'une architecture qui permet la convergence IT/OT tout en respectant strictement le Modèle Purdue et les normes IEC 62443.

## Fonctionnalités Clés
- **Implémentation du Modèle Purdue :** Conception de la segmentation réseau du Niveau 0 (Processus Physique) au Niveau 5 (Réseau d'Entreprise).
- **Environnement OT Virtualisé :** Une simulation Docker d'un Système de Contrôle Industriel (protocole Modbus) pour démontrer les risques de la convergence IT/OT.
- **Réponse aux Incidents OT :** Un playbook spécialisé pour répondre aux incidents cyber dans un environnement industriel (où la sécurité physique et la disponibilité sont plus critiques que la confidentialité des données).
- **Mapping IEC 62443 :** Alignement de l'architecture sur la norme internationale pour la sécurité des systèmes d'automatisation et de contrôle industriels.

## Structure du Répertoire
- `01-context/` : Le scénario de l'usine de fabrication.
- `02-architecture/` : Le Modèle Purdue et la segmentation réseau.
- `03-implementation/` : Docker Compose et le PLC simulé.
- `04-operations/` : Runbooks de réponse aux incidents OT.
- `05-governance/` : Mapping des contrôles IEC 62443.

</details>




**Additional artifacts:** OT SOC monitoring and EDR constraints under 04-operations.
**Artefacts additionnels :** supervision SOC OT et contraintes EDR dans 04-operations.
