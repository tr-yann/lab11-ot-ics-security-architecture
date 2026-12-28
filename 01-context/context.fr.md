[Read in English](context_en.md) | Version Française

# Contexte : Convergence IT/OT dans une usine de fabrication

## Scénario
Un fabricant fictif de pièces automobiles exploite une usine comprenant des cellules robotisées, des convoyeurs et un environnement SCADA. L'usine envisage d'ajouter des capteurs de surveillance de l'état des équipements et de partager certaines données opérationnelles avec les systèmes d'entreprise ou des services cloud.

## Menace
Le réseau OT a historiquement été segmenté du réseau informatique de l'entreprise, mais l'isolement ne constitue pas une immunité. Les supports amovibles, les accès fournisseurs, les ordinateurs portables d'ingénierie, la maintenance à distance et les conduits mal configurés peuvent introduire des logiciels malveillants ou des accès non autorisés. La connexion de l'OT aux systèmes d'entreprise ou aux services cloud renforce la nécessité de définir des frontières de confiance et des flux de données contrôlés.

Un incident cyber peut affecter la production, l'intégrité des équipements et la sécurité des personnes. Les mesures de sécurité et les plans de réponse doivent tenir compte de la sécurité des procédés et des contraintes opérationnelles.

## Contexte réglementaire et conformité
- **Série IEC 62443 :** normes internationales relatives à la sécurité des systèmes d'automatisation et de contrôle industriels (IACS), couvrant notamment l'analyse des risques, les zones et conduits, les exigences de sécurité des systèmes et celles des composants.
- **NIS2 :** le secteur manufacturier figure parmi les autres secteurs critiques de l'annexe II. La qualification d'un fabricant donné comme entité importante dépend de la directive, de sa transposition nationale, de la taille et de la situation de l'organisation ; il ne s'agit pas automatiquement d'une entité essentielle.
- **Modèle Purdue :** modèle de référence pour l'architecture des entreprises industrielles, souvent utilisé avec les concepts ISA-95. Il ne constitue pas en lui-même une norme de sécurité.

## Critères de réussite
1. **Segmentation :** concevoir des zones et des conduits avec des chemins contrôlés entre l'IT d'entreprise, la DMZ industrielle et les cellules OT.
2. **Visibilité :** surveiller le trafic réseau OT de manière passive autant que possible, sans perturber les opérations industrielles.
3. **Priorité à la sécurité :** la réponse aux incidents et la gestion des changements privilégient la sécurité des personnes et le fonctionnement sûr des procédés, tout en prenant en compte la disponibilité, l'intégrité et la confidentialité.

Il s'agit d'un exercice de conception ; il n'autorise ni tests actifs ni modifications sur un système de contrôle industriel en production.
