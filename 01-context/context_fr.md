[🇬🇧 Read in English](context_en.md) | 🇫🇷 Version Française

# Contexte : Convergence IT/OT dans une Usine de Fabrication

## Le Scénario
Un grand fabricant de pièces automobiles exploite une usine avec des bras robotisés et des tapis roulants automatisés. L'usine utilise un système SCADA (Supervisory Control and Data Acquisition) pour surveiller les machines.

Le directeur de l'usine souhaite installer des capteurs IoT sur les machines pour prédire leurs pannes. Pour ce faire, le réseau OT doit se connecter au cloud de l'entreprise.

## La Menace
Historiquement, le réseau OT était "isolé" (complètement déconnecté d'Internet). Il était immunisé contre les rançongiciels. En le connectant au réseau IT, nous ouvrons une voie aux attaquants. Si un employé clique sur un lien de phishing sur son ordinateur portable d'entreprise, l'attaquant pourrait pivoter vers le réseau OT et ordonner aux bras robotisés de se détruire.

## Contraintes Réglementaires et de Conformité
- **IEC 62443 :** La norme mondiale pour la sécurité des systèmes d'automatisation et de contrôle industriels (IACS).
- **NIS2 :** Le secteur manufacturier est un secteur d'"entité essentielle". Une perturbation opérationnelle est un problème de sécurité nationale.
- **Modèle Purdue :** La norme ISA-95 pour séparer les réseaux IT et OT.

## Critères de Succès
1. **Segmentation :** Une conception qui applique strictement la frontière entre l'IT et l'OT (en utilisant une Zone Démilitarisée ou DMZ).
2. **Visibilité :** La capacité de surveiller le trafic réseau OT sans perturber les opérations industrielles.
3. **La Sécurité d'Abord :** Tout plan de réponse aux incidents de sécurité doit prioriser la sécurité humaine et la disponibilité physique sur la confidentialité des données.
