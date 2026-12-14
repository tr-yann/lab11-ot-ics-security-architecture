[🇬🇧 Read in English](ot-soc-monitoring-edr-constraints_en.md) | 🇫🇷 Version Française

# Contraintes SOC OT, Supervision et EDR

## 1. Priorités
En OT, la sûreté, la disponibilité et l'intégrité du processus priment sur la confidentialité et la collecte de données. La supervision ne doit pas introduire de latence ni de risque pour les systèmes de contrôle.

## 2. Supervision par niveau Purdue
- Niveau 0 et 1 : aucun agent sur PLC/RTU. Supervision réseau passive uniquement.
- Niveau 2 : EDR avec agent uniquement sur HMI et serveurs SCADA après validation éditeur.
- Niveau 3 : collecte EDR et SIEM sur stations d'ingénierie et historiens.
- Niveau 3,5 DMZ : collecte centralisée des logs, proxy, IDS et transfert SIEM.

## 3. Sources de détection OT recommandées
- Supervision réseau : SPAN, TAP, IDS industriel Modbus, DNP3, IEC 61850, OPC UA.
- Journaux SCADA et HMI.
- Journaux stations d'ingénierie et bastions.
- Journaux pare-feu frontière IT/OT.
- Contrôle d'accès physique et vidéosurveillance des salles critiques.
- Inventaire des actifs et changements de firmware.

## 4. Contraintes EDR en OT
- Ne pas déployer d'agent EDR sur PLC, RTU ou systèmes de sécurité.
- Utiliser des agents certifiés par l'éditeur uniquement sur serveurs Windows ou Linux approuvés OT.
- Exclure les répertoires et bases critiques des scans.
- Tester en préproduction avant production.
- Les actions de confinement doivent être approuvées par le responsable OT et le propriétaire du processus.

## 5. Différence de réponse à incident
- Isoler un segment réseau uniquement si la sûreté du processus est assurée.
- Privilégier la supervision passive et l'arrêt contrôlé plutôt que l'isolation automatique.
- Préserver les preuves du programme PLC et de la configuration.
- Coordonner avec l'ingénierie avant tout redémarrage.

## 6. Intégration SOC
- Transmettre les alertes OT au SOC central avec criticité et contexte processus.
- Tenir un runbook séparé pour les incidents OT.
- Former les analystes SOC aux règles de sûreté et d'escalade OT.
