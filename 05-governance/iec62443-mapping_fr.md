[🇬🇧 Read in English](iec62443-mapping_en.md) | 🇫🇷 Version Française

# Mapping des Contrôles IEC 62443

## 1. La Norme
L'IEC 62443 est la principale norme internationale pour la sécurité des systèmes d'automatisation et de contrôle industriels (IACS). Contrairement à l'ISO 27001 (qui est axée sur l'IT), l'IEC 62443 répond aux exigences uniques de l'OT : la sécurité physique, la disponibilité et la résilience.

## 2. Le Modèle des Zones et Conduits
Le cœur de l'IEC 62443 est le modèle "Zones and Conduits" (Zones et Conduits), qui s'aligne parfaitement sur le Modèle Purdue :
- **Zones :** Regroupements d'actifs physiques ou logiques qui partagent les mêmes exigences de sécurité (ex: la "Zone Robotique" ou la "Zone SCADA").
- **Conduits :** Les chemins de communication entre les zones (ex: le pare-feu entre la Zone SCADA et la DMZ).

## 3. Mapping des Contrôles Clés

| Contrôle IEC 62443 | Description | Implémentation dans ce Lab |
| :--- | :--- | :--- |
| **1.1 Identification de l'Utilisateur** | S'assurer que les utilisateurs ont des identifiants uniques. | Imposer des identifiants uniques pour les opérateurs SCADA. Pas de comptes partagés. |
| **1.2 Gestion des Comptes** | Gérer le cycle de vie des comptes. | Révoquer l'accès immédiatement quand un ingénieur quitte l'entreprise. |
| **3.1 Intégrité des Communications** | Protéger les données en transit. | Utiliser des VPNs ou des tunnels chiffrés pour l'accès de maintenance à distance. |
| **4.1 Sécurité des Dispositifs** | Sécuriser les dispositifs physiques (PLC). | Activer la protection par mot de passe sur l'interface de configuration du PLC. Désactiver les ports inutilisés. |
| **5.1 Segmentation Réseau** | Séparer les réseaux en zones. | Implémenter la DMZ entre le Niveau 3 et le Niveau 4. Utiliser des pare-feux industriels, pas des pare-feux IT. |

## 4. Le Principe "La Sécurité d'Abord"
Tout contrôle implémenté doit être évalué par rapport au risque de dommage physique. Un patch logiciel qui fait planter un PLC est pire que la vulnérabilité qu'il corrige. C'est pourquoi les environnements OT nécessitent des tests rigoureux dans un environnement de staging avant le déploiement.
