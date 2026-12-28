[Read in English](iec62443-mapping_en.md) | Version Française

# Correspondance des contrôles IEC 62443

## 1. Famille de normes
La série IEC 62443 regroupe des normes internationales relatives à la sécurité des systèmes d'automatisation et de contrôle industriels (IACS). Ses différentes parties traitent des programmes de sécurité, de l'analyse des risques, des exigences applicables aux systèmes et de celles applicables aux composants. Toute correspondance de contrôle doit identifier la partie et l'exigence pertinentes ; un numéro isolé sans ce contexte est ambigu.

## 2. Zones et conduits
Le concept de zones et de conduits regroupe les actifs ayant des exigences de sécurité communes et définit les chemins de communication contrôlés entre eux. Le modèle de référence Purdue peut éclairer l'architecture, mais il ne remplace ni une analyse des risques IEC 62443 ni la définition d'un niveau cible de sécurité.

## 3. Sélection d'exigences système IEC 62443-3-3

| Exigence | Description | Exemple d'implémentation dans ce lab |
|---|---|---|
| **SR 1.1 - Identification et authentification des utilisateurs humains** | Identifier et authentifier les utilisateurs humains. | Utiliser des comptes individuels pour les utilisateurs SCADA et d'ingénierie ; interdire les identités opérateur partagées lorsque cela est techniquement possible. |
| **SR 1.3 - Gestion des comptes** | Gérer le cycle de vie des comptes utilisateurs. | Approuver, revoir et révoquer les comptes au moyen de procédures documentées d'arrivée, de mobilité et de départ. |
| **SR 3.1 - Intégrité des communications** | Protéger l'intégrité des informations en transit. | Utiliser des protocoles authentifiés et protégés en intégrité ou des tunnels sécurisés pour les chemins de maintenance à distance autorisés. |
| **SR 4.1 - Confidentialité de l'information** | Protéger les informations contre toute divulgation non autorisée. | Protéger les données d'ingénierie sensibles et les identifiants stockés ou transmis, selon le risque et les capacités du système. |
| **SR 5.1 - Segmentation réseau** | Segmenter le système de contrôle en zones et conduits. | Définir des zones OT et des conduits strictement contrôlés ; utiliser des pare-feux et des outils de supervision adaptés au contexte industriel. |

Ces exemples sont sélectifs et ne constituent pas une cartographie complète de conformité. L'applicabilité exacte et le niveau cible de sécurité doivent être établis au moyen d'une analyse des risques propre au site, en utilisant les parties pertinentes de la série IEC 62443.

## 4. Sécurité des procédés et gestion des changements
Évaluer chaque contrôle et chaque changement de sécurité au regard des risques pour la sécurité des procédés et la disponibilité. Un correctif ou une modification de configuration qui déstabilise un automate ou une fonction de sécurité peut causer davantage de dommages que la vulnérabilité traitée. Tester les changements dans un environnement représentatif, obtenir l'approbation des opérations, définir des critères de retour arrière et planifier le déploiement avec les ingénieurs de contrôle du site.
