[🇬🇧 Read in English](purdue-model_en.md) | 🇫🇷 Version Française

# Le Modèle Purdue pour les Systèmes de Contrôle Industriels

## 1. Qu'est-ce que le Modèle Purdue ?
Le Modèle Purdue (qui fait partie de la norme ISA-95) est une architecture de référence qui divise une entreprise industrielle en niveaux hiérarchiques. Son objectif principal est d'imposer une segmentation réseau entre les processus physiques (OT) et le réseau d'entreprise (IT).

## 2. Les Niveaux

### Niveau 0 : Le Processus Physique
- **Composants :** Capteurs, actionneurs, bras robotisés, vannes.
- **Sécurité :** Verrous physiques, verrouillages de sécurité. Pas de sécurité numérique ici ; ce sont des dispositifs physiques.

### Niveau 1 : Contrôle de Base
- **Composants :** Automates Programmables Industriels (API/PLC), Unités Terminales Distantes (RTU).
- **Sécurité :** Dispositifs durcis, vérifications de l'intégrité du firmware. Contrôle direct du processus physique.

### Niveau 2 : Contrôle de Supervision
- **Composants :** Serveurs SCADA, Interfaces Homme-Machine (IHM).
- **Sécurité :** Segmentation réseau, contrôle d'accès strict. Les opérateurs surveillent et contrôlent le processus à partir d'ici.

### Niveau 3 : Gestion des Opérations (Le Périmètre OT)
- **Composants :** Historians (journalisation des données), Stations de travail d'ingénierie, Gestion des actifs.
- **Sécurité :** C'est le sommet du réseau OT. Il nécessite des règles de pare-feu strictes, des IDS/IPS adaptés aux protocoles industriels (Modbus, DNP3) et une Zone Démilitarisée (DMZ).

### Niveau 3.5 : La DMZ Industrielle
- **Composants :** Diode de données, proxys inverses, serveurs historiens miroirs.
- **Objectif :** La DMZ est le seul pont entre l'IT et l'OT. Aucun trafic ne passe directement du Niveau 4 au Niveau 3. Les données doivent être répliquées à travers la DMZ.

### Niveaux 4 & 5 : IT d'Entreprise
- **Composants :** Email d'entreprise, ERP, Business Intelligence, Accès Internet.
- **Sécurité :** Sécurité informatique traditionnelle (EDR, pare-feux, IAM).

## 3. La Règle d'Or de la Sécurité OT
**Ne jamais autoriser la communication directe entre le Niveau 4 (IT d'Entreprise) et le Niveau 3 (Opérations OT).** 
Si un utilisateur du réseau d'entreprise a besoin de voir les données des machines, il interroge l'historien de la DMZ, pas le serveur SCADA directement. Cela empêche une infection par rançongiciel sur l'ordinateur portable d'un employé de se propager sur le plancher de l'usine.
