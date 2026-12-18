[Read in English](ot-incident-response_en.md) | Version Française

# Playbook de réponse aux incidents OT

> Ce document constitue un cadre de formation et non une instruction de conduite des équipements industriels. Appliquer les procédures d'urgence du site, les règles de sécurité des procédés, les recommandations des fournisseurs et l'autorité des équipes de conduite et de sécurité. La sécurité des personnes et de l'environnement prime.

## 1. Scénario et activation
Un message de rançongiciel apparaît sur une IHM ou une station d'ingénierie. Considérer le message et l'impact annoncé comme non vérifiés. Activer le processus d'incident du site et informer le superviseur de salle de contrôle, le responsable OT, le responsable sécurité des procédés, le responsable de l'incident et les équipes d'ingénierie/fournisseurs concernées.

## 2. Évaluation initiale
1. Déterminer si le procédé physique reste dans son domaine de fonctionnement sûr. Les opérateurs conservent la conduite selon les procédures approuvées du site.
2. Identifier les actifs, zones, conduits, fonctions de contrôle, systèmes de sécurité, chemins d'accès distant et dépendances affectés.
3. Préserver les alarmes, données historisées, journaux IHM/SCADA, télémétrie réseau et enregistrements d'identité pertinents lorsque cela est sûr et possible.
4. Ne pas demander aux opérateurs de passer en mode manuel, d'arrêter un procédé, de modifier des consignes ou de manipuler des actionneurs sur la seule base de ce playbook. Ces actions nécessitent une décision autorisée de sécurité des procédés et une procédure propre au site.

## 3. Décision de confinement
1. Il n'existe pas d'instruction universelle imposant de maintenir sous tension ou d'arrêter les PLC/SCADA. Le superviseur de salle de contrôle et l'autorité de sécurité des procédés décident selon l'état du procédé, les dangers et les procédures d'urgence approuvées.
2. Ne pas déconnecter automatiquement la DMZ industrielle, les commutateurs, les liaisons PLC ou les accès distants. Évaluer le chemin d'attaque réel et les conséquences sur le procédé ; appliquer une mesure documentée et approuvée.
3. Privilégier, lorsqu'elles sont efficaces, des mesures réversibles et strictement ciblées, telles que la désactivation d'un compte distant effectivement compromis ou la restriction d'un conduit précis, avec approbation de l'ingénierie et surveillance.
4. Consigner la décision, l'approbateur, l'heure, l'impact attendu sur le procédé, le retour arrière et la vérification.

## 4. Preuves et rétablissement
1. Faire intervenir du personnel OT/forensique formé et utiliser des méthodes d'acquisition approuvées. Ne pas introduire de support amovible dans l'OT sauf autorisation de la procédure du site et contrôle préalable du support.
2. Préserver la logique PLC, la configuration, les versions de firmware, les fichiers de projet d'ingénierie et les journaux pertinents avant modification lorsque cela est sûr et faisable.
3. Ne pas effacer ni reconstruire les postes OT avant d'avoir évalué les preuves, dépendances fournisseurs, images de référence validées, licences et procédures de reprise.
4. Restaurer uniquement à partir de sauvegardes fiables et testées. Valider la configuration, les fonctions de sécurité, les communications et le comportement du procédé avec l'ingénierie et les opérations avant toute reconnexion ou redémarrage.
5. Reprendre la production par étapes, selon le processus de redémarrage et de gestion des changements approuvé par le site.

## 5. Déclarations réglementaires et externes
1. Déterminer si l'entité juridique et l'activité affectées relèvent de NIS2 et si l'événement répond aux critères de caractère significatif. Identifier le CSIRT ou l'autorité compétente désigné par la transposition nationale ; ne pas présumer que l'ANSSI est toujours le destinataire.
2. Évaluer séparément les autres régimes et obligations contractuelles applicables. Ne pas supposer que DORA s'applique à un opérateur industriel au seul motif que des systèmes financiers sont affectés.
3. En cas d'atteinte à l'environnement, aux travailleurs ou à la sécurité publique, appliquer les procédures d'urgence et de notification sectorielles pertinentes.
4. Conserver les décisions de périmètre, horodatages déclencheurs, approbations, transmissions et accusés de réception.

## 6. Clôture
Ne clôturer qu'après confirmation du fonctionnement sûr par le personnel de procédé habilité, revue des actifs et chemins d'accès affectés, conservation des preuves, acceptation des risques résiduels par le responsable compétent et attribution des actions correctives avec responsables et échéances.