[Read in English](purdue-model_en.md) | Version Française

# Modèle Purdue pour les systèmes de contrôle industriels

## 1. Objectif et limites
L'architecture de référence Purdue est couramment utilisée pour décrire les niveaux hiérarchiques des environnements industriels et analyser la séparation entre les systèmes informatiques d'entreprise et les technologies opérationnelles (OT). Il s'agit d'un modèle de référence, et non d'une architecture de sécurité complète ni d'un substitut à l'analyse des risques propre au site. Les concepts ISA-95 sont apparentés et souvent utilisés conjointement avec Purdue, mais les deux ne doivent pas être considérés comme des normes identiques.

## 2. Niveaux couramment utilisés

### Niveau 0 : Processus physique
- **Composants :** capteurs, actionneurs, moteurs, vannes et équipements robotisés.
- **Points de sécurité :** protection physique, interverrouillages de sécurité, intégrité des équipements et fonctions de sécurité prises en charge par les dispositifs.

### Niveau 1 : Contrôle de base
- **Composants :** automates programmables industriels (API/PLC), unités terminales distantes (RTU) et dispositifs de contrôle locaux.
- **Points de sécurité :** configurations durcies, accès d'ingénierie contrôlé, intégrité des micrologiciels et procédures de changement validées.

### Niveau 2 : Contrôle de supervision
- **Composants :** serveurs SCADA, interfaces homme-machine (IHM) et postes de supervision.
- **Points de sécurité :** segmentation, authentification forte, accès distant contrôlé et surveillance de l'activité des opérateurs.

### Niveau 3 : Opérations du site
- **Composants :** historiens, postes d'ingénierie, systèmes de gestion des opérations de production et de gestion des actifs.
- **Points de sécurité :** politique de pare-feu restrictive, surveillance adaptée aux protocoles industriels et chemins contrôlés vers les systèmes d'entreprise.

### Niveau 3.5 : DMZ industrielle (extension courante)
- **Composants :** échanges de données médiatisés, historiens répliqués, bastions et services de supervision de sécurité.
- **Objectif :** extension architecturale couramment utilisée pour contrôler les échanges entre les opérations du site et l'IT d'entreprise. Ce niveau n'est pas obligatoire dans toutes les implémentations du modèle Purdue.

### Niveaux 4 et 5 : IT d'entreprise
- **Composants :** identité d'entreprise, messagerie, ERP, informatique décisionnelle et services d'entreprise.
- **Points de sécurité :** contrôles de sécurité IT d'entreprise, avec des mesures explicites pour tout échange de données avec l'OT.

## 3. Principe de segmentation
Éviter toute communication directe et non restreinte entre l'IT d'entreprise et les zones de contrôle OT. Définir et documenter les conduits autorisés, les protocoles nécessaires, le sens des flux, la surveillance, les responsables et les comportements de repli sûrs. Utiliser, lorsque cela est pertinent, des données répliquées ou des échanges médiatisés plutôt que d'exposer directement les interfaces SCADA ou API aux utilisateurs du réseau d'entreprise.

La conception appropriée dépend de la sécurité des procédés, des exigences opérationnelles, de l'analyse des menaces et des capacités des équipements installés.
